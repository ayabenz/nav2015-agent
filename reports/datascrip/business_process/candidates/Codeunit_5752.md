# NAV Business Process: Codeunit 5752

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5752`
- Maximum call depth: `5`
- Procedures discovered: `33`
- CALL edges: `35`
- Procedures with condition analysis: `33`
- Table metadata loaded: `79`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 33 |
| Call edges | 35 |
| Tables referenced | 79 |
| Unresolved call targets | 0 |
| Table usage DELETE | 2 |
| Table usage DELETEALL | 12 |
| Table usage INSERT | 14 |
| Table usage MODIFY | 22 |
| Table usage MODIFYALL | 2 |
| Table usage READ | 479 |
| Table usage REF | 42 |
| Table usage RELATION | 84 |
| Table usage SOURCE | 21 |
| Table usage VALIDATE | 24 |
| Table usage VAR | 315 |
| Table usage WRITE | 52 |
| Source effect commit | 1 |
| Source effect error | 7 |
| Source effect exit | 32 |
| Source effect message | 1 |
| Source effect record_filter | 113 |
| Source effect record_lookup | 10 |
| Source effect record_validation | 8 |
| Source effect record_write | 6 |

## 3. Procedure call paths

### Codeunit 5752.CheckAvailability

- Depth: 0
- Call path: Codeunit 5752.CheckAvailability
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:293` — `ReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:294` — `ReservEntry.SETRANGE("Item No.",CurrItemVariant."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:295` — `ReservEntry.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:296` — `ReservEntry.SETRANGE("Variant Code",CurrItemVariant.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:297` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:298` — `ReservEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:299` — `ReservEntry.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:300` — `ReservEntry.SETRANGE("Source ID",SourceID);`
- **record_lookup** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:302-303` — `REPEAT
            ReservEntry2.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **error** — IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:309` — `ERROR(Text002,CurrItemVariant."Item No.",LocationCode,FormCaption,SourceID);`
- **exit** — IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:310` — `EXIT(TRUE);`

---

### Codeunit 5752.CheckSalesHeader

- Depth: 0
- Call path: Codeunit 5752.CheckSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 10 |
| Table 37 | REF | 2 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:190-192` — `WITH SalesHeader DO BEGIN
        IF NOT ("Shipping Advice" = "Shipping Advice"::Complete) THEN
          EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:194` — `SalesLine.SETCURRENTKEY("Document Type",Type,"No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:195` — `SalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:196` — `SalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:197` — `SalesLine.SETRANGE(Type,SalesLine.Type::Item);`
- **record_filter** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:200` — `SalesLine2.SETCURRENTKEY("Document Type","Document No.","Location Code");`
- **record_filter** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:201` — `SalesLine2.SETFILTER("Location Code",'<> %1',SalesLine."Location Code");`
- **error** — IF (SalesLine.FINDSET) THEN → IF (NOT SalesLine2.ISEMPTY) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:204-205` — `ERROR(Text001,FIELDCAPTION("Shipping Advice"),"Shipping Advice",
                SalesOrder.CAPTION,"No.",SalesLine.Type);`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (NOT SalesLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:206` — `EXIT(TRUE);`
- **record_lookup** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:210` — `TotalNoOfRecords := SalesLine.COUNT;`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) ELSE → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",
                   SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:220` — `EXIT(TRUE);`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (RecordNo = TotalNoOfRecords) THEN → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",
                   SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:229` — `EXIT(TRUE);`

---

### Codeunit 5752.CheckTransferHeader

- Depth: 0
- Call path: Codeunit 5752.CheckTransferHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 5 |
| Table 5741 | REF | 2 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:245-247` — `WITH TransferHeader DO BEGIN
        IF NOT ("Shipping Advice" = "Shipping Advice"::Complete) THEN
          EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:249` — `TransferLine.SETCURRENTKEY("Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:250` — `TransferLine.SETRANGE("Document No.","No.");`
- **record_lookup** — IF (TransferLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:253` — `TotalNoOfRecords := TransferLine.COUNT;`
- **exit** — IF (TransferLine.FINDSET) THEN → IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) ELSE → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-from Code",
                   TransferOrder.CAPTION,DATABASE::"Transfer Line",0,"No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:263` — `EXIT(TRUE);`
- **exit** — IF (TransferLine.FINDSET) THEN → IF (RecordNo = TotalNoOfRecords) THEN → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-from Code",
                   TransferOrder.CAPTION,DATABASE::"Transfer Line",0,"No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:272` — `EXIT(TRUE);`

---

### Codeunit 5752.CreateFromOutbndTransferOrder

- Depth: 0
- Call path: Codeunit 5752.CreateFromOutbndTransferOrder
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 5 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:141` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Outbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:142` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Transfer Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:143` — `WhseRqst.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:144` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:145` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`

---

### Codeunit 5752.CreateFromPurchaseReturnOrder

- Depth: 0
- Call path: Codeunit 5752.CreateFromPurchaseReturnOrder
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 5 |
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:123` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Outbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:124` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:125` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:126` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:127` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`

---

### Codeunit 5752.CreateFromSalesOrder

- Depth: 0
- Call path: Codeunit 5752.CreateFromSalesOrder
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | MODIFY | 1 |
| Table 7320 | MODIFY | 1 |
| Table 5765 | READ | 5 |
| Table 7320 | READ | 2 |
| Table 37 | REF | 1 |
| Table 36 | WRITE | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:88` — `ERROR(Text003,FORMAT("Shipping Advice"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:90` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Outbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:91` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:92` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:93` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:94` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`
- **record_write** — IF (gDoc_WHShipmentNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:102` — `SalesHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:107` — `WhsShptHeader.SETFILTER(WhsShptHeader."No.",gDoc_WHShipmentNo);`
- **record_write** — IF (WhsShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:111` — `WhsShptHeader.MODIFY;`

---

### Codeunit 5752.CreateWhseShptFromServiceOrder

- Depth: 0
- Call path: Codeunit 5752.CreateWhseShptFromServiceOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:319-320` — `WITH WarehouseRequest DO BEGIN
        ServiceHeader.TESTFIELD("Release Status",ServiceHeader."Release Status"::"Released to Ship");`

---

### Codeunit 5752.EqualItemVariant

- Depth: 0
- Call path: Codeunit 5752.EqualItemVariant
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:375` — `EXIT((CurrItemVariant."Item No." = ItemNo) AND (CurrItemVariant.Code = VariantCode));`

---

### Codeunit 5752.GetOutboundDocs

- Depth: 0
- Call path: Codeunit 5752.GetOutboundDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | MODIFY | 1 |
| Table 5771 | READ | 1 |
| Table 7320 | READ | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:33` — `WhseShptHeader.FIND;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:36` — `WhseGetSourceFilterRec.SETRANGE(Type,WhseGetSourceFilterRec.Type::Outbound);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:42` — `WhseShptHeader.MODIFY;`

---

### Codeunit 5752.GetRequireShipRqst

- Depth: 0
- Call path: Codeunit 5752.GetRequireShipRqst
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (WhseRqst.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:363` — `WhseRqst.SETFILTER("Location Code",LocationCode);`

---

### Codeunit 5752.GetSingleOutboundDoc

- Depth: 0
- Call path: Codeunit 5752.GetSingleOutboundDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | MODIFY | 1 |
| Table 5765 | READ | 5 |
| Table 7320 | READ | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:51` — `WhseShptHeader.FIND;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:54` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Outbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:55` — `WhseRqst.SETRANGE("Location Code",WhseShptHeader."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:57` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:58` — `WhseRqst.SETRANGE("Completely Handled",FALSE);`
- **exit** — IF (SourceDocSelection.RUNMODAL <> ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:63` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:69` — `WhseRqst.SETRANGE("Location Code",WhseShptHeader."Location Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:75` — `WhseShptHeader.MODIFY;`

---

### Codeunit 5752.GetSingleWhsePickDoc

- Depth: 0
- Call path: Codeunit 5752.GetSingleWhsePickDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7325 | READ | 4 |
| Table 7327 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:158` — `PickWkshName.GET(CurrentWhseWkshTemplate,CurrentWhseWkshName,LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:161` — `WhsePickRqst.SETRANGE(Status,WhsePickRqst.Status::Released);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:162` — `WhsePickRqst.SETRANGE("Completely Picked",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:163` — `WhsePickRqst.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:164` — `WhsePickRqst.SETRANGE("Pick Exist",FALSE);`
- **exit** — IF (WhsePickDocSelection.RUNMODAL <> ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:170` — `EXIT;`

---

### Codeunit 5752.OpenWarehouseShipmentPage

- Depth: 0
- Call path: Codeunit 5752.OpenWarehouseShipmentPage
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 1 |
| Table 7320 | READ | 1 |

**Source-level effects by branch**

- **message** — IF (WarehouseRequest.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5752.txt:348` — `MESSAGE(Text004,WarehouseRequest.TABLECAPTION);`

---

### Codeunit 5752.SetItemVariant

- Depth: 0
- Call path: Codeunit 5752.SetItemVariant
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50107.BlockStocktakePurchaseHeader

- Depth: 1
- Call path: Codeunit 5752.CreateFromPurchaseReturnOrder → Codeunit 50107.BlockStocktakePurchaseHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 13 |
| Table 50063 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:29` — `PurchaseLine.RESET;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:30` — `PurchaseLine.SETRANGE("Document No.", PurchaseHeader."No.");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:31` — `PurchaseLine.SETRANGE("Document Type", PurchaseHeader."Document Type");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:32` — `PurchaseLine.SETRANGE(Type, PurchaseLine.Type::Item);`
- **exit** — IF ((PurchaseHeader."No." <> '')) THEN → IF (NOT PurchaseLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:34` — `EXIT;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:36` — `tblStocktake.RESET;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:37` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:38` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:41` — `tblStocktake.SETFILTER("Jenis Transaksi", 'IN|ALL')`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]) ELSE → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:43` — `tblStocktake.SETFILTER("Jenis Transaksi", 'OUT|ALL');`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:46-47` — `REPEAT
            PurchaseLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:48` — `PurchaseLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:49` — `PurchaseLine.SETRANGE("No.");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:51` — `PurchaseLine.SETFILTER("Location Code", tblStocktake."Location Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:55` — `PurchaseLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:57` — `PurchaseLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:59` — `PurchaseLine.SETFILTER("No.", tblStocktake."Item No.");`
- **error** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (PurchaseLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:61` — `ERROR(Text001, FORMAT(PurchaseLine."No."));`

---

### Codeunit 50107.BlockStocktakeSalesHeader

- Depth: 1
- Call path: Codeunit 5752.CreateFromSalesOrder → Codeunit 50107.BlockStocktakeSalesHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 16 |
| Table 50063 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:76` — `SalesLine.RESET;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:77` — `SalesLine.SETRANGE("Document No.", SalesHeader."No.");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:78` — `SalesLine.SETRANGE("Document Type", SalesHeader."Document Type");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:79` — `SalesLine.SETRANGE(Type, SalesLine.Type::Item);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:82` — `SalesLine.SETFILTER("Qty. To Whse. Shipment", '>%1', 0)`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:85` — `SalesLine.SETFILTER("Qty. to Ship", '<>%1', 0)`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:87` — `SalesLine.SETFILTER("Return Qty. to Receive", '<>%1', 0);`
- **exit** — IF ((SalesHeader."No." <> '')) THEN → IF (NOT SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:92` — `EXIT;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:94` — `tblStocktake.RESET;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:95` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:96` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:98` — `tblStocktake.SETFILTER("Jenis Transaksi", 'OUT|ALL')`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]) ELSE → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::"Credit Memo", SalesHeader."Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:100` — `tblStocktake.SETFILTER("Jenis Transaksi", 'IN|ALL');`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:103-104` — `REPEAT
            SalesLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:105` — `SalesLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:106` — `SalesLine.SETRANGE("No.");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:108` — `SalesLine.SETFILTER("Location Code", tblStocktake."Location Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:112` — `SalesLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:114` — `SalesLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:116` — `SalesLine.SETFILTER("No.", tblStocktake."Item No.");`
- **error** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:118` — `ERROR(Text001, FORMAT(SalesLine."No."));`

---

### Codeunit 50107.BlockStocktakeTransferHeader

- Depth: 1
- Call path: Codeunit 5752.CreateFromOutbndTransferOrder → Codeunit 50107.BlockStocktakeTransferHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50063 | READ | 5 |
| Table 5740 | READ | 2 |
| Table 5741 | READ | 15 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:132` — `TransferHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:133` — `TransferHeader.SETFILTER("No.", "Transfer Header"."No.");`
- **exit** — IF (NOT TransferHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:134` — `EXIT;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:138` — `TransferLine.RESET;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:139` — `TransferLine.SETRANGE("Document No.", TransferHeader."No.");`
- **exit** — IF ((TransferHeader."No." <> '')) THEN → IF (NOT TransferLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:140` — `EXIT;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:142` — `tblStocktake.RESET;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:143` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:144` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:145` — `tblStocktake.SETFILTER("Jenis Transaksi", 'ALL|'+JenisTransaksi);`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:148-149` — `REPEAT
            TransferLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:150` — `TransferLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:151` — `TransferLine.SETRANGE("Item No.");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:155` — `TransferLine.SETRANGE("Transfer-to Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:156` — `TransferLine.SETFILTER("Transfer-from Code", tblStocktake."Location Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (NOT TransferLine.FINDFIRST) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:162` — `TransferLine.SETRANGE("Transfer-from Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (NOT TransferLine.FINDFIRST) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:163` — `TransferLine.SETFILTER("Transfer-to Code", tblStocktake."Location Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:169` — `TransferLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:171` — `TransferLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:173` — `TransferLine.SETFILTER("Item No.", tblStocktake."Item No.");`
- **error** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (TransferLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50107.txt:175` — `ERROR(Text001, FORMAT(TransferLine."Item No."));`

---

### Codeunit 7310.Release

- Depth: 1
- Call path: Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7325 | DELETEALL | 1 |
| Table 14 | READ | 1 |
| Table 7321 | READ | 4 |
| Table 7325 | READ | 3 |
| Table 901 | READ | 6 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:31-33` — `WITH WhseShptHeader DO BEGIN
        IF Status = Status::Released THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:35` — `WhseShptLine.SETRANGE("No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:36` — `WhseShptLine.SETFILTER(Quantity,'<>0');`
- **error** — IF (NOT WhseShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:38` — `ERROR(Text000,TABLECAPTION,"No.");`
- **record_lookup** — IF ("Location Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:41` — `Location.GET("Location Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:43-44` — `REPEAT
          WhseShptLine.TESTFIELD("Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:45` — `WhseShptLine.TESTFIELD("Unit of Measure Code");`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:47` — `WhseShptLine.TESTFIELD("Zone Code");`
- **record_validation** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:49` — `WhseShptLine.TESTFIELD("Bin Code");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:52` — `AsmLine.SETCURRENTKEY("Document Type","Document No.",Type);`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:53` — `AsmLine.SETRANGE("Document Type",ATOLink."Assembly Document Type");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:54` — `AsmLine.SETRANGE("Document No.",ATOLink."Assembly Document No.");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:55` — `AsmLine.SETRANGE(Type,AsmLine.Type::Item);`
- **record_validation** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN → IF (AsmLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:57-59` — `REPEAT
                  IF AsmLine.CalcQtyToPickBase > 0 THEN
                    AsmLine.TESTFIELD("Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:70` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Shipment);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:71` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:72` — `WhsePickRqst.SETRANGE(Status,Status::Open);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:73` — `WhsePickRqst.DELETEALL(TRUE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:75` — `COMMIT;`

---

### Page 5784.SetOneCreatedShptHeader

- Depth: 1
- Call path: Codeunit 5752.GetOutboundDocs → Page 5784.SetOneCreatedShptHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5793.GetResult

- Depth: 1
- Call path: Codeunit 5752.GetSingleOutboundDoc → Page 5793.GetResult
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 7343.GetResult

- Depth: 1
- Call path: Codeunit 5752.GetSingleWhsePickDoc → Page 7343.GetResult
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5753.GetLastShptHeader

- Depth: 1
- Call path: Codeunit 5752.OpenWarehouseShipmentPage → Report 5753.GetLastShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5753.SetOneCreatedShptHeader

- Depth: 1
- Call path: Codeunit 5752.GetSingleOutboundDoc → Report 5753.SetOneCreatedShptHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | READ | 1 |

---

### Report 5753.SetSkipBlocked

- Depth: 1
- Call path: Codeunit 5752.GetSingleOutboundDoc → Report 5753.SetSkipBlocked
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 7304.SetPickWkshName

- Depth: 1
- Call path: Codeunit 5752.GetSingleWhsePickDoc → Report 7304.SetPickWkshName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 14.RequireShipment

- Depth: 1
- Call path: Codeunit 5752.GetRequireShipRqst → Table 14.RequireShipment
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
  - Evidence: `Table14.txt:488` — `EXIT(Location."Require Shipment");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:489` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:490` — `EXIT(WhseSetup."Require Shipment");`

---

### Table 7320.GetDocumentStatus

- Depth: 1
- Call path: Codeunit 5752.GetOutboundDocs → Table 7320.GetDocumentStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 15 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:441` — `WhseShptLine.SETRANGE("No.","No.");`
- **record_filter** — IF (LineNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:443` — `WhseShptLine.SETFILTER("Line No.",'<>%1',LineNo);`
- **exit** — IF (NOT WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:445` — `EXIT(WhseShptLine.Status::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:447` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Partially Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:449` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:451` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Partially Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:453` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:455` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Completely Picked");`
- **record_filter** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:457` — `WhseShptLine.SETFILTER(Status,'<%1',WhseShptLine.Status::"Completely Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:459` — `EXIT(WhseShptLine.Status::"Partially Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:461` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:464` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Completely Shipped");`
- **record_filter** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:466` — `WhseShptLine.SETFILTER(Status,'<%1',WhseShptLine.Status::"Completely Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:468` — `EXIT(WhseShptLine.Status::"Partially Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7320.txt:470` — `EXIT(WhseShptLine.Status);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7320.txt:473` — `EXIT(WhseShptLine.Status);`

---

### Codeunit 7310.CreateWhsePickRqst

- Depth: 2
- Call path: Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release → Codeunit 7310.CreateWhsePickRqst
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7325 | INSERT | 1 |
| Table 7325 | MODIFY | 1 |
| Table 7325 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (NOT WhsePickRqst.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7310.txt:134` — `WhsePickRqst.MODIFY;`

---

### Table 901.CalcQtyToPickBase

- Depth: 2
- Call path: Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release → Table 901.CalcQtyToPickBase
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table901.txt:1315` — `EXIT("Remaining Quantity (Base)" - (CalcQtyPickedNotConsumedBase + "Pick Qty. (Base)"));`

---

### Table 904.AsmExistsForWhseShptLine

- Depth: 2
- Call path: Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release → Table 904.AsmExistsForWhseShptLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:965` — `WhseShptLine.TESTFIELD("Assemble to Order",TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:966` — `WhseShptLine.TESTFIELD("Source Type",DATABASE::"Sales Line");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:967` — `SalesLine.GET(WhseShptLine."Source Subtype",WhseShptLine."Source No.",WhseShptLine."Source Line No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:968` — `EXIT(AsmExistsForSalesLine(SalesLine));`

---

### Table 14.RequirePicking

- Depth: 3
- Call path: Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release → Codeunit 7310.CreateWhsePickRqst → Table 14.RequirePicking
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

### Table 901.CalcQtyPickedNotConsumedBase

- Depth: 3
- Call path: Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release → Table 901.CalcQtyToPickBase → Table 901.CalcQtyPickedNotConsumedBase
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table901.txt:1325` — `EXIT("Qty. Picked (Base)" - "Consumed Quantity (Base)");`

---

### Table 904.AsmExistsForSalesLine

- Depth: 3
- Call path: Codeunit 5752.OpenWarehouseShipmentPage → Codeunit 7310.Release → Table 904.AsmExistsForWhseShptLine → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

---

## 4. Condition-to-data lineage

### Codeunit 5752.CheckAvailability

IF condition: ReservEntry.FINDSET
- Source: Codeunit5752.txt:301
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded
- Source: Codeunit5752.txt:307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: Inventory, QtyReservedForOrder, QtyBaseNeeded
  - Incoming path 2: IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: Inventory, QtyReservedForOrder, QtyBaseNeeded
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: Codeunit5752.txt:308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) = True
    - Unresolved incoming values: ShowError
  - Incoming path 2: IF (ReservEntry.FINDSET) = False -> IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) = True
    - Unresolved incoming values: ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.CheckSalesHeader

IF condition: SalesLine.FINDSET
- Source: Codeunit5752.txt:198
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine2.ISEMPTY
- Source: Codeunit5752.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: SalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: Codeunit5752.txt:203
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True
    - Unresolved incoming values: ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")
- Source: Codeunit5752.txt:213
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
  - SalesLine -> Table 37 (Sales Line).Variant Code [Field 5402, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = True
    - Unresolved incoming values: CurrItemVariant, SalesLine."No.", SalesLine."Variant Code"
  - Incoming path 2: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = False
    - Unresolved incoming values: CurrItemVariant, SalesLine."No.", SalesLine."Variant Code"
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = False
    - Unresolved incoming values: CurrItemVariant, SalesLine."No.", SalesLine."Variant Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",                    SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)
- Source: Codeunit5752.txt:216
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
  - SalesOrder.CAPTION: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = True -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = False
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
  - Incoming path 2: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = False
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = False
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecordNo = TotalNoOfRecords
- Source: Codeunit5752.txt:224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = True -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 210)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - Incoming path 2: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 210)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 210)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",                    SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)
- Source: Codeunit5752.txt:225
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
  - SalesOrder.CAPTION: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = True -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True -> IF (RecordNo = TotalNoOfRecords) = True
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
  - Incoming path 2: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True -> IF (RecordNo = TotalNoOfRecords) = True
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True -> IF (RecordNo = TotalNoOfRecords) = True
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, SalesLine."Location Code", SalesOrder.CAPTION, DATABASE, ShowError
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.CheckTransferHeader

IF condition: TransferLine.FINDSET
- Source: Codeunit5752.txt:251
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransferLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")
- Source: Codeunit5752.txt:256
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
  - TransferLine -> Table 5741 (Transfer Line).Variant Code [Field 30, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine.FINDSET) = True
    - Unresolved incoming values: CurrItemVariant, TransferLine."Item No.", TransferLine."Variant Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-from Code",                    TransferOrder.CAPTION,DATABASE::"Transfer Line",0,"No.",ShowError)
- Source: Codeunit5752.txt:259
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Transfer-from Code [Field 36, Code10]
  - TransferOrder.CAPTION: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = False
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, TransferLine."Transfer-from Code", TransferOrder.CAPTION, DATABASE, ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecordNo = TotalNoOfRecords
- Source: Codeunit5752.txt:267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = True
    - TotalNoOfRecords := TransferLine.COUNT (source line 253)
      - Upstream TransferLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - Incoming path 2: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = False -> IF (CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-fro…) = True
    - Unresolved incoming values: RecordNo, TotalNoOfRecords
  - Incoming path 3: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = False -> IF (CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-fro…) = False
    - Unresolved incoming values: RecordNo, TotalNoOfRecords
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-from Code",                    TransferOrder.CAPTION,DATABASE::"Transfer Line",0,"No.",ShowError)
- Source: Codeunit5752.txt:268
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Transfer-from Code [Field 36, Code10]
  - TransferOrder.CAPTION: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = True -> IF (RecordNo = TotalNoOfRecords) = True
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, TransferLine."Transfer-from Code", TransferOrder.CAPTION, DATABASE, ShowError
  - Incoming path 2: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = False -> IF (CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-fro…) = True -> IF (RecordNo = TotalNoOfRecords) = True
    - QtyOutstandingBase := TransferLine."Outstanding Qty. (Base)" (source line 265)
      - Upstream TransferLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: CurrItemVariant, TransferLine."Transfer-from Code", TransferOrder.CAPTION, DATABASE, ShowError
  - Incoming path 3: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = False -> IF (CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-fro…) = False -> IF (RecordNo = TotalNoOfRecords) = True
    - QtyOutstandingBase := TransferLine."Outstanding Qty. (Base)" (source line 265)
      - Upstream TransferLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: CurrItemVariant, TransferLine."Transfer-from Code", TransferOrder.CAPTION, DATABASE, ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.CreateFromSalesOrder

IF condition: WhseShpmntConflict("Document Type","No.","Shipping Advice")
- Source: Codeunit5752.txt:87
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gDoc_WHShipmentNo <> ''
- Source: Codeunit5752.txt:100
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = True
    - Unresolved incoming values: gDoc_WHShipmentNo
  - Incoming path 2: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = False
    - Unresolved incoming values: gDoc_WHShipmentNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsShptHeader.FINDFIRST
- Source: Codeunit5752.txt:108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = True -> IF (gDoc_WHShipmentNo <> '') = True
    - Unresolved incoming values: WhsShptHeader.FINDFIRST
  - Incoming path 2: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = False -> IF (gDoc_WHShipmentNo <> '') = True
    - Unresolved incoming values: WhsShptHeader.FINDFIRST
  - Incoming path 3: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = True -> IF (gDoc_WHShipmentNo <> '') = False
    - Unresolved incoming values: WhsShptHeader.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.GetRequireShipRqst

IF condition: WhseRqst.FINDSET
- Source: Codeunit5752.txt:356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> ''
- Source: Codeunit5752.txt:361
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRqst.FINDSET) = True
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.GetSingleOutboundDoc

IF condition: SourceDocSelection.RUNMODAL <> ACTION::LookupOK
- Source: Codeunit5752.txt:62
- Table field references:
  - SourceDocSelection.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceDocSelection.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.GetSingleWhsePickDoc

IF condition: WhsePickDocSelection.RUNMODAL <> ACTION::LookupOK
- Source: Codeunit5752.txt:169
- Table field references:
  - WhsePickDocSelection.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhsePickDocSelection.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.OpenWarehouseShipmentPage

IF condition: WarehouseRequest.FINDFIRST
- Source: Codeunit5752.txt:336
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WarehouseRequest.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gRec_WSH.GET(WarehouseShipmentHeader."No.")
- Source: Codeunit5752.txt:343
- Table field references:
  - WarehouseShipmentHeader -> Table 7320 (Warehouse Shipment Header).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WarehouseRequest.FINDFIRST) = True
    - Unresolved incoming values: WarehouseShipmentHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50107.BlockStocktakePurchaseHeader

IF condition: (PurchaseHeader."No." <> '')
- Source: Codeunit50107.txt:27
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchaseLine.FINDFIRST
- Source: Codeunit50107.txt:34
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]
- Source: Codeunit50107.txt:40
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True
    - Unresolved incoming values: PurchaseHeader."Document Type"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."Document Type"::"Return Order"]
- Source: Codeunit50107.txt:42
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False
    - Unresolved incoming values: PurchaseHeader."Document Type"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False
    - Unresolved incoming values: PurchaseHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake.FINDFIRST
- Source: Codeunit50107.txt:45
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 3: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))
- Source: Codeunit50107.txt:52
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 3: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')
- Source: Codeunit50107.txt:54
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
- Option member: Block Type::Item Category - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 3: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')
- Source: Codeunit50107.txt:56
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
- Option member: Block Type::Product Group - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 3: IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')
- Source: Codeunit50107.txt:58
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Option member: Block Type::Item - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 2: IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 3: IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseLine.FINDFIRST
- Source: Codeunit50107.txt:60
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
  - Incoming path 2: IF ((PurchaseHeader."No." <> '')) = True -> IF (NOT PurchaseLine.FINDFIRST) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
  - Incoming path 3: IF (NOT PurchaseLine.FINDFIRST) = True -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document …) = False -> IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."D…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50107.BlockStocktakeSalesHeader

IF condition: (SalesHeader."No." <> '')
- Source: Codeunit50107.txt:74
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseShipment
- Source: Codeunit50107.txt:81
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True
    - Unresolved incoming values: CreateWhseShipment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: Codeunit50107.txt:84
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order"
- Source: Codeunit50107.txt:86
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine.FINDFIRST
- Source: Codeunit50107.txt:92
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]
- Source: Codeunit50107.txt:97
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" IN [SalesHeader."Document Type"::"Credit Memo", SalesHeader."Document Type"::"Return Order"]
- Source: Codeunit50107.txt:99
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake.FINDFIRST
- Source: Codeunit50107.txt:102
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 3: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))
- Source: Codeunit50107.txt:109
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 2: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 3: IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')
- Source: Codeunit50107.txt:111
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
- Option member: Block Type::Item Category - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 2: IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 3: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')
- Source: Codeunit50107.txt:113
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
- Option member: Block Type::Product Group - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 2: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 3: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')
- Source: Codeunit50107.txt:115
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Option member: Block Type::Item - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 2: IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 3: IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDFIRST
- Source: Codeunit50107.txt:117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CreateWhseShipment) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 2: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - Incoming path 3: IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") = True -> IF (NOT SalesLine.FINDFIRST) = True -> IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::In…) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group …) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: SalesLine.FINDFIRST
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50107.BlockStocktakeTransferHeader

IF condition: NOT TransferHeader.FINDFIRST
- Source: Codeunit50107.txt:134
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransferHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransferHeader."No." <> '')
- Source: Codeunit50107.txt:136
- Table field references:
  - TransferHeader -> Table 5740 (Transfer Header).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True
    - Unresolved incoming values: TransferHeader."No."
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False
    - Unresolved incoming values: TransferHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TransferLine.FINDFIRST
- Source: Codeunit50107.txt:140
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False -> IF ((TransferHeader."No." <> '')) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake.FINDFIRST
- Source: Codeunit50107.txt:147
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - Incoming path 3: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = False
    - Unresolved incoming values: tblStocktake.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaksi"::ALL]
- Source: Codeunit50107.txt:153
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Jenis Transaksi [Field 7, Option]
- Option member: Jenis Transaksi::OUT - resolved; allowed values: IN, OUT, ALL
- Option member: Jenis Transaksi::ALL - resolved; allowed values: IN, OUT, ALL
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - Incoming path 3: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = False -> IF (tblStocktake.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TransferLine.FINDFIRST
- Source: Codeunit50107.txt:159
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - Incoming path 3: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = False -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transaksi"::ALL]
- Source: Codeunit50107.txt:160
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Jenis Transaksi [Field 7, Option]
- Option member: Jenis Transaksi::IN - resolved; allowed values: IN, OUT, ALL
- Option member: Jenis Transaksi::ALL - resolved; allowed values: IN, OUT, ALL
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - Incoming path 3: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = False -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True
    - Unresolved incoming values: tblStocktake."Jenis Transaksi"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))
- Source: Codeunit50107.txt:166
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 2: IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - Incoming path 3: IF ((TransferHeader."No." <> '')) = True -> IF (NOT TransferLine.FINDFIRST) = False -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True
    - Unresolved incoming values: tblStocktake."Item Category Code", tblStocktake."Product Group Code", tblStocktake."Item No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')
- Source: Codeunit50107.txt:168
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item Category Code [Field 1, Text250]
- Option member: Block Type::Item Category - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 2: IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - Incoming path 3: IF (NOT TransferLine.FINDFIRST) = False -> IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item Category Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')
- Source: Codeunit50107.txt:170
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Product Group Code [Field 2, Text250]
- Option member: Block Type::Product Group - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 2: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - Incoming path 3: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Product Group Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')
- Source: Codeunit50107.txt:172
- Table field references:
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Block Type [Field 11, Option]
  - tblStocktake -> Table 50063 (Setting Blocked Stocktake).Item No. [Field 3, Text250]
- Option member: Block Type::Item - resolved; allowed values: Item, Product Group, Item Category
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 2: IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - Incoming path 3: IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = False -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product…) = False
    - Unresolved incoming values: tblStocktake."Block Type", tblStocktake."Item No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferLine.FINDFIRST
- Source: Codeunit50107.txt:174
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - Incoming path 2: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - Incoming path 3: IF (tblStocktake.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaks…) = True -> IF (NOT TransferLine.FINDFIRST) = True -> IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transak…) = True -> IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Gro…) = True -> IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Ca…) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7310.Release

IF condition: NOT WhseShptLine.FIND('-')
- Source: Codeunit7310.txt:37
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" <> ''
- Source: Codeunit7310.txt:40
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7310.txt:46
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit7310.txt:48
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Assemble to Order"
- Source: Codeunit7310.txt:50
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Assemble to Order [Field 900, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseShptLine."Assemble to Order"
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseShptLine."Assemble to Order"
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseShptLine."Assemble to Order"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmLine.FINDSET
- Source: Codeunit7310.txt:56
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True -> IF (WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: AsmLine.FINDSET
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False -> IF ("Location Code" <> '') = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True -> IF (WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: AsmLine.FINDSET
  - Incoming path 3: IF (NOT WhseShptLine.FIND('-')) = True -> IF ("Location Code" <> '') = False -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Bin Mandatory") = True -> IF (WhseShptLine."Assemble to Order") = True
    - Unresolved incoming values: AsmLine.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 5753.SetOneCreatedShptHeader

IF condition: WhseShptHeader.FIND
- Source: Report5753.txt:452
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireShipment

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:487
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7320.GetDocumentStatus

IF condition: LineNo <> 0
- Source: Table7320.txt:442
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShptLine.FINDFIRST
- Source: Table7320.txt:444
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False
    - Unresolved incoming values: WhseShptLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:448
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:452
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:456
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:458
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:465
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: Table7320.txt:467
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7310.CreateWhsePickRqst

IF condition: NOT WhsePickRqst.INSERT
- Source: Codeunit7310.txt:133
- Table field references:
  - WhsePickRqst.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhsePickRqst.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePicking

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:495
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 7321 — Warehouse Shipment Line | DELETE | 1 | 0 |
| Table 900 — Assembly Header | DELETE | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 2 | 0 |
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 5770 — Warehouse Comment Line | DELETEALL | 2 | 1 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7325 — Whse. Pick Request | DELETEALL | 2 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 5770 — Warehouse Comment Line | INSERT | 3 | 1 |
| Table 7316 — Warehouse Receipt Header | INSERT | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | INSERT | 1 | 0 |
| Table 7325 — Whse. Pick Request | INSERT | 1 | 0 |
| Table 900 — Assembly Header | INSERT | 2 | 0 |
| Table 901 — Assembly Line | INSERT | 4 | 0 |
| Table 906 — Assembly Comment Line | INSERT | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 1 | 1 |
| Table 37 — Sales Line | MODIFY | 3 | 1 |
| Table 7316 — Warehouse Receipt Header | MODIFY | 3 | 1 |
| Table 7320 — Warehouse Shipment Header | MODIFY | 6 | 1 |
| Table 7321 — Warehouse Shipment Line | MODIFY | 1 | 0 |
| Table 7325 — Whse. Pick Request | MODIFY | 2 | 0 |
| Table 900 — Assembly Header | MODIFY | 5 | 0 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | MODIFYALL | 1 | 0 |
| Table 7325 — Whse. Pick Request | MODIFYALL | 1 | 0 |
| Table 14 — Location | READ | 15 | 0 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 18 — Customer | READ | 3 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 15 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 3 | 0 |
| Table 32 — Item Ledger Entry | READ | 19 | 0 |
| Table 336 — Tracking Specification | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 15 | 0 |
| Table 36 — Sales Header | READ | 4 | 0 |
| Table 37 — Sales Line | READ | 35 | 1 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 39 — Purchase Line | READ | 13 | 1 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 43 — Purch. Comment Line | READ | 5 | 1 |
| Table 44 — Sales Comment Line | READ | 5 | 1 |
| Table 50063 — Setting Blocked Stocktake | READ | 22 | 1 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5405 — Production Order | READ | 1 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5740 — Transfer Header | READ | 3 | 1 |
| Table 5741 — Transfer Line | READ | 20 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5748 — Inventory Comment Line | READ | 4 | 1 |
| Table 5765 — Warehouse Request | READ | 24 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 17 | 0 |
| Table 5769 — Warehouse Setup | READ | 10 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 7 | 1 |
| Table 5771 — Warehouse Source Filter | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 5 | 0 |
| Table 7302 — Bin Content | READ | 2 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 17 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 13 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 5 | 1 |
| Table 7320 — Warehouse Shipment Header | READ | 27 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 39 | 0 |
| Table 7325 — Whse. Pick Request | READ | 16 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 4 | 0 |
| Table 7327 — Whse. Worksheet Name | READ | 1 | 0 |
| Table 7354 — Bin | READ | 3 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 5 | 0 |
| Table 900 — Assembly Header | READ | 7 | 0 |
| Table 901 — Assembly Line | READ | 37 | 0 |
| Table 905 — Assembly Setup | READ | 2 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 911 — Posted Assembly Line | READ | 4 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 99000754 — Work Center | READ | 3 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 156 — Resource | REF | 2 | 0 |
| Table 27 — Item | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 12 | 1 |
| Table 39 — Purchase Line | REF | 5 | 1 |
| Table 5741 — Transfer Line | REF | 7 | 1 |
| Table 5902 — Service Line | REF | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | REF | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 1 | 0 |
| Table 900 — Assembly Header | REF | 1 | 0 |
| Table 901 — Assembly Line | REF | 2 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 23 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 18 — Customer | RELATION | 2 | 1 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 1 |
| Table 225 — Post Code | RELATION | 5 | 1 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 6 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 3 | 1 |
| Table 349 — Dimension Value | RELATION | 3 | 1 |
| Table 37 — Sales Line | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 1 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 7300 — Zone | RELATION | 5 | 0 |
| Table 7301 — Warehouse Employee | RELATION | 1 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7322 — Posted Whse. Shipment Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 14 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 2 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 1 | 0 |
| Table 39 — Purchase Line | SOURCE | 1 | 0 |
| Table 5405 — Production Order | SOURCE | 1 | 0 |
| Table 5407 — Prod. Order Component | SOURCE | 1 | 0 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 5741 — Transfer Line | SOURCE | 1 | 0 |
| Table 5765 — Warehouse Request | SOURCE | 2 | 0 |
| Table 5771 — Warehouse Source Filter | SOURCE | 1 | 0 |
| Table 5900 — Service Header | SOURCE | 1 | 0 |
| Table 5902 — Service Line | SOURCE | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | SOURCE | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | SOURCE | 1 | 0 |
| Table 7325 — Whse. Pick Request | SOURCE | 2 | 0 |
| Table 7333 — Whse. Internal Pick Header | SOURCE | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | SOURCE | 1 | 0 |
| Table 900 — Assembly Header | SOURCE | 1 | 0 |
| Table 901 — Assembly Line | SOURCE | 1 | 0 |
| Table 37 — Sales Line | VALIDATE | 5 | 1 |
| Table 7320 — Warehouse Shipment Header | VALIDATE | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | VALIDATE | 1 | 0 |
| Table 900 — Assembly Header | VALIDATE | 13 | 0 |
| Table 901 — Assembly Line | VALIDATE | 3 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 14 — Location | VAR | 15 | 0 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 16 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 3 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 5 | 0 |
| Table 336 — Tracking Specification | VAR | 4 | 0 |
| Table 337 — Reservation Entry | VAR | 8 | 0 |
| Table 36 — Sales Header | VAR | 8 | 1 |
| Table 37 — Sales Line | VAR | 35 | 1 |
| Table 38 — Purchase Header | VAR | 3 | 1 |
| Table 39 — Purchase Line | VAR | 1 | 1 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 1 | 1 |
| Table 44 — Sales Comment Line | VAR | 1 | 1 |
| Table 50063 — Setting Blocked Stocktake | VAR | 4 | 1 |
| Table 5401 — Item Variant | VAR | 6 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 5 | 1 |
| Table 5741 — Transfer Line | VAR | 2 | 1 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 1 | 1 |
| Table 5765 — Warehouse Request | VAR | 8 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 9 | 0 |
| Table 5769 — Warehouse Setup | VAR | 3 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 2 | 1 |
| Table 5771 — Warehouse Source Filter | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 2 | 0 |
| Table 7302 — Bin Content | VAR | 2 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 7312 — Warehouse Entry | VAR | 5 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 10 | 1 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 1 |
| Table 7320 — Warehouse Shipment Header | VAR | 28 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 15 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 7 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 1 | 0 |
| Table 7327 — Whse. Worksheet Name | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 4 | 0 |
| Table 79 — Company Information | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 90 — BOM Component | VAR | 4 | 0 |
| Table 900 — Assembly Header | VAR | 26 | 0 |
| Table 901 — Assembly Line | VAR | 27 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 3 | 0 |
| Table 905 — Assembly Setup | VAR | 2 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 910 — Posted Assembly Header | VAR | 2 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 3 | 0 |
| Table 36 — Sales Header | WRITE | 1 | 1 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5770 — Warehouse Comment Line | WRITE | 5 | 1 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | WRITE | 4 | 1 |
| Table 7320 — Warehouse Shipment Header | WRITE | 7 | 1 |
| Table 7321 — Warehouse Shipment Line | WRITE | 3 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 6 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 8 | 0 |
| Table 901 — Assembly Line | WRITE | 4 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5752.CreateFromOutbndTransferOrder | CHANGED | Codeunit 50107.BlockStocktakeTransferHeader | CUSTOM |
| Codeunit 5752.CreateFromOutbndTransferOrder | CHANGED | Codeunit 5752.CheckTransferHeader | MODIFIED_STANDARD |
| Codeunit 5752.CreateFromOutbndTransferOrder | CHANGED | Codeunit 5752.GetRequireShipRqst | MODIFIED_STANDARD |
| Codeunit 5752.CreateFromPurchaseReturnOrder | CHANGED | Codeunit 50107.BlockStocktakePurchaseHeader | CUSTOM |
| Codeunit 5752.CreateFromPurchaseReturnOrder | CHANGED | Codeunit 5752.GetRequireShipRqst | MODIFIED_STANDARD |
| Codeunit 5752.CreateFromSalesOrder | CHANGED | Codeunit 50107.BlockStocktakeSalesHeader | CUSTOM |
| Codeunit 5752.CreateFromSalesOrder | CHANGED | Codeunit 5752.CheckSalesHeader | MODIFIED_STANDARD |
| Codeunit 5752.CreateFromSalesOrder | CHANGED | Codeunit 5752.GetRequireShipRqst | MODIFIED_STANDARD |
| Codeunit 5752.CreateWhseShptFromServiceOrder | MODIFIED_STANDARD | Codeunit 5752.OpenWarehouseShipmentPage | CHANGED |
| Codeunit 5752.GetOutboundDocs | MODIFIED_STANDARD | Page 5784.SetOneCreatedShptHeader | STANDARD_UNCHANGED |
| Codeunit 5752.GetSingleOutboundDoc | MODIFIED_STANDARD | Page 5793.GetResult | STANDARD_UNCHANGED |
| Codeunit 5752.GetSingleOutboundDoc | MODIFIED_STANDARD | Report 5753.SetOneCreatedShptHeader | CHANGED |
| Codeunit 5752.GetSingleWhsePickDoc | CHANGED | Page 7343.GetResult | MODIFIED_STANDARD |
| Codeunit 5752.GetSingleWhsePickDoc | CHANGED | Report 7304.SetPickWkshName | STANDARD_UNCHANGED |
| Codeunit 5752.OpenWarehouseShipmentPage | CHANGED | Codeunit 7310.Release | MODIFIED_STANDARD |
| Codeunit 5752.OpenWarehouseShipmentPage | CHANGED | Report 5753.GetLastShptHeader | MODIFIED_STANDARD |
| Codeunit 7310.CreateWhsePickRqst | CHANGED | Table 14.RequirePicking | MODIFIED_STANDARD |
| Codeunit 7310.Release | MODIFIED_STANDARD | Codeunit 7310.CreateWhsePickRqst | CHANGED |
| Codeunit 7310.Release | MODIFIED_STANDARD | Table 901.CalcQtyToPickBase | STANDARD_UNCHANGED |
| Codeunit 7310.Release | MODIFIED_STANDARD | Table 904.AsmExistsForWhseShptLine | STANDARD_UNCHANGED |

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

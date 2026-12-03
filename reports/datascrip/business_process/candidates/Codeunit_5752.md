# NAV Business Process: Codeunit 5752

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5752`
- Maximum call depth: `2`
- Procedures discovered: `30`
- CALL edges: `32`
- Procedures with condition analysis: `30`
- Table metadata loaded: `57`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 30 |
| Call edges | 32 |
| Tables referenced | 79 |
| Unresolved call targets | 0 |
| Table usage READ | 479 |
| Table usage REF | 42 |
| Table usage RELATION | 84 |
| Table usage SOURCE | 21 |
| Table usage VAR | 315 |
| Table usage WRITE | 52 |
| Source effect commit | 1 |
| Source effect error | 7 |
| Source effect exit | 28 |
| Source effect message | 1 |
| Source effect record_filter | 113 |
| Source effect record_lookup | 9 |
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
  - Evidence: `AllObjects.txt:2886980` — `ReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886981` — `ReservEntry.SETRANGE("Item No.",CurrItemVariant."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886982` — `ReservEntry.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886983` — `ReservEntry.SETRANGE("Variant Code",CurrItemVariant.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886984` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886985` — `ReservEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886986` — `ReservEntry.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886987` — `ReservEntry.SETRANGE("Source ID",SourceID);`
- **record_lookup** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886989-2886990` — `REPEAT
            ReservEntry2.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **error** — IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886996` — `ERROR(Text002,CurrItemVariant."Item No.",LocationCode,FormCaption,SourceID);`
- **exit** — IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886997` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2886877-2886879` — `WITH SalesHeader DO BEGIN
        IF NOT ("Shipping Advice" = "Shipping Advice"::Complete) THEN
          EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886881` — `SalesLine.SETCURRENTKEY("Document Type",Type,"No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886882` — `SalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886883` — `SalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886884` — `SalesLine.SETRANGE(Type,SalesLine.Type::Item);`
- **record_filter** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886887` — `SalesLine2.SETCURRENTKEY("Document Type","Document No.","Location Code");`
- **record_filter** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886888` — `SalesLine2.SETFILTER("Location Code",'<> %1',SalesLine."Location Code");`
- **error** — IF (SalesLine.FINDSET) THEN → IF (NOT SalesLine2.ISEMPTY) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886891-2886892` — `ERROR(Text001,FIELDCAPTION("Shipping Advice"),"Shipping Advice",
                SalesOrder.CAPTION,"No.",SalesLine.Type);`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (NOT SalesLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886893` — `EXIT(TRUE);`
- **record_lookup** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886897` — `TotalNoOfRecords := SalesLine.COUNT;`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) ELSE → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",
                   SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886907` — `EXIT(TRUE);`
- **exit** — IF (SalesLine.FINDSET) THEN → IF (RecordNo = TotalNoOfRecords) THEN → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",
                   SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886916` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2886932-2886934` — `WITH TransferHeader DO BEGIN
        IF NOT ("Shipping Advice" = "Shipping Advice"::Complete) THEN
          EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886936` — `TransferLine.SETCURRENTKEY("Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886937` — `TransferLine.SETRANGE("Document No.","No.");`
- **record_lookup** — IF (TransferLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886940` — `TotalNoOfRecords := TransferLine.COUNT;`
- **exit** — IF (TransferLine.FINDSET) THEN → IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) ELSE → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-from Code",
                   TransferOrder.CAPTION,DATABASE::"Transfer Line",0,"No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886950` — `EXIT(TRUE);`
- **exit** — IF (TransferLine.FINDSET) THEN → IF (RecordNo = TotalNoOfRecords) THEN → IF (CheckAvailability(
                   CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-from Code",
                   TransferOrder.CAPTION,DATABASE::"Transfer Line",0,"No.",ShowError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886959` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2886828` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Outbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886829` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Transfer Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886830` — `WhseRqst.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886831` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886832` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`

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
  - Evidence: `AllObjects.txt:2886810` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Outbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886811` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886812` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886813` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886814` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`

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
| Table 5765 | READ | 5 |
| Table 7320 | READ | 2 |
| Table 37 | REF | 1 |
| Table 36 | WRITE | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886775` — `ERROR(Text003,FORMAT("Shipping Advice"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886777` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Outbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886778` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886779` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886780` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886781` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`
- **record_write** — IF (gDoc_WHShipmentNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886789` — `SalesHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886794` — `WhsShptHeader.SETFILTER(WhsShptHeader."No.",gDoc_WHShipmentNo);`
- **record_write** — IF (WhsShptHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886798` — `WhsShptHeader.MODIFY;`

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
  - Evidence: `AllObjects.txt:2887006-2887007` — `WITH WarehouseRequest DO BEGIN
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
  - Evidence: `AllObjects.txt:2887062` — `EXIT((CurrItemVariant."Item No." = ItemNo) AND (CurrItemVariant.Code = VariantCode));`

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
| Table 5771 | READ | 1 |
| Table 7320 | READ | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886720` — `WhseShptHeader.FIND;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886723` — `WhseGetSourceFilterRec.SETRANGE(Type,WhseGetSourceFilterRec.Type::Outbound);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886729` — `WhseShptHeader.MODIFY;`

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
  - Evidence: `AllObjects.txt:2887050` — `WhseRqst.SETFILTER("Location Code",LocationCode);`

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
| Table 5765 | READ | 5 |
| Table 7320 | READ | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886738` — `WhseShptHeader.FIND;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886741` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Outbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886742` — `WhseRqst.SETRANGE("Location Code",WhseShptHeader."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886744` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886745` — `WhseRqst.SETRANGE("Completely Handled",FALSE);`
- **exit** — IF (SourceDocSelection.RUNMODAL <> ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886750` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886756` — `WhseRqst.SETRANGE("Location Code",WhseShptHeader."Location Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886762` — `WhseShptHeader.MODIFY;`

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
  - Evidence: `AllObjects.txt:2886845` — `PickWkshName.GET(CurrentWhseWkshTemplate,CurrentWhseWkshName,LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886848` — `WhsePickRqst.SETRANGE(Status,WhsePickRqst.Status::Released);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886849` — `WhsePickRqst.SETRANGE("Completely Picked",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886850` — `WhsePickRqst.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886851` — `WhsePickRqst.SETRANGE("Pick Exist",FALSE);`
- **exit** — IF (WhsePickDocSelection.RUNMODAL <> ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2886857` — `EXIT;`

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
  - Evidence: `AllObjects.txt:2887035` — `MESSAGE(Text004,WarehouseRequest.TABLECAPTION);`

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
  - Evidence: `AllObjects.txt:2989685` — `PurchaseLine.RESET;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989686` — `PurchaseLine.SETRANGE("Document No.", PurchaseHeader."No.");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989687` — `PurchaseLine.SETRANGE("Document Type", PurchaseHeader."Document Type");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989688` — `PurchaseLine.SETRANGE(Type, PurchaseLine.Type::Item);`
- **exit** — IF ((PurchaseHeader."No." <> '')) THEN → IF (NOT PurchaseLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989690` — `EXIT;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989692` — `tblStocktake.RESET;`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989693` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989694` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989697` — `tblStocktake.SETFILTER("Jenis Transaksi", 'IN|ALL')`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]) ELSE → IF (PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::"Credit Memo", PurchaseHeader."Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989699` — `tblStocktake.SETFILTER("Jenis Transaksi", 'OUT|ALL');`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989702-2989703` — `REPEAT
            PurchaseLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989704` — `PurchaseLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989705` — `PurchaseLine.SETRANGE("No.");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989707` — `PurchaseLine.SETFILTER("Location Code", tblStocktake."Location Code");`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989711` — `PurchaseLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989713` — `PurchaseLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989715` — `PurchaseLine.SETFILTER("No.", tblStocktake."Item No.");`
- **error** — IF ((PurchaseHeader."No." <> '')) THEN → IF (PurchaseLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (PurchaseLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989717` — `ERROR(Text001, FORMAT(PurchaseLine."No."));`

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
  - Evidence: `AllObjects.txt:2989732` — `SalesLine.RESET;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989733` — `SalesLine.SETRANGE("Document No.", SalesHeader."No.");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989734` — `SalesLine.SETRANGE("Document Type", SalesHeader."Document Type");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989735` — `SalesLine.SETRANGE(Type, SalesLine.Type::Item);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989738` — `SalesLine.SETFILTER("Qty. To Whse. Shipment", '>%1', 0)`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989741` — `SalesLine.SETFILTER("Qty. to Ship", '<>%1', 0)`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (CreateWhseShipment) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) ELSE → IF (SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989743` — `SalesLine.SETFILTER("Return Qty. to Receive", '<>%1', 0);`
- **exit** — IF ((SalesHeader."No." <> '')) THEN → IF (NOT SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989748` — `EXIT;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989750` — `tblStocktake.RESET;`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989751` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989752` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989754` — `tblStocktake.SETFILTER("Jenis Transaksi", 'OUT|ALL')`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order, SalesHeader."Document Type"::Invoice]) ELSE → IF (SalesHeader."Document Type" IN [SalesHeader."Document Type"::"Credit Memo", SalesHeader."Document Type"::"Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989756` — `tblStocktake.SETFILTER("Jenis Transaksi", 'IN|ALL');`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989759-2989760` — `REPEAT
            SalesLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989761` — `SalesLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989762` — `SalesLine.SETRANGE("No.");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989764` — `SalesLine.SETFILTER("Location Code", tblStocktake."Location Code");`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989768` — `SalesLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989770` — `SalesLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989772` — `SalesLine.SETFILTER("No.", tblStocktake."Item No.");`
- **error** — IF ((SalesHeader."No." <> '')) THEN → IF (SalesLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (SalesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989774` — `ERROR(Text001, FORMAT(SalesLine."No."));`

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
  - Evidence: `AllObjects.txt:2989788` — `TransferHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989789` — `TransferHeader.SETFILTER("No.", "Transfer Header"."No.");`
- **exit** — IF (NOT TransferHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989790` — `EXIT;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989794` — `TransferLine.RESET;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989795` — `TransferLine.SETRANGE("Document No.", TransferHeader."No.");`
- **exit** — IF ((TransferHeader."No." <> '')) THEN → IF (NOT TransferLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989796` — `EXIT;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989798` — `tblStocktake.RESET;`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989799` — `tblStocktake.SETFILTER("Start Date", '<=%1', CURRENTDATETIME);`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989800` — `tblStocktake.SETFILTER("End Date", '>=%1', CURRENTDATETIME);`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989801` — `tblStocktake.SETFILTER("Jenis Transaksi", 'ALL|'+JenisTransaksi);`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (tblStocktake.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989804-2989805` — `REPEAT
            TransferLine.SETRANGE("Item Category Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989806` — `TransferLine.SETRANGE("Product Group Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989807` — `TransferLine.SETRANGE("Item No.");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989811` — `TransferLine.SETRANGE("Transfer-to Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::OUT,tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989812` — `TransferLine.SETFILTER("Transfer-from Code", tblStocktake."Location Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (NOT TransferLine.FINDFIRST) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989818` — `TransferLine.SETRANGE("Transfer-from Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (NOT TransferLine.FINDFIRST) THEN → IF (tblStocktake."Jenis Transaksi" IN [tblStocktake."Jenis Transaksi"::"IN",tblStocktake."Jenis Transaksi"::ALL]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989819` — `TransferLine.SETFILTER("Transfer-to Code", tblStocktake."Location Code");`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989825` — `TransferLine.SETFILTER("Item Category Code", tblStocktake."Item Category Code")`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989827` — `TransferLine.SETFILTER("Product Group Code", tblStocktake."Product Group Code")`
- **record_filter** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Item Category") AND (tblStocktake."Item Category Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::"Product Group") AND (tblStocktake."Product Group Code" <> '')) ELSE → IF ((tblStocktake."Block Type" = tblStocktake."Block Type"::Item) AND (tblStocktake."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989829` — `TransferLine.SETFILTER("Item No.", tblStocktake."Item No.");`
- **error** — IF ((TransferHeader."No." <> '')) THEN → IF (TransferLine.FINDFIRST AND ((tblStocktake."Item Category Code" <> '') OR (tblStocktake."Product Group Code" <> '') OR (tblStocktake."Item No." <> ''))) THEN → IF (TransferLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2989831` — `ERROR(Text001, FORMAT(TransferLine."Item No."));`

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
| Table 14 | READ | 1 |
| Table 7321 | READ | 4 |
| Table 7325 | READ | 3 |
| Table 901 | READ | 6 |
| Table 7325 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951507-2951509` — `WITH WhseShptHeader DO BEGIN
        IF Status = Status::Released THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951511` — `WhseShptLine.SETRANGE("No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951512` — `WhseShptLine.SETFILTER(Quantity,'<>0');`
- **error** — IF (NOT WhseShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951514` — `ERROR(Text000,TABLECAPTION,"No.");`
- **record_lookup** — IF ("Location Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951517` — `Location.GET("Location Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951519-2951520` — `REPEAT
          WhseShptLine.TESTFIELD("Item No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951521` — `WhseShptLine.TESTFIELD("Unit of Measure Code");`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951523` — `WhseShptLine.TESTFIELD("Zone Code");`
- **record_validation** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951525` — `WhseShptLine.TESTFIELD("Bin Code");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951528` — `AsmLine.SETCURRENTKEY("Document Type","Document No.",Type);`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951529` — `AsmLine.SETRANGE("Document Type",ATOLink."Assembly Document Type");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951530` — `AsmLine.SETRANGE("Document No.",ATOLink."Assembly Document No.");`
- **record_filter** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951531` — `AsmLine.SETRANGE(Type,AsmLine.Type::Item);`
- **record_validation** — IF (Location."Bin Mandatory") THEN → IF (WhseShptLine."Assemble to Order") THEN → IF (AsmLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951533-2951535` — `REPEAT
                  IF AsmLine.CalcQtyToPickBase > 0 THEN
                    AsmLine.TESTFIELD("Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951546` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Shipment);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951547` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951548` — `WhsePickRqst.SETRANGE(Status,Status::Open);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951549` — `WhsePickRqst.DELETEALL(TRUE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951551` — `COMMIT;`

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
  - Evidence: `AllObjects.txt:1637` — `EXIT(Location."Require Shipment");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1638` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1639` — `EXIT(WhseSetup."Require Shipment");`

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
  - Evidence: `AllObjects.txt:195516` — `WhseShptLine.SETRANGE("No.","No.");`
- **record_filter** — IF (LineNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195518` — `WhseShptLine.SETFILTER("Line No.",'<>%1',LineNo);`
- **exit** — IF (NOT WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195520` — `EXIT(WhseShptLine.Status::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195522` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Partially Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195524` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195526` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Partially Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195528` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195530` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Completely Picked");`
- **record_filter** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195532` — `WhseShptLine.SETFILTER(Status,'<%1',WhseShptLine.Status::"Completely Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195534` — `EXIT(WhseShptLine.Status::"Partially Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195536` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195539` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Completely Shipped");`
- **record_filter** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195541` — `WhseShptLine.SETFILTER(Status,'<%1',WhseShptLine.Status::"Completely Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195543` — `EXIT(WhseShptLine.Status::"Partially Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195545` — `EXIT(WhseShptLine.Status);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195548` — `EXIT(WhseShptLine.Status);`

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
| Table 7325 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (NOT WhsePickRqst.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951610` — `WhsePickRqst.MODIFY;`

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
  - Evidence: `AllObjects.txt:96920` — `EXIT("Remaining Quantity (Base)" - (CalcQtyPickedNotConsumedBase + "Pick Qty. (Base)"));`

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
  - Evidence: `AllObjects.txt:98000` — `WhseShptLine.TESTFIELD("Assemble to Order",TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:98001` — `WhseShptLine.TESTFIELD("Source Type",DATABASE::"Sales Line");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:98002` — `SalesLine.GET(WhseShptLine."Source Subtype",WhseShptLine."Source No.",WhseShptLine."Source Line No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:98003` — `EXIT(AsmExistsForSalesLine(SalesLine));`

---

## 4. Condition-to-data lineage

### Codeunit 5752.CheckAvailability

IF condition: ReservEntry.FINDSET
- Source: AllObjects.txt:2886988
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded
- Source: AllObjects.txt:2886994
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: Inventory, QtyReservedForOrder, QtyBaseNeeded
  - Incoming path 2: IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: Inventory, QtyReservedForOrder, QtyBaseNeeded
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2886995
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) = True
    - Unresolved incoming values: ShowError
  - Incoming path 2: IF (ReservEntry.FINDSET) = False -> IF (Inventory - ("Reserved Qty. on Inventory" - QtyReservedForOrder) < QtyBaseNeeded) = True
    - Unresolved incoming values: ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.CheckSalesHeader

IF condition: SalesLine.FINDSET
- Source: AllObjects.txt:2886885
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine2.ISEMPTY
- Source: AllObjects.txt:2886889
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: SalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2886890
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True
    - Unresolved incoming values: ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")
- Source: AllObjects.txt:2886900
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
- Source: AllObjects.txt:2886903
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
- Source: AllObjects.txt:2886911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = True -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 2886897)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - Incoming path 2: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = True -> IF (ShowError) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 2886897)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (NOT SalesLine2.ISEMPTY) = False -> IF (EqualItemVariant(CurrItemVariant,SalesLine."No.",SalesLine."Variant Code")) = True
    - TotalNoOfRecords := SalesLine.COUNT (source line 2886897)
      - Upstream SalesLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,SalesLine."Location Code",                    SalesOrder.CAPTION,DATABASE::"Sales Line","Document Type","No.",ShowError)
- Source: AllObjects.txt:2886912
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
- Source: AllObjects.txt:2886938
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransferLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")
- Source: AllObjects.txt:2886943
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
  - TransferLine -> Table 5741 (Transfer Line).Variant Code [Field 30, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine.FINDSET) = True
    - Unresolved incoming values: CurrItemVariant, TransferLine."Item No.", TransferLine."Variant Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-from Code",                    TransferOrder.CAPTION,DATABASE::"Transfer Line",0,"No.",ShowError)
- Source: AllObjects.txt:2886946
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Transfer-from Code [Field 36, Code10]
  - TransferOrder.CAPTION: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = False
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, TransferLine."Transfer-from Code", TransferOrder.CAPTION, DATABASE, ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecordNo = TotalNoOfRecords
- Source: AllObjects.txt:2886954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = True
    - TotalNoOfRecords := TransferLine.COUNT (source line 2886940)
      - Upstream TransferLine.COUNT has no tracked assignment on this path
    - Unresolved incoming values: RecordNo
  - Incoming path 2: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = False -> IF (CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-fro…) = True
    - Unresolved incoming values: RecordNo, TotalNoOfRecords
  - Incoming path 3: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = False -> IF (CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-fro…) = False
    - Unresolved incoming values: RecordNo, TotalNoOfRecords
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-from Code",                    TransferOrder.CAPTION,DATABASE::"Transfer Line",0,"No.",ShowError)
- Source: AllObjects.txt:2886955
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Transfer-from Code [Field 36, Code10]
  - TransferOrder.CAPTION: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = True -> IF (RecordNo = TotalNoOfRecords) = True
    - Unresolved incoming values: CurrItemVariant, QtyOutstandingBase, TransferLine."Transfer-from Code", TransferOrder.CAPTION, DATABASE, ShowError
  - Incoming path 2: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = False -> IF (CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-fro…) = True -> IF (RecordNo = TotalNoOfRecords) = True
    - QtyOutstandingBase := TransferLine."Outstanding Qty. (Base)" (source line 2886952)
      - Upstream TransferLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: CurrItemVariant, TransferLine."Transfer-from Code", TransferOrder.CAPTION, DATABASE, ShowError
  - Incoming path 3: IF (TransferLine.FINDSET) = True -> IF (EqualItemVariant(CurrItemVariant,TransferLine."Item No.",TransferLine."Variant Code")) = False -> IF (CheckAvailability(                    CurrItemVariant,QtyOutstandingBase,TransferLine."Transfer-fro…) = False -> IF (RecordNo = TotalNoOfRecords) = True
    - QtyOutstandingBase := TransferLine."Outstanding Qty. (Base)" (source line 2886952)
      - Upstream TransferLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: CurrItemVariant, TransferLine."Transfer-from Code", TransferOrder.CAPTION, DATABASE, ShowError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.CreateFromSalesOrder

IF condition: WhseShpmntConflict("Document Type","No.","Shipping Advice")
- Source: AllObjects.txt:2886774
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gDoc_WHShipmentNo <> ''
- Source: AllObjects.txt:2886787
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = True
    - Unresolved incoming values: gDoc_WHShipmentNo
  - Incoming path 2: IF (WhseShpmntConflict("Document Type","No.","Shipping Advice")) = False
    - Unresolved incoming values: gDoc_WHShipmentNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsShptHeader.FINDFIRST
- Source: AllObjects.txt:2886795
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
- Source: AllObjects.txt:2887043
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> ''
- Source: AllObjects.txt:2887048
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRqst.FINDSET) = True
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.GetSingleOutboundDoc

IF condition: SourceDocSelection.RUNMODAL <> ACTION::LookupOK
- Source: AllObjects.txt:2886749
- Table field references:
  - SourceDocSelection.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceDocSelection.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.GetSingleWhsePickDoc

IF condition: WhsePickDocSelection.RUNMODAL <> ACTION::LookupOK
- Source: AllObjects.txt:2886856
- Table field references:
  - WhsePickDocSelection.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhsePickDocSelection.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5752.OpenWarehouseShipmentPage

IF condition: WarehouseRequest.FINDFIRST
- Source: AllObjects.txt:2887023
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WarehouseRequest.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: gRec_WSH.GET(WarehouseShipmentHeader."No.")
- Source: AllObjects.txt:2887030
- Table field references:
  - WarehouseShipmentHeader -> Table 7320 (Warehouse Shipment Header).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WarehouseRequest.FINDFIRST) = True
    - Unresolved incoming values: WarehouseShipmentHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50107.BlockStocktakePurchaseHeader

IF condition: (PurchaseHeader."No." <> '')
- Source: AllObjects.txt:2989683
- Table field references:
  - PurchaseHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PurchaseLine.FINDFIRST
- Source: AllObjects.txt:2989690
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PurchaseHeader."No." <> '')) = True
    - Unresolved incoming values: PurchaseLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchaseHeader."Document Type" IN [PurchaseHeader."Document Type"::Order, PurchaseHeader."Document Type"::Invoice]
- Source: AllObjects.txt:2989696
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
- Source: AllObjects.txt:2989698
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
- Source: AllObjects.txt:2989701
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
- Source: AllObjects.txt:2989708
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
- Source: AllObjects.txt:2989710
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
- Source: AllObjects.txt:2989712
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
- Source: AllObjects.txt:2989714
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
- Source: AllObjects.txt:2989716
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
- Source: AllObjects.txt:2989730
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateWhseShipment
- Source: AllObjects.txt:2989737
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True
    - Unresolved incoming values: CreateWhseShipment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: AllObjects.txt:2989740
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::"Return Order"
- Source: AllObjects.txt:2989742
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesHeader."No." <> '')) = True -> IF (CreateWhseShipment) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine.FINDFIRST
- Source: AllObjects.txt:2989748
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
- Source: AllObjects.txt:2989753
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
- Source: AllObjects.txt:2989755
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
- Source: AllObjects.txt:2989758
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
- Source: AllObjects.txt:2989765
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
- Source: AllObjects.txt:2989767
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
- Source: AllObjects.txt:2989769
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
- Source: AllObjects.txt:2989771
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
- Source: AllObjects.txt:2989773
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
- Source: AllObjects.txt:2989790
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransferHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransferHeader."No." <> '')
- Source: AllObjects.txt:2989792
- Table field references:
  - TransferHeader -> Table 5740 (Transfer Header).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True
    - Unresolved incoming values: TransferHeader."No."
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False
    - Unresolved incoming values: TransferHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TransferLine.FINDFIRST
- Source: AllObjects.txt:2989796
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TransferHeader.FINDFIRST) = True -> IF ((TransferHeader."No." <> '')) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
  - Incoming path 2: IF (NOT TransferHeader.FINDFIRST) = False -> IF ((TransferHeader."No." <> '')) = True
    - Unresolved incoming values: TransferLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tblStocktake.FINDFIRST
- Source: AllObjects.txt:2989803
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
- Source: AllObjects.txt:2989809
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
- Source: AllObjects.txt:2989815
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
- Source: AllObjects.txt:2989816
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
- Source: AllObjects.txt:2989822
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
- Source: AllObjects.txt:2989824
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
- Source: AllObjects.txt:2989826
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
- Source: AllObjects.txt:2989828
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
- Source: AllObjects.txt:2989830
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
- Source: AllObjects.txt:2951513
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Location Code" <> ''
- Source: AllObjects.txt:2951516
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FIND('-')) = True
  - Incoming path 2: IF (NOT WhseShptLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2951522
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
- Source: AllObjects.txt:2951524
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
- Source: AllObjects.txt:2951526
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
- Source: AllObjects.txt:2951532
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
- Source: AllObjects.txt:1468704
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseShptHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireShipment

IF condition: Location.GET(LocationCode)
- Source: AllObjects.txt:1636
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7320.GetDocumentStatus

IF condition: LineNo <> 0
- Source: AllObjects.txt:195517
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShptLine.FINDFIRST
- Source: AllObjects.txt:195519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False
    - Unresolved incoming values: WhseShptLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: AllObjects.txt:195523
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
- Source: AllObjects.txt:195527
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
- Source: AllObjects.txt:195531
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
- Source: AllObjects.txt:195533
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
- Source: AllObjects.txt:195540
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
- Source: AllObjects.txt:195542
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
- Source: AllObjects.txt:2951609
- Table field references:
  - WhsePickRqst.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhsePickRqst.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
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
| Codeunit 7310.Release | MODIFIED_STANDARD | Codeunit 7310.CreateWhsePickRqst | CHANGED |
| Codeunit 7310.Release | MODIFIED_STANDARD | Table 901.CalcQtyToPickBase | STANDARD_UNCHANGED |
| Codeunit 7310.Release | MODIFIED_STANDARD | Table 904.AsmExistsForWhseShptLine | STANDARD_UNCHANGED |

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

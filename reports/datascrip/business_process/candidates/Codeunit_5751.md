# NAV Business Process: Codeunit 5751

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5751`
- Maximum call depth: `5`
- Procedures discovered: `17`
- CALL edges: `15`
- Procedures with condition analysis: `17`
- Table metadata loaded: `46`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 17 |
| Call edges | 15 |
| Tables referenced | 46 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 7 |
| Table usage INSERT | 5 |
| Table usage MODIFY | 7 |
| Table usage READ | 250 |
| Table usage REF | 23 |
| Table usage RELATION | 28 |
| Table usage SOURCE | 17 |
| Table usage VALIDATE | 1 |
| Table usage VAR | 101 |
| Table usage WRITE | 19 |
| Source effect error | 3 |
| Source effect exit | 8 |
| Source effect object_run | 3 |
| Source effect record_filter | 84 |
| Source effect record_lookup | 3 |

## 3. Procedure call paths

### Codeunit 5751.CreateFromInbndTransferOrder

- Depth: 0
- Call path: Codeunit 5751.CreateFromInbndTransferOrder
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 6 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:154` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Inbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:155` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Transfer Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:156` — `WhseRqst.SETRANGE("Source Subtype",1);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:157` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:158` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`
- **object_run** — IF (WhseRqst.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:166` — `PAGE.RUN(PAGE::"Warehouse Receipt",WhseRcptHeader);`

---

### Codeunit 5751.CreateFromPurchOrder

- Depth: 0
- Call path: Codeunit 5751.CreateFromPurchOrder
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 6 |
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:100` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Inbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:101` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:102` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:103` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:104` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`
- **object_run** — IF (WhseRqst.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:112` — `PAGE.RUN(PAGE::"Warehouse Receipt",WhseRcptHeader);`

---

### Codeunit 5751.CreateFromSalesReturnOrder

- Depth: 0
- Call path: Codeunit 5751.CreateFromSalesReturnOrder
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 6 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:127` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Inbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:128` — `WhseRqst.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:129` — `WhseRqst.SETRANGE("Source Subtype","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:130` — `WhseRqst.SETRANGE("Source No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:131` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`
- **object_run** — IF (WhseRqst.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:139` — `PAGE.RUN(PAGE::"Warehouse Receipt",WhseRcptHeader);`

---

### Codeunit 5751.GetInboundDocs

- Depth: 0
- Call path: Codeunit 5751.GetInboundDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5771 | READ | 1 |
| Table 7316 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:26` — `WhseReceiptHeader.FIND;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:29` — `WhseGetSourceFilterRec.SETRANGE(Type,WhseGetSourceFilterRec.Type::Inbound);`

---

### Codeunit 5751.GetRequireReceiveRqst

- Depth: 0
- Call path: Codeunit 5751.GetRequireReceiveRqst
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
  - Evidence: `Codeunit5751.txt:209` — `WhseRqst.SETFILTER("Location Code",LocationCode);`

---

### Codeunit 5751.GetSingleInboundDoc

- Depth: 0
- Call path: Codeunit 5751.GetSingleInboundDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5765 | READ | 8 |
| Table 7301 | READ | 4 |
| Table 7316 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:42` — `WhseReceiptHeader.FIND;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:45` — `WhseRqst.SETRANGE(Type,WhseRqst.Type::Inbound);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:46` — `WhseRqst.SETRANGE("Location Code",WhseReceiptHeader."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:49` — `tWE.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:50` — `tWE.SETRANGE("User ID", USERID);`
- **record_filter** — IF (WhseReceiptHeader."Location Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:52` — `tWE.SETRANGE(Default, TRUE)`
- **record_filter** — IF (WhseReceiptHeader."Location Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:54` — `tWE.SETRANGE("Location Code", WhseReceiptHeader."Location Code");`
- **record_filter** — IF (tWE.FIND('-')) THEN → CASE (tWE."User Type Filter") = tWE."User Type Filter"::"Sales Admin" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:59-60` — `WhseRqst.SETFILTER("Source Document",'%1|%2|%3',WhseRqst."Source Document"::"Sales Order"
              ,WhseRqst."Source Document"::"Sales Return Order",WhseRqst."Source Document"::"Inbound Transfer");`
- **record_filter** — IF (tWE.FIND('-')) THEN → CASE (tWE."User Type Filter") = tWE."User Type Filter"::Purchaser (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:62-63` — `WhseRqst.SETFILTER("Source Document",'%1|%2',WhseRqst."Source Document"::"Purchase Order"
              ,WhseRqst."Source Document"::"Purchase Return Order");`
- **record_filter** — IF (tWE.FIND('-')) THEN → CASE (tWE."User Type Filter") = tWE."User Type Filter"::"SA-Sales" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:65-66` — `WhseRqst.SETFILTER("Source Document",'%1|%2',WhseRqst."Source Document"::"Sales Order"
              ,WhseRqst."Source Document"::"Sales Return Order");`
- **record_filter** — IF (tWE.FIND('-')) THEN → CASE (tWE."User Type Filter") = tWE."User Type Filter"::"SA-P2B" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:68-69` — `WhseRqst.SETFILTER("Source Document",'%1|%2',WhseRqst."Source Document"::"Sales Return Order"
            ,WhseRqst."Source Document"::"Inbound Transfer");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:75` — `WhseRqst.SETRANGE("Document Status",WhseRqst."Document Status"::Released);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:76` — `WhseRqst.SETRANGE("Completely Handled",FALSE);`
- **exit** — IF (SourceDocSelection.RUNMODAL <> ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:81` — `EXIT;`

---

### Codeunit 5751.GetSingleWhsePutAwayDoc

- Depth: 0
- Call path: Codeunit 5751.GetSingleWhsePutAwayDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7324 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:178` — `WhsePutAwayRqst.SETRANGE("Completely Put Away",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:179` — `WhsePutAwayRqst.SETRANGE("Location Code",LocationCode);`
- **exit** — IF (WhsePutAwayDocSelection.RUNMODAL <> ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5751.txt:185` — `EXIT;`

---

### Codeunit 50107.BlockStocktakePurchaseHeader

- Depth: 1
- Call path: Codeunit 5751.CreateFromPurchOrder → Codeunit 50107.BlockStocktakePurchaseHeader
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
- Call path: Codeunit 5751.CreateFromSalesReturnOrder → Codeunit 50107.BlockStocktakeSalesHeader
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
- Call path: Codeunit 5751.CreateFromInbndTransferOrder → Codeunit 50107.BlockStocktakeTransferHeader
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

### Page 5784.SetOneCreatedReceiptHeader

- Depth: 1
- Call path: Codeunit 5751.GetInboundDocs → Page 5784.SetOneCreatedReceiptHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5793.GetResult

- Depth: 1
- Call path: Codeunit 5751.GetSingleInboundDoc → Page 5793.GetResult
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 7334.GetResult

- Depth: 1
- Call path: Codeunit 5751.GetSingleWhsePutAwayDoc → Page 7334.GetResult
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5753.GetLastReceiptHeader

- Depth: 1
- Call path: Codeunit 5751.CreateFromInbndTransferOrder → Report 5753.GetLastReceiptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5753.SetOneCreatedReceiptHeader

- Depth: 1
- Call path: Codeunit 5751.GetSingleInboundDoc → Report 5753.SetOneCreatedReceiptHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7316 | READ | 1 |

---

### Report 7306.SetWhseWkshName

- Depth: 1
- Call path: Codeunit 5751.GetSingleWhsePutAwayDoc → Report 7306.SetWhseWkshName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 14.RequireReceive

- Depth: 1
- Call path: Codeunit 5751.GetRequireReceiveRqst → Table 14.RequireReceive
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
  - Evidence: `Table14.txt:504` — `EXIT(Location."Require Receive");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:505` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:506` — `EXIT(WhseSetup."Require Receive");`

---

## 4. Condition-to-data lineage

### Codeunit 5751.CreateFromInbndTransferOrder

IF condition: WhseRqst.FINDFIRST
- Source: Codeunit5751.txt:161
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5751.CreateFromPurchOrder

IF condition: WhseRqst.FINDFIRST
- Source: Codeunit5751.txt:107
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5751.CreateFromSalesReturnOrder

IF condition: WhseRqst.FINDFIRST
- Source: Codeunit5751.txt:134
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5751.GetRequireReceiveRqst

IF condition: WhseRqst.FINDSET
- Source: Codeunit5751.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseRqst.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> ''
- Source: Codeunit5751.txt:207
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseRqst.FINDSET) = True
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5751.GetSingleInboundDoc

IF condition: WhseReceiptHeader."Location Code" = ''
- Source: Codeunit5751.txt:51
- Table field references:
  - WhseReceiptHeader -> Table 7316 (Warehouse Receipt Header).Location Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseReceiptHeader."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tWE.FIND('-')
- Source: Codeunit5751.txt:55
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseReceiptHeader."Location Code" = '') = True
  - Incoming path 2: IF (WhseReceiptHeader."Location Code" = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: tWE."User Type Filter"
- Source: Codeunit5751.txt:57
- Table field references:
  - tWE -> Table 7301 (Warehouse Employee).User Type Filter [Field 50001, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceDocSelection.RUNMODAL <> ACTION::LookupOK
- Source: Codeunit5751.txt:80
- Table field references:
  - SourceDocSelection.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseReceiptHeader."Location Code" = '') = True -> IF (tWE.FIND('-')) = True -> CASE tWE."User Type Filter" IN (tWE."User Type Filter"::"Sales Admin")
    - Unresolved incoming values: SourceDocSelection.RUNMODAL, ACTION
  - Incoming path 2: IF (WhseReceiptHeader."Location Code" = '') = True -> IF (tWE.FIND('-')) = True -> CASE tWE."User Type Filter" IN (tWE."User Type Filter"::Purchaser)
    - Unresolved incoming values: SourceDocSelection.RUNMODAL, ACTION
  - Incoming path 3: IF (WhseReceiptHeader."Location Code" = '') = True -> IF (tWE.FIND('-')) = True -> CASE tWE."User Type Filter" IN (tWE."User Type Filter"::"SA-Sales")
    - Unresolved incoming values: SourceDocSelection.RUNMODAL, ACTION
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5751.GetSingleWhsePutAwayDoc

IF condition: WhsePutAwayDocSelection.RUNMODAL <> ACTION::LookupOK
- Source: Codeunit5751.txt:184
- Table field references:
  - WhsePutAwayDocSelection.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhsePutAwayDocSelection.RUNMODAL, ACTION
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

### Report 5753.SetOneCreatedReceiptHeader

IF condition: WhseReceiptHeader.FIND
- Source: Report5753.txt:462
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseReceiptHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireReceive

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:503
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 5770 — Warehouse Comment Line | DELETEALL | 1 | 1 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 5770 — Warehouse Comment Line | INSERT | 3 | 1 |
| Table 7316 — Warehouse Receipt Header | INSERT | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | INSERT | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | MODIFY | 3 | 1 |
| Table 7320 — Warehouse Shipment Header | MODIFY | 3 | 1 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 14 — Location | READ | 9 | 0 |
| Table 18 — Customer | READ | 2 | 0 |
| Table 27 — Item | READ | 7 | 1 |
| Table 32 — Item Ledger Entry | READ | 9 | 0 |
| Table 36 — Sales Header | READ | 2 | 0 |
| Table 37 — Sales Line | READ | 16 | 1 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 39 — Purchase Line | READ | 13 | 1 |
| Table 43 — Purch. Comment Line | READ | 5 | 1 |
| Table 44 — Sales Comment Line | READ | 5 | 1 |
| Table 50063 — Setting Blocked Stocktake | READ | 22 | 1 |
| Table 5405 — Production Order | READ | 1 | 0 |
| Table 5740 — Transfer Header | READ | 3 | 1 |
| Table 5741 — Transfer Line | READ | 15 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5748 — Inventory Comment Line | READ | 4 | 1 |
| Table 5765 — Warehouse Request | READ | 29 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 4 | 0 |
| Table 5769 — Warehouse Setup | READ | 5 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 4 | 1 |
| Table 5771 — Warehouse Source Filter | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 5 | 1 |
| Table 7302 — Bin Content | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 17 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 15 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 5 | 1 |
| Table 7320 — Warehouse Shipment Header | READ | 13 | 0 |
| Table 7324 — Whse. Put-away Request | READ | 2 | 0 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 99000754 — Work Center | READ | 3 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 37 — Sales Line | REF | 5 | 1 |
| Table 39 — Purchase Line | REF | 5 | 1 |
| Table 5741 — Transfer Line | REF | 5 | 1 |
| Table 5902 — Service Line | REF | 1 | 0 |
| Table 14 — Location | RELATION | 11 | 0 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 11 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 1 | 0 |
| Table 39 — Purchase Line | SOURCE | 1 | 0 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 5741 — Transfer Line | SOURCE | 1 | 0 |
| Table 5765 — Warehouse Request | SOURCE | 2 | 0 |
| Table 5771 — Warehouse Source Filter | SOURCE | 1 | 0 |
| Table 5900 — Service Header | SOURCE | 1 | 0 |
| Table 5902 — Service Line | SOURCE | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | SOURCE | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | SOURCE | 1 | 0 |
| Table 7324 — Whse. Put-away Request | SOURCE | 2 | 0 |
| Table 7331 — Whse. Internal Put-away Header | SOURCE | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | SOURCE | 1 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 14 — Location | VAR | 5 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 27 — Item | VAR | 5 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 3 | 1 |
| Table 37 — Sales Line | VAR | 1 | 1 |
| Table 38 — Purchase Header | VAR | 3 | 1 |
| Table 39 — Purchase Line | VAR | 1 | 1 |
| Table 43 — Purch. Comment Line | VAR | 1 | 1 |
| Table 44 — Sales Comment Line | VAR | 1 | 1 |
| Table 50063 — Setting Blocked Stocktake | VAR | 4 | 1 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 4 | 1 |
| Table 5741 — Transfer Line | VAR | 1 | 1 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 1 | 1 |
| Table 5765 — Warehouse Request | VAR | 6 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5771 — Warehouse Source Filter | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 2 | 1 |
| Table 7302 — Bin Content | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 7312 — Warehouse Entry | VAR | 5 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 15 | 1 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 1 |
| Table 7320 — Warehouse Shipment Header | VAR | 9 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 1 | 0 |
| Table 7324 — Whse. Put-away Request | VAR | 2 | 0 |
| Table 7354 — Bin | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5770 — Warehouse Comment Line | WRITE | 4 | 1 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | WRITE | 4 | 1 |
| Table 7320 — Warehouse Shipment Header | WRITE | 4 | 1 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5751.CreateFromInbndTransferOrder | CHANGED | Codeunit 50107.BlockStocktakeTransferHeader | CUSTOM |
| Codeunit 5751.CreateFromInbndTransferOrder | CHANGED | Codeunit 5751.GetRequireReceiveRqst | MODIFIED_STANDARD |
| Codeunit 5751.CreateFromInbndTransferOrder | CHANGED | Report 5753.GetLastReceiptHeader | MODIFIED_STANDARD |
| Codeunit 5751.CreateFromPurchOrder | CHANGED | Codeunit 50107.BlockStocktakePurchaseHeader | CUSTOM |
| Codeunit 5751.CreateFromPurchOrder | CHANGED | Codeunit 5751.GetRequireReceiveRqst | MODIFIED_STANDARD |
| Codeunit 5751.CreateFromPurchOrder | CHANGED | Report 5753.GetLastReceiptHeader | MODIFIED_STANDARD |
| Codeunit 5751.CreateFromSalesReturnOrder | CHANGED | Codeunit 50107.BlockStocktakeSalesHeader | CUSTOM |
| Codeunit 5751.CreateFromSalesReturnOrder | CHANGED | Codeunit 5751.GetRequireReceiveRqst | MODIFIED_STANDARD |
| Codeunit 5751.CreateFromSalesReturnOrder | CHANGED | Report 5753.GetLastReceiptHeader | MODIFIED_STANDARD |
| Codeunit 5751.GetInboundDocs | MODIFIED_STANDARD | Page 5784.SetOneCreatedReceiptHeader | STANDARD_UNCHANGED |
| Codeunit 5751.GetSingleInboundDoc | CHANGED | Page 5793.GetResult | STANDARD_UNCHANGED |
| Codeunit 5751.GetSingleWhsePutAwayDoc | MODIFIED_STANDARD | Page 7334.GetResult | STANDARD_UNCHANGED |
| Codeunit 5751.GetSingleWhsePutAwayDoc | MODIFIED_STANDARD | Report 7306.SetWhseWkshName | STANDARD_UNCHANGED |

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

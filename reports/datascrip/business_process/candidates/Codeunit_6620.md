# NAV Business Process: Codeunit 6620

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 6620`
- Maximum call depth: `2`
- Procedures discovered: `148`
- CALL edges: `268`
- Procedures with condition analysis: `148`
- Table metadata loaded: `113`
- Traversal truncated: `True`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 148 |
| Call edges | 268 |
| Tables referenced | 139 |
| Unresolved call targets | 0 |
| Table usage READ | 867 |
| Table usage REF | 33 |
| Table usage RELATION | 191 |
| Table usage VAR | 838 |
| Table usage WRITE | 109 |
| Source effect commit | 4 |
| Source effect error | 16 |
| Source effect exit | 139 |
| Source effect message | 17 |
| Source effect object_run | 10 |
| Source effect record_calculation | 7 |
| Source effect record_filter | 235 |
| Source effect record_lookup | 57 |
| Source effect record_validation | 209 |
| Source effect record_write | 73 |

## 3. Procedure call paths

### Codeunit 6620.AddItemLedgerEntry

- Depth: 0
- Call path: Codeunit 6620.AddItemLedgerEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((LotNo = '') AND (SerialNo = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935475` — `EXIT;`
- **exit** — IF (NOT ItemLedgerEntry.GET(EntryNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935478` — `EXIT;`

---

### Codeunit 6620.CalcDistributedQty

- Depth: 0
- Call path: Codeunit 6620.CalcDistributedQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934247-2934248` — `WITH ItemLedgEntry DO BEGIN
        TempItemTrkgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934249` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934250` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934251` — `TempItemTrkgEntry.SETFILTER("Source Ref. No.",'<%1',NextLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934252` — `TempItemTrkgEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934253` — `TempItemTrkgEntry.CALCSUMS("Quantity (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934254` — `TempItemTrkgEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934255` — `EXIT(TempItemTrkgEntry."Quantity (Base)");`

---

### Codeunit 6620.CalculateRevPurchLineAmount

- Depth: 0
- Call path: Codeunit 6620.CalculateRevPurchLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934777` — `PurchLine.VALIDATE("Direct Unit Cost",DirectUnitCost);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934778` — `PurchLine.VALIDATE("Line Discount Amount",LineDiscAmt);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934779` — `PurchLine.VALIDATE("Inv. Discount Amount",InvDiscAmt);`

---

### Codeunit 6620.CalculateRevSalesLineAmount

- Depth: 0
- Call path: Codeunit 6620.CalculateRevSalesLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934737` — `SalesLine.VALIDATE("Unit Price",UnitPrice);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934738` — `SalesLine.VALIDATE("Line Discount Amount",LineDiscAmt);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934739` — `SalesLine.VALIDATE("Inv. Discount Amount",InvDiscAmt);`

---

### Codeunit 6620.CalcVAT

- Depth: 0
- Call path: Codeunit 6620.CalcVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((ToPricesInclVAT = FromPricesInclVAT) OR (Value = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934555` — `EXIT;`

---

### Codeunit 6620.CheckAsmOrderAvailability

- Depth: 0
- Call path: Codeunit 6620.CheckAsmOrderAvailability
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935227` — `TempToAsmHeader.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935242` — `TempToAsmLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935246` — `TempToAsmLine.DELETEALL;`

---

### Codeunit 6620.CheckATOItemAvailable

- Depth: 0
- Call path: Codeunit 6620.CheckATOItemAvailable
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932392` — `EXIT;`

---

### Codeunit 6620.CheckCopyFromSalesCrMemoAvail

- Depth: 0
- Call path: Codeunit 6620.CheckCopyFromSalesCrMemoAvail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 115 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932335` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932337-2932338` — `WITH ToSalesLine DO BEGIN
        FromSalesCrMemoLine.SETRANGE("Document No.",FromSalesCrMemoHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932339` — `FromSalesCrMemoLine.SETRANGE(Type,FromSalesCrMemoLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932340` — `FromSalesCrMemoLine.SETFILTER("No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932341` — `FromSalesCrMemoLine.SETRANGE("Prepayment Line",FALSE);`

---

### Codeunit 6620.CheckCopyFromSalesHeaderAvail

- Depth: 0
- Call path: Codeunit 6620.CheckCopyFromSalesHeaderAvail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932197-2932199` — `WITH ToSalesHeader DO
        IF "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] THEN BEGIN
          FromSalesLine.SETRANGE("Document Type",FromSalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932200` — `FromSalesLine.SETRANGE("Document No.",FromSalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932201` — `FromSalesLine.SETRANGE(Type,FromSalesLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932202` — `FromSalesLine.SETFILTER("No.",'<>%1','');`

---

### Codeunit 6620.CheckCopyFromSalesInvoiceAvail

- Depth: 0
- Call path: Codeunit 6620.CheckCopyFromSalesInvoiceAvail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 113 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932276` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932278-2932279` — `WITH ToSalesLine DO BEGIN
        FromSalesInvLine.SETRANGE("Document No.",FromSalesInvHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932280` — `FromSalesInvLine.SETRANGE(Type,FromSalesInvLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932281` — `FromSalesInvLine.SETFILTER("No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932282` — `FromSalesInvLine.SETRANGE("Prepayment Line",FALSE);`

---

### Codeunit 6620.CheckCopyFromSalesRetRcptAvail

- Depth: 0
- Call path: Codeunit 6620.CheckCopyFromSalesRetRcptAvail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6661 | READ | 5 |

**Source-level effects by branch**

- **exit** — IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932306` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932308-2932309` — `WITH ToSalesLine DO BEGIN
        FromReturnRcptLine.SETRANGE("Document No.",FromReturnRcptHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932310` — `FromReturnRcptLine.SETRANGE(Type,FromReturnRcptLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932311` — `FromReturnRcptLine.SETFILTER("No.",'<>%1','');`

---

### Codeunit 6620.CheckCopyFromSalesShptAvail

- Depth: 0
- Call path: Codeunit 6620.CheckCopyFromSalesShptAvail
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 5 |

**Source-level effects by branch**

- **exit** — IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932236` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932238-2932239` — `WITH ToSalesLine DO BEGIN
        FromSalesShptLine.SETRANGE("Document No.",FromSalesShptHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932240` — `FromSalesShptLine.SETRANGE(Type,FromSalesShptLine.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932241` — `FromSalesShptLine.SETFILTER("No.",'<>%1','');`

---

### Codeunit 6620.CheckCreditLimit

- Depth: 0
- Call path: Codeunit 6620.CheckCreditLimit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (SkipTestCreditLimit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935277` — `EXIT;`

---

### Codeunit 6620.CheckFromPurchaseCrMemoHeader

- Depth: 0
- Call path: Codeunit 6620.CheckFromPurchaseCrMemoHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935630-2935631` — `WITH PurchaseHeaderTo DO BEGIN
        PurchCrMemoHdrFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935632` — `PurchCrMemoHdrFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935633` — `PurchCrMemoHdrFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935634` — `PurchCrMemoHdrFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935635` — `PurchCrMemoHdrFrom.TESTFIELD("Currency Code","Currency Code");`

---

### Codeunit 6620.CheckFromPurchaseHeader

- Depth: 0
- Call path: Codeunit 6620.CheckFromPurchaseHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935586-2935587` — `WITH PurchaseHeaderTo DO BEGIN
        PurchaseHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935588` — `PurchaseHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935589` — `PurchaseHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935590` — `PurchaseHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935591` — `PurchaseHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

---

### Codeunit 6620.CheckFromPurchaseInvHeader

- Depth: 0
- Call path: Codeunit 6620.CheckFromPurchaseInvHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935608-2935609` — `WITH PurchaseHeaderTo DO BEGIN
        PurchInvHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935610` — `PurchInvHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935611` — `PurchInvHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935612` — `PurchInvHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935613` — `PurchInvHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

---

### Codeunit 6620.CheckFromPurchaseRcptHeader

- Depth: 0
- Call path: Codeunit 6620.CheckFromPurchaseRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935597-2935598` — `WITH PurchaseHeaderTo DO BEGIN
        PurchRcptHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935599` — `PurchRcptHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935600` — `PurchRcptHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935601` — `PurchRcptHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935602` — `PurchRcptHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

---

### Codeunit 6620.CheckFromPurchaseReturnShptHeader

- Depth: 0
- Call path: Codeunit 6620.CheckFromPurchaseReturnShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935619-2935620` — `WITH PurchaseHeaderTo DO BEGIN
        ReturnShipmentHeaderFrom.TESTFIELD("Buy-from Vendor No.","Buy-from Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935621` — `ReturnShipmentHeaderFrom.TESTFIELD("Pay-to Vendor No.","Pay-to Vendor No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935622` — `ReturnShipmentHeaderFrom.TESTFIELD("Vendor Posting Group","Vendor Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935623` — `ReturnShipmentHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935624` — `ReturnShipmentHeaderFrom.TESTFIELD("Currency Code","Currency Code");`

---

### Codeunit 6620.CheckFromSalesCrMemoHeader

- Depth: 0
- Call path: Codeunit 6620.CheckFromSalesCrMemoHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935574-2935575` — `WITH SalesHeaderTo DO BEGIN
        SalesCrMemoHeaderFrom.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935576` — `SalesCrMemoHeaderFrom.TESTFIELD("Bill-to Customer No.","Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935577` — `SalesCrMemoHeaderFrom.TESTFIELD("Customer Posting Group","Customer Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935578` — `SalesCrMemoHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935579` — `SalesCrMemoHeaderFrom.TESTFIELD("Currency Code","Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935580` — `SalesCrMemoHeaderFrom.TESTFIELD("Prices Including VAT","Prices Including VAT");`

---

### Codeunit 6620.CheckFromSalesHeader

- Depth: 0
- Call path: Codeunit 6620.CheckFromSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935526-2935527` — `WITH SalesHeaderTo DO BEGIN
        SalesHeaderFrom.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935528` — `SalesHeaderFrom.TESTFIELD("Bill-to Customer No.","Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935529` — `SalesHeaderFrom.TESTFIELD("Customer Posting Group","Customer Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935530` — `SalesHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935531` — `SalesHeaderFrom.TESTFIELD("Currency Code","Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935532` — `SalesHeaderFrom.TESTFIELD("Prices Including VAT","Prices Including VAT");`

---

### Codeunit 6620.CheckFromSalesInvHeader

- Depth: 0
- Call path: Codeunit 6620.CheckFromSalesInvHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935550-2935551` — `WITH SalesHeaderTo DO BEGIN
        SalesInvoiceHeaderFrom.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935552` — `SalesInvoiceHeaderFrom.TESTFIELD("Bill-to Customer No.","Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935553` — `SalesInvoiceHeaderFrom.TESTFIELD("Customer Posting Group","Customer Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935554` — `SalesInvoiceHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935555` — `SalesInvoiceHeaderFrom.TESTFIELD("Currency Code","Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935556` — `SalesInvoiceHeaderFrom.TESTFIELD("Prices Including VAT","Prices Including VAT");`

---

### Codeunit 6620.CheckFromSalesReturnRcptHeader

- Depth: 0
- Call path: Codeunit 6620.CheckFromSalesReturnRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935562-2935563` — `WITH SalesHeaderTo DO BEGIN
        ReturnReceiptHeaderFrom.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935564` — `ReturnReceiptHeaderFrom.TESTFIELD("Bill-to Customer No.","Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935565` — `ReturnReceiptHeaderFrom.TESTFIELD("Customer Posting Group","Customer Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935566` — `ReturnReceiptHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935567` — `ReturnReceiptHeaderFrom.TESTFIELD("Currency Code","Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935568` — `ReturnReceiptHeaderFrom.TESTFIELD("Prices Including VAT","Prices Including VAT");`

---

### Codeunit 6620.CheckFromSalesShptHeader

- Depth: 0
- Call path: Codeunit 6620.CheckFromSalesShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935538-2935539` — `WITH SalesHeaderTo DO BEGIN
        SalesShipmentHeaderFrom.TESTFIELD("Sell-to Customer No.","Sell-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935540` — `SalesShipmentHeaderFrom.TESTFIELD("Bill-to Customer No.","Bill-to Customer No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935541` — `SalesShipmentHeaderFrom.TESTFIELD("Customer Posting Group","Customer Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935542` — `SalesShipmentHeaderFrom.TESTFIELD("Gen. Bus. Posting Group","Gen. Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935543` — `SalesShipmentHeaderFrom.TESTFIELD("Currency Code","Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935544` — `SalesShipmentHeaderFrom.TESTFIELD("Prices Including VAT","Prices Including VAT");`

---

### Codeunit 6620.CheckItemAvailable

- Depth: 0
- Call path: Codeunit 6620.CheckItemAvailable
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932362` — `EXIT;`
- **record_validation** — IF (ToSalesLine."Shipment Date" = 0D) THEN → IF (ToSalesHeader."Shipment Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932375` — `ToSalesLine.VALIDATE("Shipment Date",ToSalesHeader."Shipment Date")`
- **record_validation** — IF (ToSalesLine."Shipment Date" = 0D) THEN → IF (ToSalesHeader."Shipment Date" <> 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932377` — `ToSalesLine.VALIDATE("Shipment Date",WORKDATE);`

---

### Codeunit 6620.CheckItemAvailableTransfer

- Depth: 0
- Call path: Codeunit 6620.CheckItemAvailableTransfer
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935877` — `EXIT;`
- **record_validation** — IF (ToTransferLine."Shipment Date" = 0D) THEN → IF (ToTransferHeader."Shipment Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935881` — `ToTransferLine.VALIDATE("Shipment Date",ToTransferHeader."Shipment Date")`
- **record_validation** — IF (ToTransferLine."Shipment Date" = 0D) THEN → IF (ToTransferHeader."Shipment Date" <> 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935883` — `ToTransferLine.VALIDATE("Shipment Date",WORKDATE);`
- **error** — IF (ItemCheckAvail.TransferLineCheck(ToTransferLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935889` — `ERROR('Copy document cancelled');`

---

### Codeunit 6620.CheckPostedATOItemAvailable

- Depth: 0
- Call path: Codeunit 6620.CheckPostedATOItemAvailable
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932410` — `EXIT;`

---

### Codeunit 6620.CheckRounding

- Depth: 0
- Call path: Codeunit 6620.CheckRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 312 | READ | 1 |
| Table 93 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932049` — `PurchSetup.GET;`
- **record_lookup** — IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932051` — `Vendor.GET(FromPurchHeader."Pay-to Vendor No.");`
- **record_lookup** — IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932052` — `VendorPostingGroup.GET(Vendor."Vendor Posting Group");`
- **record_validation** — IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932053` — `VendorPostingGroup.TESTFIELD("Invoice Rounding Account");`

---

### Codeunit 6620.CheckUnappliedLines

- Depth: 0
- Call path: Codeunit 6620.CheckUnappliedLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — IF (SkippedLine AND MissingExCostRevLink) THEN → IF (NOT WarningDone) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935289` — `MESSAGE(Text030);`

---

### Codeunit 6620.CollectItemTrkgPerPstDocLine

- Depth: 0
- Call path: Codeunit 6620.CollectItemTrkgPerPstDocLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934321` — `TempTrkgItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934322` — `TempTrkgItemLedgEntry.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934324-2934327` — `WITH TempItemTrkgEntry DO
        IF FINDSET THEN
          REPEAT
            ItemLedgEntry.GET("Item Ledger Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934337` — `TempTrkgItemLedgEntry.INSERT;`

---

### Codeunit 6620.ConfirmApply

- Depth: 0
- Call path: Codeunit 6620.ConfirmApply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.ConvertFromBase

- Depth: 0
- Call path: Codeunit 6620.ConvertFromBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyAsmHeaderToAsmHeader

- Depth: 0
- Call path: Codeunit 6620.CopyAsmHeaderToAsmHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyAsmOrderToAsmOrder

- Depth: 0
- Call path: Codeunit 6620.CopyAsmOrderToAsmOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (ToAsmHeaderDocType = -1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934932` — `EXIT;`
- **record_lookup** — IF (BasicAsmOrderCopy) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934935` — `ToAsmHeader.GET(ToAsmHeaderDocType,ToAsmHeaderDocNo)`
- **exit** — IF (BasicAsmOrderCopy) ELSE → IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934938` — `EXIT;`
- **record_write** — IF (InclAsmHeader) THEN → IF (BasicAsmOrderCopy) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934947` — `TempToAsmHeader.INSERT;`
- **record_write** — IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) THEN → IF (ToSalesLine."Shipment Date" = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934968` — `ToSalesLine.MODIFY;`

---

### Codeunit 6620.CopyDocLines

- Depth: 0
- Call path: Codeunit 6620.CopyDocLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935265` — `EXIT;`
- **record_validation** — IF ((ToPurchLine.Type <> ToPurchLine.Type::" ") AND (ToPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935267` — `ToPurchLine.VALIDATE("Line Discount %",FromPurchLine."Line Discount %");`
- **record_validation** — IF ((ToPurchLine.Type <> ToPurchLine.Type::" ") AND (ToPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935268-2935270` — `ToPurchLine.VALIDATE(
          "Inv. Discount Amount",
          ROUND(FromPurchLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`

---

### Codeunit 6620.CopyFieldsFromOldProformaInvHeader

- Depth: 0
- Call path: Codeunit 6620.CopyFieldsFromOldProformaInvHeader
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyFieldsFromOldPurchHeader

- Depth: 0
- Call path: Codeunit 6620.CopyFieldsFromOldPurchHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyFieldsFromOldSalesHeader

- Depth: 0
- Call path: Codeunit 6620.CopyFieldsFromOldSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyFromPurchDocAssgntToLine

- Depth: 0
- Call path: Codeunit 6620.CopyFromPurchDocAssgntToLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5805 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932091-2932092` — `WITH FromPurchLine DO BEGIN
        FromItemChargeAssgntPurch.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932093` — `FromItemChargeAssgntPurch.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932094` — `FromItemChargeAssgntPurch.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932095` — `FromItemChargeAssgntPurch.SETRANGE("Document Line No.","Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932096-2932097` — `FromItemChargeAssgntPurch.SETFILTER(
          "Applies-to Doc. Type",'<>%1',"Document Type");`

---

### Codeunit 6620.CopyFromSalesDocAssgntToLine

- Depth: 0
- Call path: Codeunit 6620.CopyFromSalesDocAssgntToLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5809 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932064-2932065` — `WITH FromSalesLine DO BEGIN
        FromItemChargeAssgntSales.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932066` — `FromItemChargeAssgntSales.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932067` — `FromItemChargeAssgntSales.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932068` — `FromItemChargeAssgntSales.SETRANGE("Document Line No.","Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932069-2932070` — `FromItemChargeAssgntSales.SETFILTER(
          "Applies-to Doc. Type",'<>%1',"Document Type");`

---

### Codeunit 6620.CopyFromSalesToPurchDoc

- Depth: 0
- Call path: Codeunit 6620.CopyFromSalesToPurchDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |
| Table 38 | WRITE | 2 |

**Source-level effects by branch**

- **error** — IF (VendorNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931566` — `ERROR(Text011);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931570` — `ToPurchHeader.INSERT(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931571` — `ToPurchHeader.VALIDATE("Buy-from Vendor No.",VendorNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931572` — `ToPurchHeader.MODIFY(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931573` — `FromSalesLine.SETRANGE("Document Type",FromSalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931574` — `FromSalesLine.SETRANGE("Document No.",FromSalesHeader."No.");`
- **error** — IF (NOT FromSalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931576` — `ERROR(Text012);`

---

### Codeunit 6620.CopyItemTrackingEntries

- Depth: 0
- Call path: Codeunit 6620.CopyItemTrackingEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

---

### Codeunit 6620.CopyPostedAsmHeaderToAsmHeader

- Depth: 0
- Call path: Codeunit 6620.CopyPostedAsmHeaderToAsmHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyProformaInvLine

- Depth: 0
- Call path: Codeunit 6620.CopyProformaInvLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 311 | READ | 1 |
| Table 92 | READ | 1 |
| Table 50004 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProformaInvHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936163` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936166` — `SalesSetup.GET;`
- **record_lookup** — IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936168` — `CustPostingGroup.GET(Cust."Customer Posting Group");`
- **record_validation** — IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936169` — `CustPostingGroup.TESTFIELD("Invoice Rounding Account");`
- **exit** — IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND
         (FromSalesLine."Attached to Line No." <> 0) OR
         FromSalesLine."Prepayment Line" OR RoundingLineInserted) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936176` — `EXIT(FALSE);`
- **record_validation** — IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND
         (ToProformaInvLine."Document Type" IN [ToProformaInvLine."Document Type"::"Return Order",ToProformaInvLine."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936191` — `ToProformaInvLine.VALIDATE("Line Discount %");`
- **record_validation** — IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND
         (ToProformaInvLine."Document Type" IN [ToProformaInvLine."Document Type"::"Return Order",ToProformaInvLine."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936192` — `ToProformaInvLine.VALIDATE("Inv. Discount Amount",InvDiscountAmount);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936194` — `ToProformaInvLine.VALIDATE("Currency Code",FromSalesHeader."Currency Code");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936204` — `ToProformaInvLine.VALIDATE("Unit Price",FromSalesLine."Unit Price");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936205` — `ToProformaInvLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936206-2936208` — `ToProformaInvLine.VALIDATE(
            "Line Discount Amount",
            ROUND(FromSalesLine."Line Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936209-2936211` — `ToProformaInvLine.VALIDATE(
            "Inv. Discount Amount",
            ROUND(FromSalesLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936213` — `ToProformaInvLine.VALIDATE("Appl.-from Item Entry",FromSalesLine."Appl.-from Item Entry");`
- **record_validation** — IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936224` — `ToProformaInvLine.VALIDATE(Quantity,-FromSalesLine.Quantity);`
- **record_write** — IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936251` — `ToProformaInvLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936257` — `EXIT(TRUE);`

---

### Codeunit 6620.CopyPurchaseDocForInvoiceCancelling

- Depth: 0
- Call path: Codeunit 6620.CopyPurchaseDocForInvoiceCancelling
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopyPurchCrMemoLinesToDoc

- Depth: 0
- Call path: Codeunit 6620.CopyPurchCrMemoLinesToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 124 | READ | 1 |
| Table 125 | READ | 1 |
| Table 337 | READ | 3 |
| Table 337 | WRITE | 1 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933744` — `FromPurchLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933745` — `FromPurchLineBuf.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933746` — `TempItemTrkgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933747` — `TempItemTrkgEntry.DELETEALL;`
- **record_lookup** — IF (FromPurchCrMemoHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933758` — `FromPurchCrMemoHeader.GET("Document No.");`
- **record_write** — IF (NOT SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933799` — `FromPurchLineBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933806-2933808` — `WITH FromPurchLineBuf DO BEGIN
        // Sorting according to Purchase Line Document No.,Line No.
        SETCURRENTKEY("Document Type","Document No.","Line No.");`
- **record_lookup** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933837` — `FromPurchCrMemoLine.GET("Receipt No.","Return Shipment Line No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF ("Job No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933846` — `ItemLedgEntryBuf.SETFILTER("Entry Type",'<> %1',ItemLedgEntryBuf."Entry Type"::"Negative Adjmt.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933850` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933851` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933852` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933853` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.","Line No.");`

---

### Codeunit 6620.CopyPurchDoc

- Depth: 0
- Call path: Codeunit 6620.CopyPurchDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 44

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 120 | READ | 1 |
| Table 121 | READ | 2 |
| Table 122 | READ | 1 |
| Table 123 | READ | 2 |
| Table 124 | READ | 1 |
| Table 125 | READ | 2 |
| Table 23 | READ | 2 |
| Table 25 | READ | 8 |
| Table 3 | READ | 1 |
| Table 38 | READ | 1 |
| Table 39 | READ | 11 |
| Table 6650 | READ | 1 |
| Table 6651 | READ | 2 |
| Table 98 | READ | 1 |
| Table 13 | REF | 1 |
| Table 23 | REF | 1 |
| Table 5071 | REF | 1 |
| Table 5714 | REF | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (FromDocNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931230` — `ERROR(Text000);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931242` — `FromPurchHeader.GET(PurchHeaderDocType(FromDocType),FromDocNo);`
- **error** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" → IF ((FromPurchHeader."Document Type" = "Document Type") AND
                 (FromPurchHeader."No." = "No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931248` — `ERROR(Text001,"Document Type","No.");`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931254` — `FromPurchRcptHeader.GET(FromDocNo);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931260` — `FromPurchInvHeader.GET(FromDocNo);`
- **record_validation** — CASE (FromDocType) = PurchDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931261` — `FromPurchInvHeader.TESTFIELD("Prepayment Invoice",FALSE);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Return Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931268` — `FromReturnShptHeader.GET(FromDocNo);`
- **record_lookup** — CASE (FromDocType) = PurchDocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931274` — `FromPurchCrMemoHeader.GET(FromDocNo);`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931285` — `ToPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931286` — `ToPurchLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931288` — `ToPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931289` — `ToPurchLine.SETRANGE("Document No.","No.");`
- **commit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (ToPurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931292` — `COMMIT;`
- **exit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (ToPurchLine.FINDFIRST) THEN → IF (NOT
                 CONFIRM(
                   Text002 +
                   Text003,TRUE,
                   "Document Type","No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931299` — `EXIT;`
- **record_write** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (ToPurchLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931300` — `ToPurchLine.DELETEALL(TRUE);`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931383` — `VendLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (FromDocType = PurchDocType::"Posted Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931385` — `VendLedgEntry.SETRANGE("Document Type",VendLedgEntry."Document Type"::Invoice)`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (FromDocType = PurchDocType::"Posted Invoice") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931387` — `VendLedgEntry.SETRANGE("Document Type",VendLedgEntry."Document Type"::"Credit Memo");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931388` — `VendLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931389` — `VendLedgEntry.SETRANGE("Vendor No.","Pay-to Vendor No.");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931390` — `VendLedgEntry.SETRANGE(Open,TRUE);`
- **record_calculation** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (VendLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931399` — `VendLedgEntry.CALCFIELDS("Remaining Amount");`
- **object_run** — IF (IncludeHeader) THEN → IF (((FromDocType = PurchDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = PurchDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (VendLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931403` — `CODEUNIT.RUN(CODEUNIT::"Vend. Entry-Edit",VendLedgEntry);`
- **record_lookup** — IF (IncludeHeader) THEN → IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931413` — `GLSetup.GET;`
- **record_lookup** — IF (IncludeHeader) THEN → IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN → IF (("Payment Terms Code" <> '') AND ("Document Date" <> 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931416` — `PaymentTerms.GET("Payment Terms Code")`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931443` — `FromPurchLine.RESET;`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931444` — `FromPurchLine.SETRANGE("Document Type",FromPurchHeader."Document Type");`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931445` — `FromPurchLine.SETRANGE("Document No.",FromPurchHeader."No.");`
- **record_filter** — CASE (FromDocType) = PurchDocType::Quote,
          PurchDocType::"Blanket Order",
          PurchDocType::Order,
          PurchDocType::Invoice,
          PurchDocType::"Return Order",
          PurchDocType::"Credit Memo" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931447` — `FromPurchLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931462` — `FromPurchRcptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931463` — `FromPurchRcptLine.SETRANGE("Document No.",FromPurchRcptHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931465` — `FromPurchRcptLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931471` — `FromPurchInvLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931472` — `FromPurchInvLine.SETRANGE("Document No.",FromPurchInvHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931474` — `FromPurchInvLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931480` — `FromReturnShptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931481` — `FromReturnShptLine.SETRANGE("Document No.",FromReturnShptHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931483` — `FromReturnShptLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931489` — `FromPurchCrMemoLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931490` — `FromPurchCrMemoLine.SETRANGE("Document No.",FromPurchCrMemoHeader."No.");`
- **record_filter** — IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931492` — `FromPurchCrMemoLine.SETFILTER(Quantity,'<=0');`
- **message** — CASE (TRUE) = MissingExCostRevLink AND (LinesNotCopied <> 0) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931521` — `MESSAGE(Text019 + Text020 + Text004);`
- **message** — CASE (TRUE) = MissingExCostRevLink (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931523` — `MESSAGE(Text019);`
- **message** — CASE (TRUE) = LinesNotCopied <> 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931525` — `MESSAGE(Text004);`

---

### Codeunit 6620.CopyPurchExtTextLines

- Depth: 0
- Call path: Codeunit 6620.CopyPurchExtTextLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934388` — `ToPurchLine2.INSERT;`

---

### Codeunit 6620.CopyPurchInvExtTextToDoc

- Depth: 0
- Call path: Codeunit 6620.CopyPurchInvExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933695` — `ToPurchLine2.SETRANGE("Document No.",ToPurchLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933696` — `ToPurchLine2.SETRANGE("Attached to Line No.",ToPurchLine."Line No.");`

---

### Codeunit 6620.CopyPurchInvLinesToDoc

- Depth: 0
- Call path: Codeunit 6620.CopyPurchInvLinesToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 122 | READ | 1 |
| Table 123 | READ | 1 |
| Table 337 | READ | 3 |
| Table 337 | WRITE | 1 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933557` — `FromPurchLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933558` — `FromPurchLineBuf.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933559` — `TempItemTrkgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933560` — `TempItemTrkgEntry.DELETEALL;`
- **record_lookup** — IF (FromPurchInvHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933571` — `FromPurchInvHeader.GET("Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933574` — `FromPurchInvHeader.TESTFIELD("Prices Including VAT",ToPurchHeader."Prices Including VAT");`
- **record_write** — IF (NOT SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933613` — `FromPurchLineBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933619-2933621` — `WITH FromPurchLineBuf DO BEGIN
        // Sorting according to Purchase Line Document No.,Line No.
        SETCURRENTKEY("Document Type","Document No.","Line No.");`
- **record_lookup** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933650` — `FromPurchInvLine.GET("Receipt No.","Return Shipment Line No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF ("Job No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933659` — `ItemLedgEntryBuf.SETFILTER("Entry Type",'<> %1',ItemLedgEntryBuf."Entry Type"::"Negative Adjmt.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933663` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933664` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933665` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopyPurchLine(
                   ToPurchHeader,ToPurchLine,FromPurchHeader,
                   FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933666` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.","Line No.");`

---

### Codeunit 6620.CopyPurchLine

- Depth: 0
- Call path: Codeunit 6620.CopyPurchLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND
         (FromPurchLine."Attached to Line No." <> 0) OR
         FromPurchLine."Prepayment Line" OR RoundingLineInserted) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931900` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931910` — `ToPurchLine.VALIDATE("Currency Code",FromPurchHeader."Currency Code");`
- **record_validation** — IF (ToPurchLine.Type = ToPurchLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931914` — `ToPurchLine.VALIDATE(Quantity);`
- **record_validation** — IF (ToPurchLine.Type <> ToPurchLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931919` — `ToPurchLine.VALIDATE("Line Discount %");`
- **record_validation** — IF (ToPurchLine.Type <> ToPurchLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931920` — `ToPurchLine.VALIDATE("Inv. Discount Amount",InvDiscountAmount);`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931932` — `ToPurchLine.VALIDATE("Direct Unit Cost",FromPurchLine."Direct Unit Cost");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931933` — `ToPurchLine.VALIDATE("Line Discount %",FromPurchLine."Line Discount %");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931934-2931936` — `ToPurchLine.VALIDATE(
            "Line Discount Amount",
            ROUND(FromPurchLine."Line Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931937-2931939` — `ToPurchLine.VALIDATE(
            "Inv. Discount Amount",
            ROUND(FromPurchLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromPurchLine.Type = FromPurchLine.Type::Item) AND
         (FromPurchLine."Appl.-to Item Entry" <> 0) AND
         NOT MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931941` — `ToPurchLine.VALIDATE("Appl.-to Item Entry",FromPurchLine."Appl.-to Item Entry");`
- **record_validation** — IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931952` — `ToPurchLine.VALIDATE(Quantity,-FromPurchLine.Quantity);`
- **record_filter** — IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931959` — `ToPurchLine2.SETRANGE("Document Type",ToPurchLine."Document Type");`
- **record_filter** — IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931960` — `ToPurchLine2.SETRANGE("Document No.",ToPurchLine."Document No.");`
- **record_lookup** — IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931961` — `ToPurchLine2.FINDLAST;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931971` — `ToPurchLine.VALIDATE("Job No.",FromPurchLine."Job No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931972` — `ToPurchLine.VALIDATE("Job Task No.",FromPurchLine."Job Task No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931973` — `ToPurchLine.VALIDATE("Job Line Type",FromPurchLine."Job Line Type");`
- **record_write** — IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931982` — `ToPurchLine.INSERT`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931985` — `EXIT(TRUE);`

---

### Codeunit 6620.CopyPurchRcptExtTextToDoc

- Depth: 0
- Call path: Codeunit 6620.CopyPurchRcptExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933507` — `ToPurchLine2.SETRANGE("Document No.",ToPurchLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933508` — `ToPurchLine2.SETRANGE("Attached to Line No.",ToPurchLine."Line No.");`

---

### Codeunit 6620.CopyPurchRcptLinesToDoc

- Depth: 0
- Call path: Codeunit 6620.CopyPurchRcptLinesToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 120 | READ | 1 |
| Table 337 | READ | 3 |
| Table 39 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (FromPurchRcptHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933423` — `FromPurchRcptHeader.GET("Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933478` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933479` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933480` — `TempItemTrkgEntry.SETRANGE("Source ID",FromPurchLineBuf."Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933481` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.",FromPurchLineBuf."Line No.");`

---

### Codeunit 6620.CopyPurchReturnShptExtTxtToDoc

- Depth: 0
- Call path: Codeunit 6620.CopyPurchReturnShptExtTxtToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933991` — `ToPurchLine2.SETRANGE("Document No.",ToPurchLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933992` — `ToPurchLine2.SETRANGE("Attached to Line No.",ToPurchLine."Line No.");`

---

### Codeunit 6620.CopyPurchReturnShptLinesToDoc

- Depth: 0
- Call path: Codeunit 6620.CopyPurchReturnShptLinesToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |
| Table 39 | READ | 2 |
| Table 6650 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FromReturnShptHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933909` — `FromReturnShptHeader.GET("Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933962` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933963` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933964` — `TempItemTrkgEntry.SETRANGE("Source ID",FromPurchLineBuf."Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopyPurchLine(
                       ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933965` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.",FromPurchLineBuf."Line No.");`

---

### Codeunit 6620.CopyReturnRcptExtTextToDoc

- Depth: 0
- Call path: Codeunit 6620.CopyReturnRcptExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933186` — `ToSalesLine2.SETRANGE("Document No.",ToSalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933187` — `ToSalesLine2.SETRANGE("Attached to Line No.",ToSalesLine."Line No.");`

---

### Codeunit 6620.CopySalesCrMemoExtTextToDoc

- Depth: 0
- Call path: Codeunit 6620.CopySalesCrMemoExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933040` — `ToSalesLine2.SETRANGE("Document No.",ToSalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933041` — `ToSalesLine2.SETRANGE("Attached to Line No.",ToSalesLine."Line No.");`

---

### Codeunit 6620.CopySalesCrMemoLinesToDoc

- Depth: 0
- Call path: Codeunit 6620.CopySalesCrMemoLinesToDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 114 | READ | 1 |
| Table 115 | READ | 1 |
| Table 337 | READ | 3 |
| Table 337 | WRITE | 1 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932901` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932906` — `FromSalesLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932907` — `FromSalesLineBuf.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932908` — `TempItemTrkgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932909` — `TempItemTrkgEntry.DELETEALL;`
- **record_lookup** — IF (FromSalesCrMemoHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932920` — `FromSalesCrMemoHeader.GET("Document No.");`
- **record_write** — IF (NOT SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932961` — `FromSalesLineBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932968-2932970` — `WITH FromSalesLineBuf DO BEGIN
        // Sorting according to Sales Line Document No.,Line No.
        SETCURRENTKEY("Document Type","Document No.","Line No.");`
- **record_lookup** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932999` — `FromSalesCrMemoLine.GET("Shipment No.","Return Receipt Line No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933010` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933011` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933012` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933013` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.","Line No.");`

---

### Codeunit 6620.CopySalesDoc

- Depth: 0
- Call path: Codeunit 6620.CopySalesDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 48

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |
| Table 111 | READ | 2 |
| Table 112 | READ | 2 |
| Table 113 | READ | 2 |
| Table 114 | READ | 2 |
| Table 115 | READ | 2 |
| Table 18 | READ | 2 |
| Table 21 | READ | 8 |
| Table 3 | READ | 1 |
| Table 36 | READ | 2 |
| Table 37 | READ | 11 |
| Table 6660 | READ | 1 |
| Table 6661 | READ | 2 |
| Table 98 | READ | 1 |
| Table 13 | REF | 1 |
| Table 18 | REF | 1 |
| Table 5071 | REF | 1 |
| Table 5105 | REF | 1 |
| Table 5714 | REF | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (FromDocNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930837` — `ERROR(Text000);`
- **record_lookup** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930849` — `FromSalesHeader.GET(SalesHeaderDocType(FromDocType),FromDocNo);`
- **error** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" → IF ((FromSalesHeader."Document Type" = "Document Type") AND
                 (FromSalesHeader."No." = "No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930858` — `ERROR(Text001,"Document Type","No.");`
- **record_calculation** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" → IF ("Document Type" <= "Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930861` — `FromSalesHeader.CALCFIELDS("Amount Including VAT");`
- **record_lookup** — CASE (FromDocType) = SalesDocType::"Posted Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930872` — `FromSalesShptHeader.GET(FromDocNo);`
- **record_lookup** — CASE (FromDocType) = SalesDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930880` — `FromSalesInvHeader.GET(FromDocNo);`
- **record_validation** — CASE (FromDocType) = SalesDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930885` — `FromSalesInvHeader.TESTFIELD("Prepayment Invoice",FALSE);`
- **record_calculation** — CASE (FromDocType) = SalesDocType::"Posted Invoice" → IF ("Document Type" <= "Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930888` — `FromSalesInvHeader.CALCFIELDS("Amount Including VAT");`
- **record_lookup** — CASE (FromDocType) = SalesDocType::"Posted Return Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930901` — `FromReturnRcptHeader.GET(FromDocNo);`
- **record_lookup** — CASE (FromDocType) = SalesDocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930909` — `FromSalesCrMemoHeader.GET(FromDocNo);`
- **record_calculation** — CASE (FromDocType) = SalesDocType::"Posted Credit Memo" → IF ("Document Type" <= "Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930912` — `FromSalesCrMemoHeader.CALCFIELDS("Amount Including VAT");`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930928` — `ToSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930929` — `ToSalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930931` — `ToSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930932` — `ToSalesLine.SETRANGE("Document No.","No.");`
- **commit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToSalesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930935` — `COMMIT;`
- **exit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToSalesLine.ISEMPTY) THEN → IF (NOT
                 CONFIRM(
                   Text002 +
                   Text003,TRUE,
                   "Document Type","No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930942` — `EXIT;`
- **record_write** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToSalesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930943` — `ToSalesLine.DELETEALL(TRUE);`
- **message** — IF (IncludeHeader) THEN → CASE (FromDocType) = SalesDocType::"Posted Invoice" → IF ((UPPERCASE(USERID) = 'DATASCRIP\ARI_FERDIAN')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930989` — `MESSAGE(FromSalesHeader."User FRONT ID");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931033` — `CustLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (FromDocType = SalesDocType::"Posted Invoice") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931035` — `CustLedgEntry.SETRANGE("Document Type",CustLedgEntry."Document Type"::Invoice)`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (FromDocType = SalesDocType::"Posted Invoice") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931037` — `CustLedgEntry.SETRANGE("Document Type",CustLedgEntry."Document Type"::"Credit Memo");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931038` — `CustLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931039` — `CustLedgEntry.SETRANGE("Customer No.","Bill-to Customer No.");`
- **record_filter** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931040` — `CustLedgEntry.SETRANGE(Open,TRUE);`
- **record_calculation** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (CustLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931049` — `CustLedgEntry.CALCFIELDS("Remaining Amount");`
- **object_run** — IF (IncludeHeader) THEN → IF (((FromDocType = SalesDocType::"Posted Invoice") AND
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR
             ((FromDocType = SalesDocType::"Posted Credit Memo") AND
              NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]))) THEN → IF (CustLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931053` — `CODEUNIT.RUN(CODEUNIT::"Cust. Entry-Edit",CustLedgEntry);`
- **record_lookup** — IF (IncludeHeader) THEN → IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931063` — `GLSetUp.GET;`
- **record_lookup** — IF (IncludeHeader) THEN → IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) THEN → IF (("Payment Terms Code" <> '') AND ("Document Date" <> 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931066` — `PaymentTerms.GET("Payment Terms Code")`
- **record_filter** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931093` — `FromSalesLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931094` — `FromSalesLine.SETRANGE("Document Type",FromSalesHeader."Document Type");`
- **record_filter** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931095` — `FromSalesLine.SETRANGE("Document No.",FromSalesHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::Quote,
          SalesDocType::"Blanket Order",
          SalesDocType::Order,
          SalesDocType::Invoice,
          SalesDocType::"Return Order",
          SalesDocType::"Credit Memo" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931097` — `FromSalesLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931128` — `FromSalesShptLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931129` — `FromSalesShptLine.SETRANGE("Document No.",FromSalesShptHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Shipment" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931131` — `FromSalesShptLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931137` — `FromSalesInvLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Invoice" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931138` — `FromSalesInvLine.SETRANGE("Document No.",FromSalesInvHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Invoice" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931140` — `FromSalesInvLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Return Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931146` — `FromReturnRcptLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Return Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931147` — `FromReturnRcptLine.SETRANGE("Document No.",FromReturnRcptHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Return Receipt" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931149` — `FromReturnRcptLine.SETFILTER(Quantity,'<=0');`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931155` — `FromSalesCrMemoLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931156` — `FromSalesCrMemoLine.SETRANGE("Document No.",FromSalesCrMemoHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::"Posted Credit Memo" → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931158` — `FromSalesCrMemoLine.SETFILTER(Quantity,'<=0');`
- **message** — CASE (TRUE) = MissingExCostRevLink AND (LinesNotCopied <> 0) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931188` — `MESSAGE(Text019 + Text020 + Text004);`
- **message** — CASE (TRUE) = MissingExCostRevLink (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931190` — `MESSAGE(Text019);`
- **message** — CASE (TRUE) = LinesNotCopied <> 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931192` — `MESSAGE(Text004);`

---

### Codeunit 6620.CopySalesDocForInvoiceCancelling

- Depth: 0
- Call path: Codeunit 6620.CopySalesDocForInvoiceCancelling
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.CopySalesDocToProforma

- Depth: 0
- Call path: Codeunit 6620.CopySalesDocToProforma
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 2 |
| Table 36 | READ | 2 |
| Table 37 | READ | 5 |
| Table 50004 | READ | 6 |
| Table 50003 | WRITE | 2 |
| Table 50004 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (FromDocNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935969` — `ERROR(Text000);`
- **record_lookup** — CASE (FromDocType) = SalesDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935976` — `FromSalesHeader.GET(SalesHeaderDocType(FromDocType),FromDocNo);`
- **error** — CASE (FromDocType) = SalesDocType::Order → IF ((FromSalesHeader."Document Type" = "Document Type") AND
                 (FromSalesHeader."No." = "No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935985` — `ERROR(Text001,"Document Type","No.");`
- **record_calculation** — CASE (FromDocType) = SalesDocType::Order → IF ("Document Type" <= "Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935988` — `FromSalesHeader.CALCFIELDS("Amount Including VAT");`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936002` — `ToProformaInvLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936003` — `ToProformaInvLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936005` — `ToProformaInvLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936006` — `ToProformaInvLine.SETRANGE("Document No.","No.");`
- **commit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToProformaInvLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936009` — `COMMIT;`
- **exit** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToProformaInvLine.ISEMPTY) THEN → IF (NOT
                 CONFIRM(
                   Text002 +
                   Text003,TRUE,
                   "Document Type","No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936016` — `EXIT;`
- **record_write** — IF (CreateToHeader) ELSE → IF (IncludeHeader) THEN → IF (NOT ToProformaInvLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936017` — `ToProformaInvLine.DELETEALL(TRUE);`
- **record_filter** — CASE (FromDocType) = SalesDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936076` — `FromSalesLine.RESET;`
- **record_filter** — CASE (FromDocType) = SalesDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936077` — `FromSalesLine.SETRANGE("Document Type",FromSalesHeader."Document Type");`
- **record_filter** — CASE (FromDocType) = SalesDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936078` — `FromSalesLine.SETRANGE("Document No.",FromSalesHeader."No.");`
- **record_filter** — CASE (FromDocType) = SalesDocType::Order → IF (MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936080` — `FromSalesLine.SETFILTER(Quantity,'<=0');`
- **record_write** — IF (ReleaseDocument) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936113` — `ToProformaInvHeader.MODIFY;`
- **record_write** — IF (ReleaseDocument) ELSE → IF ((FromDocType = SalesDocType::Order) AND (NOT IncludeHeader) AND (NOT RecalculateLines)) THEN → IF (FromSalesHeader.Status = FromSalesHeader.Status::Released) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936119` — `ToProformaInvHeader.MODIFY;`
- **message** — CASE (TRUE) = MissingExCostRevLink AND (LinesNotCopied <> 0) (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936123` — `MESSAGE(Text019 + Text020 + Text004);`
- **message** — CASE (TRUE) = MissingExCostRevLink (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936125` — `MESSAGE(Text019);`
- **message** — CASE (TRUE) = LinesNotCopied <> 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936127` — `MESSAGE(Text004);`

---

### Codeunit 6620.CopySalesExtTextLines

- Depth: 0
- Call path: Codeunit 6620.CopySalesExtTextLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934375` — `ToSalesLine2.INSERT;`

---

### Codeunit 6620.CopySalesInvExtTextToDoc

- Depth: 0
- Call path: Codeunit 6620.CopySalesInvExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932851` — `ToSalesLine2.SETRANGE("Document No.",ToSalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932852` — `ToSalesLine2.SETRANGE("Attached to Line No.",ToSalesLine."Line No.");`

---

### Codeunit 6620.CopySalesInvLinesToDoc

- Depth: 0
- Call path: Codeunit 6620.CopySalesInvLinesToDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 1 |
| Table 113 | READ | 1 |
| Table 337 | READ | 3 |
| Table 337 | WRITE | 1 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932682` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932687` — `FromSalesLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932688` — `FromSalesLineBuf.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932689` — `TempItemTrkgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932690` — `TempItemTrkgEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932693` — `TempSalesInvLine.DELETEALL;`
- **record_write** — IF (Type = Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932706` — `TempSalesInvLine.INSERT;`
- **record_lookup** — IF (FromSalesInvHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932710` — `FromSalesInvHeader.GET("Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932713` — `FromSalesInvHeader.TESTFIELD("Prices Including VAT",ToSalesHeader."Prices Including VAT");`
- **record_write** — IF (NOT SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932752` — `FromSalesLineBuf.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932760-2932762` — `WITH FromSalesLineBuf DO BEGIN
        // Sorting according to Sales Line Document No.,Line No.
        SETCURRENTKEY("Document Type","Document No.","Line No.");`
- **record_lookup** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932809` — `FromSalesInvLine.GET("Shipment No.","Return Receipt Line No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932820` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932821` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932822` — `TempItemTrkgEntry.SETRANGE("Source ID","Document No.");`
- **record_filter** — IF (FINDSET) THEN → IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) THEN → IF (CopySalesLine(
                   ToSalesHeader,ToSalesLine,FromSalesHeader,
                   FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')) THEN → IF ((Type = Type::Item) AND (Quantity <> 0)) THEN → IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) THEN → IF (MoveNegLines OR NOT ExactCostRevMandatory) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932823` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.","Line No.");`

---

### Codeunit 6620.CopySalesLine

- Depth: 0
- Call path: Codeunit 6620.CopySalesLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 311 | READ | 1 |
| Table 37 | READ | 3 |
| Table 92 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931679` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931682` — `SalesSetup.GET;`
- **record_lookup** — IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931684` — `CustPostingGroup.GET(Cust."Customer Posting Group");`
- **record_validation** — IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931685` — `CustPostingGroup.TESTFIELD("Invoice Rounding Account");`
- **exit** — IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND
         (FromSalesLine."Attached to Line No." <> 0) OR
         FromSalesLine."Prepayment Line" OR RoundingLineInserted) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931692` — `EXIT(FALSE);`
- **record_validation** — IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND
         (ToSalesLine."Document Type" IN [ToSalesLine."Document Type"::"Return Order",ToSalesLine."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931707` — `ToSalesLine.VALIDATE("Line Discount %");`
- **record_validation** — IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND
         (ToSalesLine."Document Type" IN [ToSalesLine."Document Type"::"Return Order",ToSalesLine."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931708` — `ToSalesLine.VALIDATE("Inv. Discount Amount",InvDiscountAmount);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931710` — `ToSalesLine.VALIDATE("Currency Code",FromSalesHeader."Currency Code");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931721` — `ToSalesLine.VALIDATE("Unit Price",FromSalesLine."Unit Price");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931722` — `ToSalesLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931723-2931725` — `ToSalesLine.VALIDATE(
            "Line Discount Amount",
            ROUND(FromSalesLine."Line Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN → IF (RecalculateAmount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931726-2931728` — `ToSalesLine.VALIDATE(
            "Inv. Discount Amount",
            ROUND(FromSalesLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (ExactCostRevMandatory AND
         (FromSalesLine.Type = FromSalesLine.Type::Item) AND
         (FromSalesLine."Appl.-from Item Entry" <> 0) AND
         NOT MoveNegLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931730` — `ToSalesLine.VALIDATE("Appl.-from Item Entry",FromSalesLine."Appl.-from Item Entry");`
- **record_validation** — IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931741` — `ToSalesLine.VALIDATE(Quantity,-FromSalesLine.Quantity);`
- **record_filter** — IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931752` — `ToSalesLine2.SETRANGE("Document Type",ToSalesLine."Document Type");`
- **record_filter** — IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931753` — `ToSalesLine2.SETRANGE("Document No.",ToSalesLine."Document No.");`
- **record_lookup** — IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) THEN → IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931754` — `ToSalesLine2.FINDLAST;`
- **record_write** — IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931768` — `ToSalesLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931774` — `EXIT(TRUE);`

---

### Codeunit 6620.CopySalesReturnRcptLinesToDoc

- Depth: 0
- Call path: Codeunit 6620.CopySalesReturnRcptLinesToDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |
| Table 37 | READ | 2 |
| Table 6660 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933090` — `EXIT;`
- **record_lookup** — IF (FromReturnRcptHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933104` — `FromReturnRcptHeader.GET("Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933157` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933158` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933159` — `TempItemTrkgEntry.SETRANGE("Source ID",FromSalesLineBuf."Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933160` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.",FromSalesLineBuf."Line No.");`

---

### Codeunit 6620.CopySalesShptExtTextToDoc

- Depth: 0
- Call path: Codeunit 6620.CopySalesShptExtTextToDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932629` — `ToSalesLine2.SETRANGE("Document No.",ToSalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932630` — `ToSalesLine2.SETRANGE("Attached to Line No.",ToSalesLine."Line No.");`

---

### Codeunit 6620.CopySalesShptLinesToDoc

- Depth: 0
- Call path: Codeunit 6620.CopySalesShptLinesToDoc
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |
| Table 337 | READ | 3 |
| Table 37 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932526` — `EXIT;`
- **record_lookup** — IF (FromSalesShptHeader."No." <> "Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932540` — `FromSalesShptHeader.GET("Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932600` — `TempItemTrkgEntry.RESET;`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932601` — `TempItemTrkgEntry.SETCURRENTKEY("Source ID","Source Ref. No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932602` — `TempItemTrkgEntry.SETRANGE("Source ID",FromSalesLineBuf."Document No.");`
- **record_filter** — IF (CopyLine) THEN → IF (CopySalesLine(
                       ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)) THEN → IF (CopyItemTrkg) THEN → IF (SplitLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932603` — `TempItemTrkgEntry.SETRANGE("Source Ref. No.",FromSalesLineBuf."Line No.");`

---

### Codeunit 6620.CopyServContractLines

- Depth: 0
- Call path: Codeunit 6620.CopyServContractLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5964 | READ | 7 |

**Source-level effects by branch**

- **error** — IF (FromDocNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932426` — `ERROR(Text000);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932429` — `ExistingServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932430` — `ExistingServContractLine.SETRANGE("Contract Type",ToServContractHeader."Contract Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932431` — `ExistingServContractLine.SETRANGE("Contract No.",ToServContractHeader."Contract No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932438` — `FromServContractLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932439` — `FromServContractLine.SETRANGE("Contract Type",FromDocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932440` — `FromServContractLine.SETRANGE("Contract No.",FromDocNo);`

---

### Codeunit 6620.CopyTransDoc

- Depth: 0
- Call path: Codeunit 6620.CopyTransDoc
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 56

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 32 | READ | 15 |
| Table 5741 | READ | 4 |
| Table 5746 | READ | 1 |
| Table 5747 | READ | 7 |
| Table 5740 | WRITE | 1 |
| Table 5741 | WRITE | 2 |

**Source-level effects by branch**

- **error** — IF (FromDocNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935664` — `ERROR(Text000);`
- **record_lookup** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935671` — `FromTrnfRcptHeader.GET(FromDocNo);`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935674` — `FromTrnfRcptLine.SETRANGE("Document No.", FromTrnfRcptHeader."No.");`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935675` — `FromTrnfRcptLine.SETFILTER("Item No.",'<>%1','');`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935697` — `ItemLedgEntry.RESET;`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935698` — `ItemLedgEntry.SETRANGE("Item No.", FromTrnfRcptLine."Item No.");`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935699` — `ItemLedgEntry.SETRANGE(Open, TRUE);`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935700` — `ItemLedgEntry.SETRANGE("Location Code", FromTrnfRcptLine."Transfer-to Code");`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935701` — `ItemLedgEntry.SETRANGE("Document No.", FromTrnfRcptLine."Document No.");`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935702` — `ItemLedgEntry.SETRANGE(Positive, TRUE);`
- **record_filter** — IF (FromDocType = TransferDocType::"Posted Transfer Receipts") THEN → IF ("Transfer Type" = "Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935703` — `ItemLedgEntry.SETRANGE("Entry Type", ItemLedgEntry."Entry Type"::Transfer);`
- **record_filter** — IF (CreateToHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935719` — `ToTrnfLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (CreateToHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935723` — `ToTrnfLine.SETRANGE("Document No.","No.");`
- **commit** — IF (CreateToHeader) ELSE → IF (ToTrnfLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935726` — `COMMIT;`
- **exit** — IF (CreateToHeader) ELSE → IF (ToTrnfLine.FIND('-')) THEN → IF (NOT CONFIRM(Text002 + Text003, TRUE, "No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935728` — `EXIT;`
- **record_write** — IF (CreateToHeader) ELSE → IF (ToTrnfLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935729` — `ToTrnfLine.DELETEALL(TRUE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935738` — `ToTrnfHeader.VALIDATE("Applies-to Doc. No.",FromTrnfRcptHeader."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935742` — `ToTrnfHeader.VALIDATE("Transfer-from Code", FromTrnfRcptHeader."Transfer-to Code");`
- **record_validation** — IF (ToTrnfHeader."Transfer-to Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935745` — `ToTrnfHeader.VALIDATE("Transfer-to Code", FromTrnfRcptHeader."Transfer-from Code");`
- **record_validation** — IF (ToTrnfHeader."Transfer-to Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935746` — `ToTrnfHeader.VALIDATE("To Location Ownership", FromTrnfRcptHeader."From Location Ownership");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935748` — `ToTrnfHeader.VALIDATE("In-Transit Code", FromTrnfRcptHeader."In-Transit Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935749` — `ToTrnfHeader.VALIDATE("Loan Type", FromTrnfRcptHeader."Loan Type");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935752` — `ToTrnfHeader.VALIDATE("Shortcut Dimension 1 Code", FromTrnfRcptHeader."Shortcut Dimension 1 Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935753` — `ToTrnfHeader.VALIDATE("Shortcut Dimension 2 Code", FromTrnfRcptHeader."Shortcut Dimension 2 Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935754` — `ToTrnfHeader.VALIDATE("Shipment Method Code", FromTrnfRcptHeader."Shipment Method Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935755` — `ToTrnfHeader.VALIDATE("External Document No.", FromTrnfRcptHeader."External Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935756` — `ToTrnfHeader.VALIDATE("Shipping Agent Code", FromTrnfRcptHeader."Shipping Agent Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935757` — `ToTrnfHeader.VALIDATE("Shipping Agent Service Code", FromTrnfRcptHeader."Shipping Agent Service Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935758` — `ToTrnfHeader.VALIDATE("Transfer-from Name",FromTrnfRcptHeader."Transfer-to Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935759` — `ToTrnfHeader.VALIDATE("Transfer-from Name 2",FromTrnfRcptHeader."Transfer-to Name 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935760` — `ToTrnfHeader.VALIDATE("Transfer-from Address",FromTrnfRcptHeader."Transfer-to Address");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935761` — `ToTrnfHeader.VALIDATE("Transfer-from Address 2",FromTrnfRcptHeader."Transfer-to Address 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935763` — `ToTrnfHeader.VALIDATE("Transfer-from City", FromTrnfRcptHeader."Transfer-to City");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935764` — `ToTrnfHeader.VALIDATE("Transfer-from County", FromTrnfRcptHeader."Transfer-to County");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935765` — `ToTrnfHeader.VALIDATE("Trsf.-from Country/Region Code", FromTrnfRcptHeader."Trsf.-from Country/Region Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935766` — `ToTrnfHeader.VALIDATE("Transfer-from Contact", FromTrnfRcptHeader."Transfer-to Contact");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935767` — `ToTrnfHeader.VALIDATE("Transfer-to Name",FromTrnfRcptHeader."Transfer-from Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935768` — `ToTrnfHeader.VALIDATE("Transfer-to Name 2", FromTrnfRcptHeader."Transfer-from Name 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935769` — `ToTrnfHeader.VALIDATE("Transfer-to Address", FromTrnfRcptHeader."Transfer-from Address");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935770` — `ToTrnfHeader.VALIDATE("Transfer-to Address 2", FromTrnfRcptHeader."Transfer-from Address 2");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935772` — `ToTrnfHeader.VALIDATE("Transfer-to City", FromTrnfRcptHeader."Transfer-from City");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935773` — `ToTrnfHeader.VALIDATE("Transfer-to County", FromTrnfRcptHeader."Transfer-from County");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935774` — `ToTrnfHeader.VALIDATE("Trsf.-to Country/Region Code", FromTrnfRcptHeader."Trsf.-to Country/Region Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935775` — `ToTrnfHeader.VALIDATE("Transfer-to Contact", FromTrnfRcptHeader."Transfer-from Contact");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935781` — `ToTrnfHeader.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935783` — `FromTrnfRcptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935784` — `FromTrnfRcptLine.SETRANGE("Document No.",FromTrnfRcptHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935792` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935793` — `ItemLedgEntry.SETRANGE("Item No.",FromTrnfRcptLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935794` — `ItemLedgEntry.SETRANGE("Location Code",FromTrnfRcptLine."Transfer-to Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935795` — `ItemLedgEntry.SETRANGE("Document No.",FromTrnfRcptLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935796` — `ItemLedgEntry.SETRANGE(Positive,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935797` — `ItemLedgEntry.SETRANGE("Entry Type",ItemLedgEntry."Entry Type"::Transfer);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935798` — `ItemLedgEntry.SETRANGE("Document Line No.",FromTrnfRcptLine."Line No.");`
- **record_lookup** — IF (ItemLedgEntry.FIND('-')) THEN → IF ((ToTrnfLine."Item No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935803` — `ItemRec.GET(ToTrnfLine."Item No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935865` — `ToTrnfLine.INSERT;`

---

### Codeunit 6620.CreateToAsmLines

- Depth: 0
- Call path: Codeunit 6620.CreateToAsmLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 2 |
| Table 901 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (AvailabilityCheck) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935160` — `TempToAsmHeader.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935168` — `ToAssemblyLine.INSERT(NOT AvailabilityCheck);`
- **record_validation** — IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935177` — `ToAssemblyLine.VALIDATE(Type,FromAsmLine.Type);`
- **record_validation** — IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935178` — `ToAssemblyLine.VALIDATE("No.",FromAsmLine."No.");`
- **record_validation** — IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935179` — `ToAssemblyLine.VALIDATE("Resource Usage Type",FromAsmLine."Resource Usage Type");`
- **record_validation** — IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935180` — `ToAssemblyLine.VALIDATE("Unit of Measure Code",FromAsmLine."Unit of Measure Code");`
- **record_validation** — IF (AvailabilityCheck) ELSE → IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935182` — `ToAssemblyLine.VALIDATE("Quantity per",FromAsmLine."Quantity per");`
- **record_validation** — IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935183` — `ToAssemblyLine.VALIDATE(Quantity,GetAppliedQuantityForAsmLine(BasicAsmOrderCopy,ToAsmHeader,FromAsmLine,ToSalesLine));`
- **record_validation** — IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935193` — `ToAssemblyLine.VALIDATE("Unit Cost",FromAsmLine."Unit Cost");`
- **record_validation** — IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935202` — `ToAssemblyLine.VALIDATE("Quantity to Consume",ToAsmHeader."Quantity to Assemble" * FromAsmLine."Quantity per");`
- **record_validation** — IF (ToAssemblyLine.Type = ToAssemblyLine.Type::Item) THEN → IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935209` — `ToAssemblyLine.VALIDATE("Location Code",FromAsmLine."Location Code");`
- **record_validation** — IF (ToAssemblyLine.Type = ToAssemblyLine.Type::Item) THEN → IF (AvailabilityCheck) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935210` — `ToAssemblyLine.VALIDATE("Variant Code",FromAsmLine."Variant Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935213` — `ToAssemblyLine.MODIFY(NOT AvailabilityCheck);`

---

### Codeunit 6620.DeletePurchLinesWithNegQty

- Depth: 0
- Call path: Codeunit 6620.DeletePurchLinesWithNegQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (OnlyTest) THEN → IF (NOT FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931655` — `ERROR(Text010);`

---

### Codeunit 6620.DeleteSalesLinesWithNegQty

- Depth: 0
- Call path: Codeunit 6620.DeleteSalesLinesWithNegQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (OnlyTest) THEN → IF (NOT FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931633` — `ERROR(Text008);`

---

### Codeunit 6620.FindTrackingEntries

- Depth: 0
- Call path: Codeunit 6620.FindTrackingEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.GenerateAsmDataFromNonPosted

- Depth: 0
- Call path: Codeunit 6620.GenerateAsmDataFromNonPosted
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 4 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935005` — `TempAsmHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935006` — `AsmLine.SETRANGE("Document Type",AsmHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935007` — `AsmLine.SETRANGE("Document No.",AsmHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935011` — `TempAsmLine.INSERT;`

---

### Codeunit 6620.GenerateAsmDataFromPosted

- Depth: 0
- Call path: Codeunit 6620.GenerateAsmDataFromPosted
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 911 | READ | 3 |

**Source-level effects by branch**

- **exit** — CASE (DocType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935029` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935031` — `TempAsmHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935032` — `PostedAsmLine.SETRANGE("Document No.",PostedAsmHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935038` — `TempAsmLine.INSERT;`

---

### Codeunit 6620.GetAppliedQuantityForAsmLine

- Depth: 0
- Call path: Codeunit 6620.GetAppliedQuantityForAsmLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (BasicAsmOrderCopy) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935252` — `EXIT(ToAsmHeader.Quantity * TempFromAsmLine."Quantity per");`
- **exit** — CASE (ToSalesLine."Document Type") = ToSalesLine."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935255` — `EXIT(ToSalesLine."Qty. to Assemble to Order" * TempFromAsmLine."Quantity per");`
- **exit** — CASE (ToSalesLine."Document Type") = ToSalesLine."Document Type"::Quote,
        ToSalesLine."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935258` — `EXIT(ToSalesLine.Quantity * TempFromAsmLine."Quantity per");`

---

### Codeunit 6620.GetAsmDataFromSalesInvLine

- Depth: 0
- Call path: Codeunit 6620.GetAsmDataFromSalesInvLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 32 | READ | 1 |
| Table 5802 | READ | 8 |

**Source-level effects by branch**

- **exit** — IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935051` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935052` — `ValueEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935053` — `ValueEntry.SETRANGE("Document No.",TempSalesInvLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935054` — `ValueEntry.SETRANGE("Document Type",ValueEntry."Document Type"::"Sales Invoice");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935055` — `ValueEntry.SETRANGE("Document Line No.",TempSalesInvLine."Line No.");`
- **exit** — IF (NOT ValueEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935057` — `EXIT(FALSE);`
- **exit** — IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935059` — `EXIT(FALSE);`
- **exit** — IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935061` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935062` — `SalesShipmentLine.GET(ItemLedgerEntry."Document No.",ItemLedgerEntry."Document Line No.");`
- **exit** — IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935064` — `EXIT(FALSE);`
- **record_filter** — IF (ValueEntry.COUNT > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935067` — `ValueEntry2.SETFILTER("Item Ledger Entry No.",'<>%1',ValueEntry."Item Ledger Entry No.");`
- **error** — IF (ValueEntry.COUNT > 1) THEN → IF (NOT ValueEntry2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935069` — `ERROR(Text032,TempSalesInvLine."Document No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935072` — `EXIT(TRUE);`

---

### Codeunit 6620.GetAsmOrderType

- Depth: 0
- Call path: Codeunit 6620.GetAsmOrderType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (SalesLineDocType IN [SalesLineDocType::Quote,SalesLineDocType::Order,SalesLineDocType::"Blanket Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935110` — `EXIT(SalesLineDocType);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935111` — `EXIT(-1);`

---

### Codeunit 6620.GetItem

- Depth: 0
- Call path: Codeunit 6620.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

---

### Codeunit 6620.GetLastToPurchLineNo

- Depth: 0
- Call path: Codeunit 6620.GetLastToPurchLineNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934358` — `ToPurchLine.SETRANGE("Document Type",ToPurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934359` — `ToPurchLine.SETRANGE("Document No.",ToPurchHeader."No.");`
- **exit** — IF (ToPurchLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934361` — `EXIT(ToPurchLine."Line No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934362` — `EXIT(0);`

---

### Codeunit 6620.GetLastToSalesLineNo

- Depth: 0
- Call path: Codeunit 6620.GetLastToSalesLineNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934346` — `ToSalesLine.SETRANGE("Document Type",ToSalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934347` — `ToSalesLine.SETRANGE("Document No.",ToSalesHeader."No.");`
- **exit** — IF (ToSalesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934349` — `EXIT(ToSalesLine."Line No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934350` — `EXIT(0);`

---

### Codeunit 6620.GetPurchDocType

- Depth: 0
- Call path: Codeunit 6620.GetPurchDocType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934532-2934535` — `WITH ItemLedgEntry DO
        CASE "Document Type" OF
          "Document Type"::"Purchase Receipt":
            EXIT(PurchLine."Document Type"::Order);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934536-2934537` — `"Document Type"::"Purchase Invoice":
            EXIT(PurchLine."Document Type"::Invoice);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934538-2934539` — `"Document Type"::"Purchase Credit Memo":
            EXIT(PurchLine."Document Type"::"Credit Memo");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934540-2934541` — `"Document Type"::"Purchase Return Shipment":
            EXIT(PurchLine."Document Type"::"Return Order");`

---

### Codeunit 6620.GetQtyOfPurchILENotShipped

- Depth: 0
- Call path: Codeunit 6620.GetQtyOfPurchILENotShipped
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934902` — `EXIT(QtyNotShipped);`
- **exit** — IF (NOT FINDSET(FALSE,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934906` — `EXIT(QtyNotShipped);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934907-2934908` — `REPEAT
          ItemLedgerEntryLocal.GET("Outbound Item Entry No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934919` — `EXIT(QtyNotShipped);`

---

### Codeunit 6620.GetSalesDocType

- Depth: 0
- Call path: Codeunit 6620.GetSalesDocType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934515-2934518` — `WITH ItemLedgEntry DO
        CASE "Document Type" OF
          "Document Type"::"Sales Shipment":
            EXIT(SalesLine."Document Type"::Order);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934519-2934520` — `"Document Type"::"Sales Invoice":
            EXIT(SalesLine."Document Type"::Invoice);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934521-2934522` — `"Document Type"::"Sales Credit Memo":
            EXIT(SalesLine."Document Type"::"Credit Memo");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934523-2934524` — `"Document Type"::"Sales Return Receipt":
            EXIT(SalesLine."Document Type"::"Return Order");`

---

### Codeunit 6620.HandleAsmAttachedToSalesLine

- Depth: 0
- Call path: Codeunit 6620.HandleAsmAttachedToSalesLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931863-2931865` — `WITH ToSalesLine DO BEGIN
        IF Type <> Type::Item THEN
          EXIT;`
- **exit** — IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Order"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931867` — `EXIT;`
- **record_write** — IF (AsmHdrExistsForFromDocLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931872` — `ToSalesLine.MODIFY;`
- **record_lookup** — IF (AsmHdrExistsForFromDocLine) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931875` — `Item.GET(ToSalesLine."No.");`
- **record_validation** — IF (AsmHdrExistsForFromDocLine) ELSE → IF ((Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND
           (Item."Replenishment System" = Item."Replenishment System"::Assembly)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931879` — `ToSalesLine.VALIDATE("Qty. to Assemble to Order",ToSalesLine.Quantity);`
- **record_write** — IF (AsmHdrExistsForFromDocLine) ELSE → IF ((Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND
           (Item."Replenishment System" = Item."Replenishment System"::Assembly)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931880` — `ToSalesLine.MODIFY;`

---

### Codeunit 6620.InitAsmCopyHandling

- Depth: 0
- Call path: Codeunit 6620.InitAsmCopyHandling
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935081` — `TempAsmHeader.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935082` — `TempAsmLine.DELETEALL;`

---

### Codeunit 6620.InitCurrency

- Depth: 0
- Call path: Codeunit 6620.InitCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CurrencyCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934785` — `Currency.GET(CurrencyCode)`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934789` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934790` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Codeunit 6620.InitialToAsmHeaderCheck

- Depth: 0
- Call path: Codeunit 6620.InitialToAsmHeaderCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935097` — `ToAsmHeader.TESTFIELD("No.");`
- **record_validation** — IF (IncludeHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935099` — `ToAsmHeader.TESTFIELD("Item No.",'');`
- **record_validation** — IF (IncludeHeader) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935100` — `ToAsmHeader.TESTFIELD(Quantity,0);`
- **record_validation** — IF (IncludeHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935102` — `ToAsmHeader.TESTFIELD("Item No.");`
- **record_validation** — IF (IncludeHeader) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935103` — `ToAsmHeader.TESTFIELD(Quantity);`

---

### Codeunit 6620.InsertOldPurchCombDocNoLine

- Depth: 0
- Call path: Codeunit 6620.InsertOldPurchCombDocNoLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934468` — `ToPurchLine2.INSERT;`

---

### Codeunit 6620.InsertOldPurchDocNoLine

- Depth: 0
- Call path: Codeunit 6620.InsertOldPurchDocNoLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (SkipCopyFromDescription) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934436` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934444` — `ToPurchLine2.INSERT;`

---

### Codeunit 6620.InsertOldSalesCombDocNoLine

- Depth: 0
- Call path: Codeunit 6620.InsertOldSalesCombDocNoLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934428` — `ToSalesLine2.INSERT;`

---

### Codeunit 6620.InsertOldSalesDocNoLine

- Depth: 0
- Call path: Codeunit 6620.InsertOldSalesDocNoLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (SkipCopyFromDescription) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934396` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934404` — `ToSalesLine2.INSERT;`

---

### Codeunit 6620.InsertTempItemTrkgEntry

- Depth: 0
- Call path: Codeunit 6620.InsertTempItemTrkgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (QtyBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934301` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934313` — `TempItemTrkgEntry.INSERT;`

---

### Codeunit 6620.IsCopyItemTrkg

- Depth: 0
- Call path: Codeunit 6620.IsCopyItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934277-2934279` — `WITH ItemLedgEntry DO BEGIN
        IF ISEMPTY THEN
          EXIT(TRUE);`
- **exit** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934284` — `EXIT(TRUE);`
- **exit** — IF (NOT ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934291` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934295` — `EXIT(FALSE);`

---

### Codeunit 6620.IsPurchFillExactCostRevLink

- Depth: 0
- Call path: Codeunit 6620.IsPurchFillExactCostRevLink
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934493-2934496` — `WITH ToPurchHeader DO
        CASE FromDocType OF
          FromDocType::"Purchase Receipt":
            EXIT("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934497-2934500` — `FromDocType::"Purchase Invoice":
            EXIT(
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND
              ("Currency Code" = CurrencyCode));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934501-2934502` — `FromDocType::"Purchase Return Shipment":
            EXIT("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934503-2934506` — `FromDocType::"Purchase Credit Memo":
            EXIT(
              ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND
              ("Currency Code" = CurrencyCode));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934508` — `EXIT(FALSE);`

---

### Codeunit 6620.IsRecalculateAmount

- Depth: 0
- Call path: Codeunit 6620.IsRecalculateAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934697-2934699` — `EXIT(
        (FromCurrencyCode <> ToCurrencyCode) OR
        (FromPricesInclVAT <> ToPricesInclVAT));`

---

### Codeunit 6620.IsSalesFillExactCostRevLink

- Depth: 0
- Call path: Codeunit 6620.IsSalesFillExactCostRevLink
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934473-2934476` — `WITH ToSalesHeader DO
        CASE FromDocType OF
          FromDocType::"Sales Shipment":
            EXIT("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934477-2934480` — `FromDocType::"Sales Invoice":
            EXIT(
              ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND
              ("Currency Code" = CurrencyCode));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934481-2934482` — `FromDocType::"Sales Return Receipt":
            EXIT("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934483-2934486` — `FromDocType::"Sales Credit Memo":
            EXIT(
              ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND
              ("Currency Code" = CurrencyCode));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934488` — `EXIT(FALSE);`

---

### Codeunit 6620.IsSplitItemLedgEntry

- Depth: 0
- Call path: Codeunit 6620.IsSplitItemLedgEntry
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
  - Evidence: `AllObjects.txt:2934263-2934264` — `WITH OrgItemLedgEntry DO BEGIN
        ItemLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934265` — `ItemLedgEntry.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934266` — `ItemLedgEntry.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934267` — `ItemLedgEntry.SETRANGE("Document Line No.","Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934268` — `ItemLedgEntry.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934269` — `ItemLedgEntry.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934270` — `ItemLedgEntry.SETFILTER("Entry No.",'<%1',"Entry No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934271` — `EXIT(NOT ItemLedgEntry.ISEMPTY);`

---

### Codeunit 6620.IsTimeForUpdate

- Depth: 0
- Call path: Codeunit 6620.IsTimeForUpdate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CURRENTDATETIME - WindowUpdateDateTime >= 1000) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934806` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934808` — `EXIT(FALSE);`

---

### Codeunit 6620.LinkJobPlanningLine

- Depth: 0
- Call path: Codeunit 6620.LinkJobPlanningLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | READ | 3 |
| Table 37 | READ | 3 |
| Table 1003 | WRITE | 1 |
| Table 1022 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934855` — `JobPlanningLine.SETCURRENTKEY("Job Contract Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934856` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934857` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934858-2934859` — `REPEAT
        JobPlanningLine.SETRANGE("Job Contract Entry No.",SalesLine."Job Contract Entry No.");`
- **exit** — IF (JobPlanningLine.FINDFIRST) THEN → CASE (SalesHeader."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934876` — `EXIT;`
- **record_write** — IF (JobPlanningLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934881` — `JobPlanningLineInvoice.INSERT;`
- **record_write** — IF (JobPlanningLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934884` — `JobPlanningLine.MODIFY;`

---

### Codeunit 6620.OpenWindow

- Depth: 0
- Call path: Codeunit 6620.OpenWindow
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.ProcessServContractLine

- Depth: 0
- Call path: Codeunit 6620.ProcessServContractLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5940 | READ | 1 |
| Table 5964 | READ | 5 |
| Table 5964 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FromServContractLine."Service Item No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932474` — `ServItem.GET(FromServContractLine."Service Item No.");`
- **exit** — IF (FromServContractLine."Service Item No." <> '') THEN → IF (ServItem."Customer No." <> ToServContractHeader."Customer No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932476` — `EXIT(FALSE);`
- **record_filter** — IF (FromServContractLine."Service Item No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932478` — `ExistingServContractLine.RESET;`
- **record_filter** — IF (FromServContractLine."Service Item No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932479` — `ExistingServContractLine.SETCURRENTKEY("Service Item No.","Contract Status");`
- **record_filter** — IF (FromServContractLine."Service Item No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932480` — `ExistingServContractLine.SETRANGE("Service Item No.",FromServContractLine."Service Item No.");`
- **record_filter** — IF (FromServContractLine."Service Item No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932481` — `ExistingServContractLine.SETRANGE("Contract Type",ToServContractHeader."Contract Type");`
- **record_filter** — IF (FromServContractLine."Service Item No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932482` — `ExistingServContractLine.SETRANGE("Contract No.",ToServContractHeader."Contract No.");`
- **exit** — IF (FromServContractLine."Service Item No." <> '') THEN → IF (ExistingServContractLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932484` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932498` — `ToServContractLine.INSERT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932499` — `EXIT(TRUE);`

---

### Codeunit 6620.ProcessToAsmHeader

- Depth: 0
- Call path: Codeunit 6620.ProcessToAsmHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.PurchHeaderDocType

- Depth: 0
- Call path: Codeunit 6620.PurchHeaderDocType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — CASE (DocType) = PurchDocType::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930789` — `EXIT(FromPurchHeader."Document Type"::Quote);`
- **exit** — CASE (DocType) = PurchDocType::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930791` — `EXIT(FromPurchHeader."Document Type"::"Blanket Order");`
- **exit** — CASE (DocType) = PurchDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930793` — `EXIT(FromPurchHeader."Document Type"::Order);`
- **exit** — CASE (DocType) = PurchDocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930795` — `EXIT(FromPurchHeader."Document Type"::Invoice);`
- **exit** — CASE (DocType) = PurchDocType::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930797` — `EXIT(FromPurchHeader."Document Type"::"Return Order");`
- **exit** — CASE (DocType) = PurchDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930799` — `EXIT(FromPurchHeader."Document Type"::"Credit Memo");`

---

### Codeunit 6620.ReCalcPurchLine

- Depth: 0
- Call path: Codeunit 6620.ReCalcPurchLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934634-2934639` — `WITH ToPurchHeader DO BEGIN
        IF NOT IsRecalculateAmount(
             FromPurchHeader."Currency Code","Currency Code",
             FromPurchHeader."Prices Including VAT","Prices Including VAT")
        THEN
          EXIT;`

---

### Codeunit 6620.ReCalcSalesLine

- Depth: 0
- Call path: Codeunit 6620.ReCalcSalesLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934568-2934573` — `WITH ToSalesHeader DO BEGIN
        IF NOT IsRecalculateAmount(
             FromSalesHeader."Currency Code","Currency Code",
             FromSalesHeader."Prices Including VAT","Prices Including VAT")
        THEN
          EXIT;`

---

### Codeunit 6620.RetrieveSalesInvLine

- Depth: 0
- Call path: Codeunit 6620.RetrieveSalesInvLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT LineCountsEqual) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935088` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935089` — `TempSalesInvLine.FINDSET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935092` — `EXIT((SalesLine.Type = TempSalesInvLine.Type) AND (SalesLine."No." = TempSalesInvLine."No."));`

---

### Codeunit 6620.SalesHeaderDocType

- Depth: 0
- Call path: Codeunit 6620.SalesHeaderDocType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — CASE (DocType) = SalesDocType::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930769` — `EXIT(SalesHeader."Document Type"::Quote);`
- **exit** — CASE (DocType) = SalesDocType::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930771` — `EXIT(SalesHeader."Document Type"::"Blanket Order");`
- **exit** — CASE (DocType) = SalesDocType::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930773` — `EXIT(SalesHeader."Document Type"::Order);`
- **exit** — CASE (DocType) = SalesDocType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930775` — `EXIT(SalesHeader."Document Type"::Invoice);`
- **exit** — CASE (DocType) = SalesDocType::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930777` — `EXIT(SalesHeader."Document Type"::"Return Order");`
- **exit** — CASE (DocType) = SalesDocType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2930779` — `EXIT(SalesHeader."Document Type"::"Credit Memo");`

---

### Codeunit 6620.ServContractHeaderDocType

- Depth: 0
- Call path: Codeunit 6620.ServContractHeaderDocType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — CASE (DocType) = ServDocType::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932461` — `EXIT(ServContractHeader."Contract Type"::Quote);`
- **exit** — CASE (DocType) = ServDocType::Contract (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932463` — `EXIT(ServContractHeader."Contract Type"::Contract);`

---

### Codeunit 6620.SetDefaultValuesToProformaInvLine

- Depth: 0
- Call path: Codeunit 6620.SetDefaultValuesToProformaInvLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.SetDefaultValuesToPurchLine

- Depth: 0
- Call path: Codeunit 6620.SetDefaultValuesToPurchLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.SetDefaultValuesToSalesLine

- Depth: 0
- Call path: Codeunit 6620.SetDefaultValuesToSalesLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.SetProperties

- Depth: 0
- Call path: Codeunit 6620.SetProperties
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.SetPropertiesForCreditMemoCorrection

- Depth: 0
- Call path: Codeunit 6620.SetPropertiesForCreditMemoCorrection
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.SetPropertiesForInvoiceCorrection

- Depth: 0
- Call path: Codeunit 6620.SetPropertiesForInvoiceCorrection
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.ShowMessageReapply

- Depth: 0
- Call path: Codeunit 6620.ShowMessageReapply
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **message** — IF (SomeAreFixed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934844` — `MESSAGE(Text031);`
- **message** — IF (Text <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934846` — `MESSAGE(Text);`

---

### Codeunit 6620.ShowPurchDoc

- Depth: 0
- Call path: Codeunit 6620.ShowPurchDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931546-2931549` — `WITH ToPurchHeader DO
        CASE "Document Type" OF
          "Document Type"::Order:
            PAGE.RUN(PAGE::"Purchase Order",ToPurchHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931550-2931551` — `"Document Type"::Invoice:
            PAGE.RUN(PAGE::"Purchase Invoice",ToPurchHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931552-2931553` — `"Document Type"::"Return Order":
            PAGE.RUN(PAGE::"Purchase Return Order",ToPurchHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931554-2931555` — `"Document Type"::"Credit Memo":
            PAGE.RUN(PAGE::"Purchase Credit Memo",ToPurchHeader);`

---

### Codeunit 6620.ShowSalesDoc

- Depth: 0
- Call path: Codeunit 6620.ShowSalesDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931531-2931534` — `WITH ToSalesHeader DO
        CASE "Document Type" OF
          "Document Type"::Order:
            PAGE.RUN(PAGE::"Sales Order",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931535-2931536` — `"Document Type"::Invoice:
            PAGE.RUN(PAGE::"Sales Invoice",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931537-2931538` — `"Document Type"::"Return Order":
            PAGE.RUN(PAGE::"Sales Return Order",ToSalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931539-2931540` — `"Document Type"::"Credit Memo":
            PAGE.RUN(PAGE::"Sales Credit Memo",ToSalesHeader);`

---

### Codeunit 6620.Sign

- Depth: 0
- Call path: Codeunit 6620.Sign
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934829` — `EXIT(-1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934830` — `EXIT(1);`

---

### Codeunit 6620.SkipCopyLine

- Depth: 0
- Call path: Codeunit 6620.SkipCopyLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.SplitPstdPurchLinesPerILE

- Depth: 0
- Call path: Codeunit 6620.SplitPstdPurchLinesPerILE
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 339 | READ | 4 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934024` — `FromPurchLineBuf.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934025` — `FromPurchLineBuf.DELETEALL;`
- **exit** — IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine."Prod. Order No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934033` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934035` — `Item.GET(FromPurchLine."No.");`
- **exit** — IF (Item.Type = Item.Type::Service) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934037` — `EXIT(FALSE);`
- **exit** — IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR
         NOT FillExactCostRevLink OR MoveNegLines OR
         NOT ExactCostRevMandatory) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934043` — `EXIT(FALSE);`
- **exit** — IF (FromPurchLine."Job No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934046` — `EXIT(FALSE);`
- **exit** — IF (Quantity <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934056` — `EXIT(FALSE);`
- **record_lookup** — IF (ApplyRec.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934063` — `SkippedLine := SkippedLine OR ApplyRec.FIND('-');`
- **record_write** — IF (("Remaining Quantity" > 0) OR ApplyFully) THEN → IF (FromPurchLineBuf.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934116` — `FromPurchLineBuf.INSERT`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934130` — `EXIT(TRUE);`

---

### Codeunit 6620.SplitPstdSalesLinesPerILE

- Depth: 0
- Call path: Codeunit 6620.SplitPstdSalesLinesPerILE
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933217` — `FromSalesLineBuf.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933218` — `FromSalesLineBuf.DELETEALL;`
- **exit** — IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933225` — `EXIT(FALSE);`
- **exit** — IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR
         NOT FillExactCostRevLink OR MoveNegLines OR
         NOT ExactCostRevMandatory) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933230` — `EXIT(FALSE);`
- **exit** — IF (Quantity >= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933240` — `EXIT(FALSE);`
- **record_write** — IF ("Shipped Qty. Not Returned" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933277` — `FromSalesLineBuf.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933285` — `EXIT(TRUE);`

---

### Codeunit 6620.SplitPurchDocLinesPerItemTrkg

- Depth: 0
- Call path: Codeunit 6620.SplitPurchDocLinesPerItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 337 | WRITE | 1 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934142` — `FromPurchLineBuf.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934143` — `FromPurchLineBuf.DELETEALL;`
- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934144` — `TempItemTrkgEntry.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934145` — `TempItemTrkgEntry.DELETEALL;`
- **exit** — IF (MoveNegLines OR NOT ExactCostRevMandatory) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934150` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934228` — `FromPurchLineBuf.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934242` — `EXIT(TRUE);`

---

### Codeunit 6620.SplitSalesDocLinesPerItemTrkg

- Depth: 0
- Call path: Codeunit 6620.SplitSalesDocLinesPerItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 337 | WRITE | 1 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933296` — `FromSalesLineBuf.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933297` — `FromSalesLineBuf.DELETEALL;`
- **record_filter** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933298` — `TempItemTrkgEntry.RESET;`
- **record_write** — IF (FromShptOrRcpt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933299` — `TempItemTrkgEntry.DELETEALL;`
- **exit** — IF (MoveNegLines OR NOT ExactCostRevMandatory) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933304` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933372` — `FromSalesLineBuf.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2933387` — `EXIT(TRUE);`

---

### Codeunit 6620.TransfldsFromSalesToPurchLine

- Depth: 0
- Call path: Codeunit 6620.TransfldsFromSalesToPurchLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6620.UpdAllLineDim

- Depth: 0
- Call path: Codeunit 6620.UpdAllLineDim
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 3 |
| Table 5741 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935929` — `TransferLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935930` — `TransferLine.SETRANGE("Document No.", ToTrnfHeader."No.");`
- **record_write** — IF (TransferLine."Dimension Set ID" <> NewDimSetID) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935938` — `TransferLine.MODIFY;`

---

### Codeunit 6620.UpdateProformaInvLine

- Depth: 0
- Call path: Codeunit 6620.UpdateProformaInvLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 325 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936266` — `ToProformaInvLine.VALIDATE(Type,FromSalesLine.Type);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936267` — `ToProformaInvLine.VALIDATE(Description,FromSalesLine.Description);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936268` — `ToProformaInvLine.VALIDATE("Description 2",FromSalesLine."Description 2");`
- **record_lookup** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") THEN → IF (GLAcc."No." <> FromSalesLine."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936273` — `GLAcc.GET(FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") THEN → IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936276` — `ToProformaInvLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936278` — `ToProformaInvLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936279` — `ToProformaInvLine.VALIDATE("Variant Code",FromSalesLine."Variant Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936280` — `ToProformaInvLine.VALIDATE("Location Code",FromSalesLine."Location Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936281` — `ToProformaInvLine.VALIDATE("Unit of Measure",FromSalesLine."Unit of Measure");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936282` — `ToProformaInvLine.VALIDATE("Unit of Measure Code",FromSalesLine."Unit of Measure Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936283` — `ToProformaInvLine.VALIDATE(Quantity,FromSalesLine.Quantity);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR
               (FromSalesHeader."Prices Including VAT" <> ToProformaInvHeader."Prices Including VAT")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936292` — `ToProformaInvLine.VALIDATE("Unit Price",FromSalesLine."Unit Price");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR
               (FromSalesHeader."Prices Including VAT" <> ToProformaInvHeader."Prices Including VAT")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936293` — `ToProformaInvLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF (ToProformaInvLine.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936296` — `ToProformaInvLine.VALIDATE("Line Discount Amount",FromSalesLine."Line Discount Amount");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936298` — `ToProformaInvLine.VALIDATE("Work Type Code",FromSalesLine."Work Type Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF ((ToProformaInvLine."Document Type" = ToProformaInvLine."Document Type"::Order) AND
             (FromSalesLine."Purchasing Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936302` — `ToProformaInvLine.VALIDATE("Purchasing Code",FromSalesLine."Purchasing Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type = FromSalesLine.Type::" ") AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936305` — `ToProformaInvLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN → IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936314` — `ToProformaInvLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN → IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936315-2936316` — `ToProformaInvLine.VALIDATE(
              "Inv. Discount Amount",ROUND(FromSalesLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2936318` — `ToProformaInvLine.VALIDATE("Unit Cost (LCY)",FromSalesLine."Unit Cost (LCY)");`

---

### Codeunit 6620.UpdatePurchLine

- Depth: 0
- Call path: Codeunit 6620.UpdatePurchLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 325 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931994` — `ToPurchLine.VALIDATE(Type,FromPurchLine.Type);`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931995` — `ToPurchLine.VALIDATE(Description,FromPurchLine.Description);`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931996` — `ToPurchLine.VALIDATE("Description 2",FromPurchLine."Description 2");`
- **record_lookup** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") THEN → IF (GLAcc."No." <> FromPurchLine."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932001` — `GLAcc.GET(FromPurchLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") THEN → IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932004` — `ToPurchLine.VALIDATE("No.",FromPurchLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932006` — `ToPurchLine.VALIDATE("No.",FromPurchLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932007` — `ToPurchLine.VALIDATE("Variant Code",FromPurchLine."Variant Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932008` — `ToPurchLine.VALIDATE("Location Code",FromPurchLine."Location Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932009` — `ToPurchLine.VALIDATE("Unit of Measure",FromPurchLine."Unit of Measure");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932010` — `ToPurchLine.VALIDATE("Unit of Measure Code",FromPurchLine."Unit of Measure Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932011` — `ToPurchLine.VALIDATE(Quantity,FromPurchLine.Quantity);`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (FromPurchLine.Type <> FromPurchLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932013` — `ToPurchHeader.TESTFIELD("Currency Code",FromPurchHeader."Currency Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (FromPurchLine.Type <> FromPurchLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932014` — `ToPurchLine.VALIDATE("Direct Unit Cost",FromPurchLine."Direct Unit Cost");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (FromPurchLine.Type <> FromPurchLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932015` — `ToPurchLine.VALIDATE("Line Discount %",FromPurchLine."Line Discount %");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF (FromPurchLine.Type <> FromPurchLine.Type::Item) THEN → IF (ToPurchLine.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932017` — `ToPurchLine.VALIDATE("Line Discount Amount",FromPurchLine."Line Discount Amount");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) THEN → IF ((ToPurchLine."Document Type" = ToPurchLine."Document Type"::Order) AND
             (FromPurchLine."Purchasing Code" <> '') AND NOT FromPurchLine."Drop Shipment" AND
             NOT FromPurchLine."Special Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932023` — `ToPurchLine.VALIDATE("Purchasing Code",FromPurchLine."Purchasing Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") THEN → IF ((FromPurchLine.Type = FromPurchLine.Type::" ") AND (FromPurchLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932026` — `ToPurchLine.VALIDATE("No.",FromPurchLine."No.");`

---

### Codeunit 6620.UpdateRevPurchLineAmount

- Depth: 0
- Call path: Codeunit 6620.UpdateRevPurchLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((OrgQtyBase = 0) OR (PurchLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934747` — `EXIT;`

---

### Codeunit 6620.UpdateRevSalesLineAmount

- Depth: 0
- Call path: Codeunit 6620.UpdateRevSalesLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((OrgQtyBase = 0) OR (SalesLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934707` — `EXIT;`

---

### Codeunit 6620.UpdateSalesLine

- Depth: 0
- Call path: Codeunit 6620.UpdateSalesLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 325 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931783` — `ToSalesLine.VALIDATE(Type,FromSalesLine.Type);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931784` — `ToSalesLine.VALIDATE(Description,FromSalesLine.Description);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931785` — `ToSalesLine.VALIDATE("Description 2",FromSalesLine."Description 2");`
- **record_lookup** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") THEN → IF (GLAcc."No." <> FromSalesLine."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931790` — `GLAcc.GET(FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") THEN → IF (CopyThisLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931793` — `ToSalesLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931795` — `ToSalesLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931796` — `ToSalesLine.VALIDATE("Variant Code",FromSalesLine."Variant Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931797` — `ToSalesLine.VALIDATE("Location Code",FromSalesLine."Location Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931798` — `ToSalesLine.VALIDATE("Unit of Measure",FromSalesLine."Unit of Measure");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931799` — `ToSalesLine.VALIDATE("Unit of Measure Code",FromSalesLine."Unit of Measure Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931800` — `ToSalesLine.VALIDATE(Quantity,FromSalesLine.Quantity);`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR
               (FromSalesHeader."Prices Including VAT" <> ToSalesHeader."Prices Including VAT")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931809` — `ToSalesLine.VALIDATE("Unit Price",FromSalesLine."Unit Price");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR
               (FromSalesHeader."Prices Including VAT" <> ToSalesHeader."Prices Including VAT")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931810` — `ToSalesLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) THEN → IF (ToSalesLine.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931813` — `ToSalesLine.VALIDATE("Line Discount Amount",FromSalesLine."Line Discount Amount");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931815` — `ToSalesLine.VALIDATE("Work Type Code",FromSalesLine."Work Type Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) THEN → IF ((ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) AND
             (FromSalesLine."Purchasing Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931819` — `ToSalesLine.VALIDATE("Purchasing Code",FromSalesLine."Purchasing Code");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") THEN → IF ((FromSalesLine.Type = FromSalesLine.Type::" ") AND (FromSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931822` — `ToSalesLine.VALIDATE("No.",FromSalesLine."No.");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN → IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931831` — `ToSalesLine.VALIDATE("Line Discount %",FromSalesLine."Line Discount %");`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN → IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931832-2931833` — `ToSalesLine.VALIDATE(
              "Inv. Discount Amount",ROUND(FromSalesLine."Inv. Discount Amount",Currency."Amount Rounding Precision"));`
- **record_validation** — IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") ELSE → IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2931835` — `ToSalesLine.VALIDATE("Unit Cost (LCY)",FromSalesLine."Unit Cost (LCY)");`

---

### Codeunit 6620.ValidateShrtcutDimCode

- Depth: 0
- Call path: Codeunit 6620.ValidateShrtcutDimCode
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5740 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (OldDimSetID <> ToTrnfHeader."Dimension Set ID") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935908` — `ToTrnfHeader.MODIFY;`
- **record_write** — IF (OldDimSetID <> ToTrnfHeader."Dimension Set ID") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2935917` — `ToTrnfHeader.MODIFY;`

---

### Codeunit 6620.WarnPurchInvoicePmtDisc

- Depth: 0
- Call path: Codeunit 6620.WarnPurchInvoicePmtDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 25 | READ | 8 |

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932157` — `EXIT;`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932163` — `VendLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932164` — `VendLedgEntry.SETRANGE("Document Type",FromPurchHeader."Document Type"::Invoice);`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932165` — `VendLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **message** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])) THEN → IF (VendLedgEntry.FINDFIRST) THEN → IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND
             (VendLedgEntry."Journal Batch Name" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932170` — `MESSAGE(Text009,SELECTSTR(FromDocType,Text007),FromDocNo);`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932180` — `VendLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932181` — `VendLedgEntry.SETRANGE("Document Type",FromPurchHeader."Document Type"::"Credit Memo");`
- **record_filter** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932182` — `VendLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **message** — IF (IncludeHeader AND
         (ToPurchHeader."Document Type" IN
          [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,
           ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN → IF (VendLedgEntry.FINDFIRST) THEN → IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND
             (VendLedgEntry."Journal Batch Name" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932187` — `MESSAGE(Text006,SELECTSTR(FromDocType - 1,Text007),FromDocNo);`

---

### Codeunit 6620.WarnSalesInvoicePmtDisc

- Depth: 0
- Call path: Codeunit 6620.WarnSalesInvoicePmtDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 8 |

**Source-level effects by branch**

- **exit** — IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932117` — `EXIT;`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932123` — `CustLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932124` — `CustLedgEntry.SETRANGE("Document Type",FromSalesHeader."Document Type"::Invoice);`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932125` — `CustLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **message** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"])) THEN → IF (CustLedgEntry.FINDFIRST) THEN → IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND
             (CustLedgEntry."Journal Batch Name" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932130` — `MESSAGE(Text006,SELECTSTR(FromDocType,Text007),FromDocNo);`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::Invoice,ToSalesHeader."Document Type"::Order,
           ToSalesHeader."Document Type"::Quote,ToSalesHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932140` — `CustLedgEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::Invoice,ToSalesHeader."Document Type"::Order,
           ToSalesHeader."Document Type"::Quote,ToSalesHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932141` — `CustLedgEntry.SETRANGE("Document Type",FromSalesHeader."Document Type"::"Credit Memo");`
- **record_filter** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::Invoice,ToSalesHeader."Document Type"::Order,
           ToSalesHeader."Document Type"::Quote,ToSalesHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932142` — `CustLedgEntry.SETRANGE("Document No.",FromDocNo);`
- **message** — IF (IncludeHeader AND
         (ToSalesHeader."Document Type" IN
          [ToSalesHeader."Document Type"::Invoice,ToSalesHeader."Document Type"::Order,
           ToSalesHeader."Document Type"::Quote,ToSalesHeader."Document Type"::"Blanket Order"]) AND
         (FromDocType = FromDocType::"9")) THEN → IF (CustLedgEntry.FINDFIRST) THEN → IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND
             (CustLedgEntry."Journal Batch Name" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2932147` — `MESSAGE(Text006,SELECTSTR(FromDocType - 1,Text007),FromDocNo);`

---

### Codeunit 311.RaiseUpdateInterruptedError

- Depth: 1
- Call path: Codeunit 6620.CheckATOItemAvailable → Codeunit 311.RaiseUpdateInterruptedError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788023` — `ERROR(Text000);`

---

### Codeunit 311.SalesLineCheck

- Depth: 1
- Call path: Codeunit 6620.CheckItemAvailable → Codeunit 311.SalesLineCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.ShowAsmWarningYesNo

- Depth: 1
- Call path: Codeunit 6620.CheckATOItemAvailable → Codeunit 311.ShowAsmWarningYesNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.TransferLineCheck

- Depth: 1
- Call path: Codeunit 6620.CheckItemAvailableTransfer → Codeunit 311.TransferLineCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 312.SalesHeaderCheck

- Depth: 1
- Call path: Codeunit 6620.CheckCreditLimit → Codeunit 312.SalesHeaderCheck
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT GUIALLOWED) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788124` — `EXIT;`
- **error** — IF (CustCheckCreditLimit.SalesHeaderShowWarning(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788130` — `ERROR(Text000);`

---

### Codeunit 5805.InsertItemChargeAssgnt

- Depth: 1
- Call path: Codeunit 6620.CopyFromPurchDocAssgntToLine → Codeunit 5805.InsertItemChargeAssgnt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5805 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894492` — `ItemChargeAssgntPurch2.INSERT;`

---

### Codeunit 5807.InsertItemChargeAssgnt

- Depth: 1
- Call path: Codeunit 6620.CopyFromSalesDocAssgntToLine → Codeunit 5807.InsertItemChargeAssgnt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5809 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894874` — `ItemChargeAssgntSales2.INSERT;`

---

### Codeunit 905.ShowAvailability

- Depth: 1
- Call path: Codeunit 6620.CheckAsmOrderAvailability → Codeunit 905.ShowAvailability
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 905 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2830615` — `AssemblySetup.GET;`
- **exit** — IF (NOT GUIALLOWED OR
         TempAssemblyLine.ISEMPTY OR
         (NOT AssemblySetup."Stockout Warning" AND NOT ShowPageEvenIfEnoughComponentsAvailable) OR
         NOT GetWarningMode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2830621` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2830622` — `TmpAssemblyHeader.TESTFIELD("Item No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2830623` — `Item.GET(TmpAssemblyHeader."Item No.");`

---

### Table 111.AsmToShipmentExists

- Depth: 1
- Call path: Codeunit 6620.CheckCopyFromSalesShptAvail → Table 111.AsmToShipmentExists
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

### Table 37.AsmToOrderExists

- Depth: 1
- Call path: Codeunit 6620.CheckATOItemAvailable → Table 37.AsmToOrderExists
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

### Table 900.ShowDueDateBeforeWorkDateMsg

- Depth: 1
- Call path: Codeunit 6620.CopyAsmOrderToAsmOrder → Table 900.ShowDueDateBeforeWorkDateMsg
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:95512` — `EXIT;`

---

### Table 904.ATOCopyCheckAvailShowWarning

- Depth: 1
- Call path: Codeunit 6620.CheckATOItemAvailable → Table 904.ATOCopyCheckAvailShowWarning
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (SalesLine."Qty. to Assemble to Order" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97826` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97828` — `SalesSetup.GET;`
- **exit** — IF (NOT SalesSetup."Stockout Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97830` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97835` — `TempAsmHeader.INSERT;`
- **exit** — IF (NOT Recalculate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97838` — `EXIT(TransAvailAsmLinesToAsmLines(FromAsmHeader,TempAsmHeader,TempAsmLine,TRUE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97839` — `EXIT(TransAvailBOMCompToAsmLines(TempAsmHeader,TempAsmLine));`

---

### Table 904.InsertAsmHeader

- Depth: 1
- Call path: Codeunit 6620.CopyAsmOrderToAsmOrder → Table 904.InsertAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97274` — `AsmHeader.VALIDATE("Document Type",NewDocType);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97275` — `AsmHeader.VALIDATE("No.",NewDocNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97276` — `AsmHeader.INSERT(TRUE);`

---

### Table 904.PstdATOCopyCheckAvailShowWarn

- Depth: 1
- Call path: Codeunit 6620.CheckPostedATOItemAvailable → Table 904.PstdATOCopyCheckAvailShowWarn
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (SalesLine."Qty. to Assemble to Order" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97847` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97849` — `SalesSetup.GET;`
- **exit** — IF (NOT SalesSetup."Stockout Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97851` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97856` — `TempAsmHeader.INSERT;`
- **exit** — IF (NOT Recalculate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97859` — `EXIT(TransAvailPstdAsmLnsToAsmLns(FromPostedAsmHeader,TempAsmHeader,TempAsmLine));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97860` — `EXIT(TransAvailBOMCompToAsmLines(TempAsmHeader,TempAsmLine));`

---

## 4. Condition-to-data lineage

### Codeunit 6620.AddItemLedgerEntry

IF condition: (LotNo = '') AND (SerialNo = '')
- Source: AllObjects.txt:2935474
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo, SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgerEntry.GET(EntryNo)
- Source: AllObjects.txt:2935477
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LotNo = '') AND (SerialNo = '')) = True
    - Unresolved incoming values: EntryNo
  - Incoming path 2: IF ((LotNo = '') AND (SerialNo = '')) = False
    - Unresolved incoming values: EntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgerEntry.INSERT
- Source: AllObjects.txt:2935481
- Table field references:
  - TempItemLedgerEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (NOT ItemLedgerEntry.GET(EntryNo)) = True
    - Unresolved incoming values: TempItemLedgerEntry.INSERT
  - Incoming path 2: IF ((LotNo = '') AND (SerialNo = '')) = False -> IF (NOT ItemLedgerEntry.GET(EntryNo)) = True
    - Unresolved incoming values: TempItemLedgerEntry.INSERT
  - Incoming path 3: IF ((LotNo = '') AND (SerialNo = '')) = True -> IF (NOT ItemLedgerEntry.GET(EntryNo)) = False
    - Unresolved incoming values: TempItemLedgerEntry.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CalcVAT

IF condition: (ToPricesInclVAT = FromPricesInclVAT) OR (Value = 0)
- Source: AllObjects.txt:2934554
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPricesInclVAT, FromPricesInclVAT, Value
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPricesInclVAT
- Source: AllObjects.txt:2934557
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPricesInclVAT = FromPricesInclVAT) OR (Value = 0)) = True
    - Unresolved incoming values: ToPricesInclVAT
  - Incoming path 2: IF ((ToPricesInclVAT = FromPricesInclVAT) OR (Value = 0)) = False
    - Unresolved incoming values: ToPricesInclVAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckAsmOrderAvailability

IF condition: TempToAsmLine.FINDLAST
- Source: AllObjects.txt:2935229
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempToAsmLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmLineOnDestinationOrder.FINDSET
- Source: AllObjects.txt:2935237
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempToAsmLine.FINDLAST) = True
    - Unresolved incoming values: AsmLineOnDestinationOrder.FINDSET
  - Incoming path 2: IF (TempToAsmLine.FINDLAST) = False
    - Unresolved incoming values: AsmLineOnDestinationOrder.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyLineMgt.ShowAvailability(FALSE,TempToAsmHeader,TempToAsmLine)
- Source: AllObjects.txt:2935244
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempToAsmLine.FINDLAST) = True -> IF (AsmLineOnDestinationOrder.FINDSET) = True
    - Unresolved incoming values: TempToAsmHeader, TempToAsmLine
  - Incoming path 2: IF (TempToAsmLine.FINDLAST) = False -> IF (AsmLineOnDestinationOrder.FINDSET) = True
    - Unresolved incoming values: TempToAsmHeader, TempToAsmLine
  - Incoming path 3: IF (TempToAsmLine.FINDLAST) = True -> IF (AsmLineOnDestinationOrder.FINDSET) = False
    - Unresolved incoming values: TempToAsmHeader, TempToAsmLine
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckATOItemAvailable

IF condition: HideDialog
- Source: AllObjects.txt:2932391
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLink.ATOCopyCheckAvailShowWarning(            AsmHeader,ToSalesLine,TempAsmHeader,TempAsmLine,            NOT FromSalesLine.AsmToOrderExists(AsmHeader))
- Source: AllObjects.txt:2932394
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: AsmHeader, ToSalesLine, TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: AsmHeader, ToSalesLine, TempAsmHeader, TempAsmLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCheckAvail.ShowAsmWarningYesNo(TempAsmHeader,TempAsmLine)
- Source: AllObjects.txt:2932398
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ATOLink.ATOCopyCheckAvailShowWarning(            AsmHeader,ToSalesLine,TempAsmHeader,TempAsmLine,  …) = True
    - Unresolved incoming values: TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (HideDialog) = False -> IF (ATOLink.ATOCopyCheckAvailShowWarning(            AsmHeader,ToSalesLine,TempAsmHeader,TempAsmLine,  …) = True
    - Unresolved incoming values: TempAsmHeader, TempAsmLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCopyFromSalesCrMemoAvail

IF condition: NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])
- Source: AllObjects.txt:2932334
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesCrMemoLine.FIND('-')
- Source: AllObjects.txt:2932342
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCopyFromSalesHeaderAvail

IF condition: FromSalesLine.FIND('-')
- Source: AllObjects.txt:2932203
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2932213
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesLine.FIND('-')) = True
  - Incoming path 2: IF (FromSalesLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2932219
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True
  - Incoming path 2: IF (FromSalesLine.FIND('-')) = False -> IF ("Document Type" = "Document Type"::Order) = True
  - Incoming path 3: IF (FromSalesLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCopyFromSalesInvoiceAvail

IF condition: NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])
- Source: AllObjects.txt:2932275
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesInvLine.FIND('-')
- Source: AllObjects.txt:2932283
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCopyFromSalesRetRcptAvail

IF condition: NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])
- Source: AllObjects.txt:2932305
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnRcptLine.FIND('-')
- Source: AllObjects.txt:2932312
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCopyFromSalesShptAvail

IF condition: NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document Type"::Invoice])
- Source: AllObjects.txt:2932235
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesShptLine.FIND('-')
- Source: AllObjects.txt:2932242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2932253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False -> IF (FromSalesShptLine.FIND('-')) = True
  - Incoming path 3: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)
- Source: AllObjects.txt:2932254
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - Incoming path 3: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = False -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2932260
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True
  - Incoming path 3: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = False -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)
- Source: AllObjects.txt:2932261
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - Incoming path 2: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = False -> IF (FromSalesShptLine.FIND('-')) = True -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - Incoming path 3: IF (NOT (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::Order,ToSalesHeader."Document…) = True -> IF (FromSalesShptLine.FIND('-')) = False -> IF ("Document Type" = "Document Type"::Order) = True -> IF (FromSalesShptLine.AsmToShipmentExists(FromPostedAsmHeader)) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - Unresolved incoming values: FromPostedAsmHeader
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckCreditLimit

IF condition: SkipTestCreditLimit
- Source: AllObjects.txt:2935276
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipTestCreditLimit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: AllObjects.txt:2935279
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SkipTestCreditLimit) = True
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (SkipTestCreditLimit) = False
    - Unresolved incoming values: IncludeHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckItemAvailable

IF condition: HideDialog
- Source: AllObjects.txt:2932361
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Shipment Date" = 0D
- Source: AllObjects.txt:2932373
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Shipment Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: ToSalesLine."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesHeader."Shipment Date" <> 0D
- Source: AllObjects.txt:2932374
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - Incoming path 2: IF (HideDialog) = False -> IF (ToSalesLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCheckAvail.SalesLineCheck(ToSalesLine,TRUE)
- Source: AllObjects.txt:2932380
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True -> IF (ToSalesHeader."Shipment Date" <> 0D) = True
    - Unresolved incoming values: ToSalesLine
  - Incoming path 2: IF (HideDialog) = False -> IF (ToSalesLine."Shipment Date" = 0D) = True -> IF (ToSalesHeader."Shipment Date" <> 0D) = True
    - Unresolved incoming values: ToSalesLine
  - Incoming path 3: IF (HideDialog) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True -> IF (ToSalesHeader."Shipment Date" <> 0D) = False
    - Unresolved incoming values: ToSalesLine
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckItemAvailableTransfer

IF condition: HideDialog
- Source: AllObjects.txt:2935876
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransferLine."Shipment Date" = 0D
- Source: AllObjects.txt:2935879
- Table field references:
  - ToTransferLine -> Table 5741 (Transfer Line).Shipment Date [Field 38, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: ToTransferLine."Shipment Date"
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: ToTransferLine."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransferHeader."Shipment Date" <> 0D
- Source: AllObjects.txt:2935880
- Table field references:
  - ToTransferHeader -> Table 5740 (Transfer Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ToTransferLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToTransferHeader."Shipment Date"
  - Incoming path 2: IF (HideDialog) = False -> IF (ToTransferLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToTransferHeader."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCheckAvail.TransferLineCheck(ToTransferLine)
- Source: AllObjects.txt:2935888
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ToTransferLine."Shipment Date" = 0D) = True -> IF (ToTransferHeader."Shipment Date" <> 0D) = True
    - Unresolved incoming values: ToTransferLine
  - Incoming path 2: IF (HideDialog) = False -> IF (ToTransferLine."Shipment Date" = 0D) = True -> IF (ToTransferHeader."Shipment Date" <> 0D) = True
    - Unresolved incoming values: ToTransferLine
  - Incoming path 3: IF (HideDialog) = True -> IF (ToTransferLine."Shipment Date" = 0D) = True -> IF (ToTransferHeader."Shipment Date" <> 0D) = False
    - Unresolved incoming values: ToTransferLine
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckPostedATOItemAvailable

IF condition: HideDialog
- Source: AllObjects.txt:2932409
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLink.PstdATOCopyCheckAvailShowWarn(            PostedAsmHeader,ToSalesLine,TempAsmHeader,TempAsmLine,            NOT FromSalesShptLine.AsmToShipmentExists(PostedAsmHeader))
- Source: AllObjects.txt:2932412
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: PostedAsmHeader, ToSalesLine, TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: PostedAsmHeader, ToSalesLine, TempAsmHeader, TempAsmLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCheckAvail.ShowAsmWarningYesNo(TempAsmHeader,TempAsmLine)
- Source: AllObjects.txt:2932416
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (ATOLink.PstdATOCopyCheckAvailShowWarn(            PostedAsmHeader,ToSalesLine,TempAsmHeader,TempAsm…) = True
    - Unresolved incoming values: TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (HideDialog) = False -> IF (ATOLink.PstdATOCopyCheckAvailShowWarn(            PostedAsmHeader,ToSalesLine,TempAsmHeader,TempAsm…) = True
    - Unresolved incoming values: TempAsmHeader, TempAsmLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckRounding

IF condition: PurchSetup."Invoice Rounding"
- Source: AllObjects.txt:2932050
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CheckUnappliedLines

IF condition: SkippedLine AND MissingExCostRevLink
- Source: AllObjects.txt:2935287
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkippedLine, MissingExCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WarningDone
- Source: AllObjects.txt:2935288
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SkippedLine AND MissingExCostRevLink) = True
    - Unresolved incoming values: WarningDone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CollectItemTrkgPerPstDocLine

IF condition: "Reservation Status" = "Reservation Status"::Prospect
- Source: AllObjects.txt:2934329
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchase
- Source: AllObjects.txt:2934331
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Reservation Status" = "Reservation Status"::Prospect) = True
    - Unresolved incoming values: FromPurchase
  - Incoming path 2: IF ("Reservation Status" = "Reservation Status"::Prospect) = False
    - Unresolved incoming values: FromPurchase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ConvertFromBase

IF condition: "Qty. per Unit of Measure" = 0
- Source: AllObjects.txt:2934819
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyAsmOrderToAsmOrder

IF condition: ToAsmHeaderDocType = -1
- Source: AllObjects.txt:2934931
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToAsmHeaderDocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BasicAsmOrderCopy
- Source: AllObjects.txt:2934934
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 2934933)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 2934933)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.AsmToOrderExists(FromAsmHeader)
- Source: AllObjects.txt:2934937
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False
    - Unresolved incoming values: FromAsmHeader
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = False
    - Unresolved incoming values: FromAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InclAsmHeader
- Source: AllObjects.txt:2934944
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: InclAsmHeader
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: InclAsmHeader
  - Incoming path 3: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True
    - InclAsmHeader := TRUE (source line 2934941)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BasicAsmOrderCopy
- Source: AllObjects.txt:2934945
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 2934933)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 2934933)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
  - Incoming path 3: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True -> IF (InclAsmHeader) = True
    - Unresolved incoming values: BasicAsmOrderCopy
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BasicAsmOrderCopy
- Source: AllObjects.txt:2934953
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = False
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 2934933)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = False
    - BasicAsmOrderCopy := ToAsmHeaderDocNo <> '' (source line 2934933)
      - Upstream ToAsmHeaderDocNo has no tracked assignment on this path
  - Incoming path 3: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True -> IF (InclAsmHeader) = False
    - Unresolved incoming values: BasicAsmOrderCopy
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT BasicAsmOrderCopy
- Source: AllObjects.txt:2934956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: BasicAsmOrderCopy
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: BasicAsmOrderCopy
  - Incoming path 3: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: BasicAsmOrderCopy
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order
- Source: AllObjects.txt:2934965
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 3: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Shipment Date" = 0D
- Source: AllObjects.txt:2934966
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Shipment Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToAsmHeaderDocType = -1) = True -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - Incoming path 2: IF (ToAsmHeaderDocType = -1) = False -> IF (BasicAsmOrderCopy) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - Incoming path 3: IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine.AsmToOrderExists(FromAsmHeader)) = True -> IF (InclAsmHeader) = True -> IF (BasicAsmOrderCopy) = True -> IF (NOT BasicAsmOrderCopy) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyDocLines

IF condition: NOT RecalculateAmount
- Source: AllObjects.txt:2935264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecalculateAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToPurchLine.Type <> ToPurchLine.Type::" ") AND (ToPurchLine."No." <> '')
- Source: AllObjects.txt:2935266
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - ToPurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RecalculateAmount) = True
    - Unresolved incoming values: ToPurchLine.Type, ToPurchLine."No."
  - Incoming path 2: IF (NOT RecalculateAmount) = False
    - Unresolved incoming values: ToPurchLine.Type, ToPurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyFromPurchDocAssgntToLine

IF condition: FromItemChargeAssgntPurch.FIND('-')
- Source: AllObjects.txt:2932098
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyFromSalesDocAssgntToLine

IF condition: FromItemChargeAssgntSales.FIND('-')
- Source: AllObjects.txt:2932071
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyFromSalesToPurchDoc

IF condition: VendorNo = ''
- Source: AllObjects.txt:2931565
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VendorNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromSalesLine.FIND('-')
- Source: AllObjects.txt:2931575
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VendorNo = '') = True
  - Incoming path 2: IF (VendorNo = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesLine.Type = FromSalesLine.Type::" "
- Source: AllObjects.txt:2931584
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VendorNo = '') = True -> IF (NOT FromSalesLine.FIND('-')) = True
    - Unresolved incoming values: FromSalesLine.Type
  - Incoming path 2: IF (VendorNo = '') = False -> IF (NOT FromSalesLine.FIND('-')) = True
    - Unresolved incoming values: FromSalesLine.Type
  - Incoming path 3: IF (VendorNo = '') = True -> IF (NOT FromSalesLine.FIND('-')) = False
    - Unresolved incoming values: FromSalesLine.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND (Quantity <> 0)
- Source: AllObjects.txt:2931588
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VendorNo = '') = True -> IF (NOT FromSalesLine.FIND('-')) = True -> IF (FromSalesLine.Type = FromSalesLine.Type::" ") = False
    - Unresolved incoming values: Type, Quantity
  - Incoming path 2: IF (VendorNo = '') = False -> IF (NOT FromSalesLine.FIND('-')) = True -> IF (FromSalesLine.Type = FromSalesLine.Type::" ") = False
    - Unresolved incoming values: Type, Quantity
  - Incoming path 3: IF (VendorNo = '') = True -> IF (NOT FromSalesLine.FIND('-')) = False -> IF (FromSalesLine.Type = FromSalesLine.Type::" ") = False
    - Unresolved incoming values: Type, Quantity
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyProformaInvLine

IF condition: (ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProformaInvHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: AllObjects.txt:2936162
- Table field references:
  - ToProformaInvHeader -> Table 50003 (Proforma Inv. Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToProformaInvHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")
- Source: AllObjects.txt:2936167
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
  - FromSalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding", FromSalesHeader."Bill-to Customer No."
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False
    - Unresolved incoming values: SalesSetup."Invoice Rounding", FromSalesHeader."Bill-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND          (FromSalesLine."Attached to Line No." <> 0) OR          FromSalesLine."Prepayment Line" OR RoundingLineInserted
- Source: AllObjects.txt:2936172
- Table field references:
  - ToProformaInvHeader -> Table 50003 (Proforma Inv. Header).Language Code [Field 41, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
  - FromSalesLine -> Table 37 (Sales Line).Attached to Line No. [Field 80, Integer]
  - FromSalesLine -> Table 37 (Sales Line).Prepayment Line [Field 123, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True
    - RoundingLineInserted := FromSalesLine."No." = CustPostingGroup."Invoice Rounding Account" (source line 2936170)
      - Upstream FromSalesLine."No." has no tracked assignment on this path
      - Upstream CustPostingGroup."Invoice Rounding Account" has no tracked assignment on this path
    - Unresolved incoming values: ToProformaInvHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line"
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True
    - RoundingLineInserted := FromSalesLine."No." = CustPostingGroup."Invoice Rounding Account" (source line 2936170)
      - Upstream FromSalesLine."No." has no tracked assignment on this path
      - Upstream CustPostingGroup."Invoice Rounding Account" has no tracked assignment on this path
    - Unresolved incoming values: ToProformaInvHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line"
  - Incoming path 3: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False
    - Unresolved incoming values: ToProformaInvHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line", RoundingLineInserted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateLines AND NOT FromSalesLine."System-Created Entry"
- Source: AllObjects.txt:2936178
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - Incoming path 3: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document Type" IN [ToProformaInvLine."Document Type"::"Return Order",ToProformaInvLine."Document Type"::"Credit Memo"])
- Source: AllObjects.txt:2936186
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Type [Field 5, Option]
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Document Type [Field 1, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Document Type::Return Order - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToProformaInvLine."Document Type" := ToProformaInvHeader."Document Type" (source line 2936183)
      - Upstream ToProformaInvHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToProformaInvLine.Type
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToProformaInvLine."Document Type" := ToProformaInvHeader."Document Type" (source line 2936183)
      - Upstream ToProformaInvHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToProformaInvLine.Type
  - Incoming path 3: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToProformaInvLine."Document Type" := ToProformaInvHeader."Document Type" (source line 2936183)
      - Upstream ToProformaInvHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToProformaInvLine.Type
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (FromSalesLine."Appl.-from Item Entry" <> 0) AND          NOT MoveNegLines
- Source: AllObjects.txt:2936198
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).Appl.-from Item Entry [Field 5811, Integer]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - Incoming path 3: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateAmount
- Source: AllObjects.txt:2936203
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 2: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 3: IF ((ToProformaInvHeader."Document Type" IN [ToProformaInvHeader."Document Type"::"Return Order",ToProf…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader
- Source: AllObjects.txt:2936214
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvLine."Shipment Date" = 0D
- Source: AllObjects.txt:2936215
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Shipment Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine."Shipment Date"
  - Incoming path 2: IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine."Shipment Date"
  - Incoming path 3: IF (((ToProformaInvHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine."Shipment Date"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvHeader."Shipment Date" <> 0D
- Source: AllObjects.txt:2936216
- Table field references:
  - ToProformaInvHeader -> Table 50003 (Proforma Inv. Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToProformaInvLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToProformaInvHeader."Shipment Date"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToProformaInvLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToProformaInvHeader."Shipment Date"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND          (ToProformaInvLine."Document T…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToProformaInvLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToProformaInvHeader."Shipment Date"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")
- Source: AllObjects.txt:2936223
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Type [Field 5, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToProformaInvLine.Type
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToProformaInvLine.Type
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToProformaInvLine.Type
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RecalculateLines
- Source: AllObjects.txt:2936244
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 2: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 3: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: RecalculateLines
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: AllObjects.txt:2936250
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 2: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 3: CASE  -> CASE  -> IF (MoveNegLines AND (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ")) = True -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchCrMemoLinesToDoc

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2933755
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchCrMemoHeader."No." <> "Document No."
- Source: AllObjects.txt:2933757
- Table field references:
  - FromPurchCrMemoHeader -> Table 124 (Purch. Cr. Memo Hdr.).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromPurchCrMemoHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromPurchCrMemoHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,FromPurchLineBuf,                  FromPurchLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,FALSE)
- Source: AllObjects.txt:2933774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = False
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2933778
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: AllObjects.txt:2933786
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933779)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933779)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933779)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency Code",                    FromPurchHeader."Prices Including VAT",ToPurchHeader."Prices Including VAT")
- Source: AllObjects.txt:2933793
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
  - ToPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
  - FromPurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
  - ToPurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2933809
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchCrMemoHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2933813
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF (FromPurchCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: IF (FromPurchCrMemoHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Receipt No." <> OldCrMemoDocNo
- Source: AllObjects.txt:2933815
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldCrMemoDocNo
  - Incoming path 2: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldCrMemoDocNo
  - Incoming path 3: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldCrMemoDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldReturnShptDocNo
- Source: AllObjects.txt:2933820
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OldReturnShptDocNo
  - Incoming path 2: CASE 
    - Unresolved incoming values: OldReturnShptDocNo
  - Incoming path 3: CASE 
    - Unresolved incoming values: OldReturnShptDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type <> Type::" ") OR ("Attached to Line No." = 0)
- Source: AllObjects.txt:2933825
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')
- Source: AllObjects.txt:2933833
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933827)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2933822)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2933822
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - Incoming path 2: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933827)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2933822)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2933822
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - Incoming path 3: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933827)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2933822)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2933822
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')
- Source: AllObjects.txt:2933840
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 2: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 3: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)
- Source: AllObjects.txt:2933844
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 2: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 3: CASE  -> IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: AllObjects.txt:2933845
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 2: IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 3: IF ("Document No." <> OldReturnShptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: AllObjects.txt:2933847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchDoc

IF condition: FromDocNo = ''
- Source: AllObjects.txt:2931229
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: AllObjects.txt:2931234
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2931243
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp…
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "No.")
- Source: AllObjects.txt:2931245
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
  - FromPurchHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True
    - Unresolved incoming values: FromPurchHeader."Document Type", FromPurchHeader."No."
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False
    - Unresolved incoming values: FromPurchHeader."Document Type", FromPurchHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2931249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2931255
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Receipt")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2931263
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Invoice")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2931269
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Return Shipment")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2931276
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (PurchDocType::"Posted Credit Memo")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: AllObjects.txt:2931283
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: AllObjects.txt:2931290
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.FINDFIRST
- Source: AllObjects.txt:2931291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDFIRST
  - Incoming path 2: CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDFIRST
  - Incoming path 3: CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDFIRST
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CONFIRM(                    Text002 +                    Text003,TRUE,                    "Document Type","No.")
- Source: AllObjects.txt:2931293
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (ToPurchLine.FINDFIRST) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 2: IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (ToPurchLine.FINDFIRST) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 3: IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (ToPurchLine.FINDFIRST) = True
    - Unresolved incoming values: Text002, Text003
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.FINDLAST
- Source: AllObjects.txt:2931304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDLAST
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDLAST
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True -> IF ((FromPurchHeader."Document Type" = "Document Type") AND                  (FromPurchHeader."No." = "…) = False -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine.FINDLAST
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: AllObjects.txt:2931309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE 
    - Unresolved incoming values: IncludeHeader
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(FromPurchHeader."Buy-from Vendor No.")
- Source: AllObjects.txt:2931310
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Buy-from Vendor No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromPurchHeader."Buy-from Vendor No."
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromPurchHeader."Buy-from Vendor No."
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromPurchHeader."Buy-from Vendor No."
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET(FromPurchHeader."Pay-to Vendor No.")
- Source: AllObjects.txt:2931312
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Pay-to Vendor No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE  -> IF (IncludeHeader) = True -> IF (Vend.GET(FromPurchHeader."Buy-from Vendor No.")) = True -> CASE 
    - Unresolved incoming values: FromPurchHeader."Pay-to Vendor No."
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> CASE  -> IF (IncludeHeader) = True -> IF (Vend.GET(FromPurchHeader."Buy-from Vendor No.")) = True -> CASE 
    - Unresolved incoming values: FromPurchHeader."Pay-to Vendor No."
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: FromPurchHeader."Pay-to Vendor No."
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: AllObjects.txt:2931315
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <> "Document Type"::Order
- Source: AllObjects.txt:2931326
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo…
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType IN [PurchDocType::Quote,PurchDocType::"Blanket Order"]
- Source: AllObjects.txt:2931328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = False
    - Unresolved incoming values: FromDocType, PurchDocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldPurchHeader."Posting Date" = 0D
- Source: AllObjects.txt:2931329
- Table field references:
  - OldPurchHeader -> Table 38 (Purchase Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = True -> IF (FromDocType IN [PurchDocType::Quote,PurchDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldPurchHeader."Posting Date"
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,             PurchDocType::"Blanket Order",             PurchDo… -> IF ("Document Type" <> "Document Type"::Order) = False -> IF (FromDocType IN [PurchDocType::Quote,PurchDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldPurchHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Released
- Source: AllObjects.txt:2931357
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IncludeHeader) = True -> IF (Vend.GET(FromPurchHeader."Buy-from Vendor No.")) = True -> CASE  -> IF (Vend.GET(FromPurchHeader."Pay-to Vendor No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: CASE 
    - Unresolved incoming values: Status
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR IncludeHeader
- Source: AllObjects.txt:2931361
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 2: CASE  -> IF (Status = Status::Released) = True -> CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 3: CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2931363
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 2: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 3: CASE  -> CASE  -> IF (Status = Status::Released) = True -> CASE  -> IF (MoveNegLines OR IncludeHeader) = True -> CASE 
    - Unresolved incoming values: MoveNegLines
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateLines
- Source: AllObjects.txt:2931367
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 2: CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 3: CASE 
    - Unresolved incoming values: RecalculateLines
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR              ((FromDocType = PurchDocType::"Posted Credit Memo") AND               …
- Source: AllObjects.txt:2931378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 2: CASE 
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 3: CASE 
    - Unresolved incoming values: FromDocType, PurchDocType
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = PurchDocType::"Posted Invoice"
- Source: AllObjects.txt:2931384
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 2: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 3: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.FINDFIRST
- Source: AllObjects.txt:2931391
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE 
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 2: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE 
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 3: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE 
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = PurchDocType::"Posted Invoice"
- Source: AllObjects.txt:2931392
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE  -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 2: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE  -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - Incoming path 3: CASE  -> IF (((FromDocType = PurchDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True -> IF (FromDocType = PurchDocType::"Posted Invoice") = True -> CASE  -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, PurchDocType
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Blanket Order","Document Type"::Quote]
- Source: AllObjects.txt:2931407
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2931411
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Payment Terms Code" <> '') AND ("Document Date" <> 0D)
- Source: AllObjects.txt:2931415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - Incoming path 2: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - Incoming path 3: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
- Source: AllObjects.txt:2931419
- Table field references:
  - PaymentTerms -> Table 3 (Payment Terms).Calc. Pmt. Disc. on Cr. Memos [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (("Payment Terms Code" <> '') AND ("Document Date" <> 0D)) = True -> CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - Incoming path 2: CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - Incoming path 3: CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: AllObjects.txt:2931426
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: CASE 
    - Unresolved incoming values: CreateToHeader
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: AllObjects.txt:2931434
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2931446
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToPurchLine.FINDLAST) = False -> CASE  -> IF (IncludeHeader) = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp…
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine.FIND('-')
- Source: AllObjects.txt:2931448
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FINDLAST) = False -> CASE  -> IF (IncludeHeader) = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = True
  - Incoming path 2: IF (ToPurchLine.FINDLAST) = False -> CASE  -> IF (IncludeHeader) = False -> CASE  -> CASE FromDocType IN (PurchDocType::Quote,           PurchDocType::"Blanket Order",           PurchDocTyp… -> IF (MoveNegLines) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2931464
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines
  - 111 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2931473
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 2: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 3: CASE 
    - Unresolved incoming values: MoveNegLines
  - 111 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2931482
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 2: CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 3: CASE  -> IF (MoveNegLines) = True -> CASE 
    - Unresolved incoming values: MoveNegLines
  - 111 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 6 additional IF/CASE nodes omitted for report size.

### Codeunit 6620.CopyPurchInvExtTextToDoc

IF condition: ToPurchLine2.ISEMPTY
- Source: AllObjects.txt:2933697
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2933701
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToPurchLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchInvLinesToDoc

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2933568
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchInvHeader."No." <> "Document No."
- Source: AllObjects.txt:2933570
- Table field references:
  - FromPurchInvHeader -> Table 122 (Purch. Inv. Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromPurchInvHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromPurchInvHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,FromPurchLineBuf,                  FromPurchLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,FALSE)
- Source: AllObjects.txt:2933588
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchInvHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = False
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntryBuf, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2933592
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: AllObjects.txt:2933600
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933593)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933593)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2933593)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency Code",                    FromPurchHeader."Prices Including VAT",ToPurchHeader."Prices Including VAT")
- Source: AllObjects.txt:2933607
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
  - ToPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
  - FromPurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
  - ToPurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code", ToPurchHeader."Currency Code", FromPurchHeader."Prices Including VAT", ToPurchHeader."Prices Including VAT"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2933622
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchInvHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2933626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF (FromPurchInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: IF (FromPurchInvHeader."No." <> "Document No.") = False -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Receipt No." <> OldInvDocNo
- Source: AllObjects.txt:2933628
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldInvDocNo
  - Incoming path 2: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldInvDocNo
  - Incoming path 3: IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromPurchHeader."Currency Code",ToPurchHeader."Currency…) = True -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: OldInvDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldRcptDocNo
- Source: AllObjects.txt:2933633
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OldRcptDocNo
  - Incoming path 2: CASE 
    - Unresolved incoming values: OldRcptDocNo
  - Incoming path 3: CASE 
    - Unresolved incoming values: OldRcptDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type <> Type::" ") OR ("Attached to Line No." = 0)
- Source: AllObjects.txt:2933638
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE 
    - Unresolved incoming values: Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    FromPurchLine2,NextLineNo,LinesNotCopied,"Return Shipment No." = '')
- Source: AllObjects.txt:2933646
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933640)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2933635)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2933635
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - Incoming path 2: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933640)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2933635)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2933635
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - Incoming path 3: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromPurchLine2 := FromPurchLineBuf (source line 2933640)
      - Upstream FromPurchLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2933635)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2933635
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, LinesNotCopied
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')
- Source: AllObjects.txt:2933653
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 2: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 3: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)
- Source: AllObjects.txt:2933657
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 2: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 3: CASE  -> IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: AllObjects.txt:2933658
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 2: IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - Incoming path 3: IF ("Document No." <> OldRcptDocNo) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: AllObjects.txt:2933660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopyPurchLine(                    ToPurchHeader,ToPurchLine,FromPurchHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0) AND ("Prod. Order No." = '')) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True -> IF ("Job No." <> '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchLine

IF condition: ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND          (FromPurchLine."Attached to Line No." <> 0) OR          FromPurchLine."Prepayment Line" OR RoundingLineInserted
- Source: AllObjects.txt:2931896
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
  - FromPurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
  - FromPurchLine -> Table 39 (Purchase Line).Attached to Line No. [Field 80, Integer]
  - FromPurchLine -> Table 39 (Purchase Line).Prepayment Line [Field 123, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchHeader."Language Code", FromPurchHeader."Language Code", RecalculateLines, FromPurchLine."Attached to Line No.", FromPurchLine."Prepayment Line", RoundingLineInserted
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateLines AND NOT FromPurchLine."System-Created Entry"
- Source: AllObjects.txt:2931902
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True
    - Unresolved incoming values: RecalculateLines, FromPurchLine."System-Created Entry"
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False
    - Unresolved incoming values: RecalculateLines, FromPurchLine."System-Created Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.Type = ToPurchLine.Type::Item
- Source: AllObjects.txt:2931913
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True
    - Unresolved incoming values: ToPurchLine.Type
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True
    - Unresolved incoming values: ToPurchLine.Type
  - Incoming path 3: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False
    - Unresolved incoming values: ToPurchLine.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.Type <> ToPurchLine.Type::" "
- Source: AllObjects.txt:2931917
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Type
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Type
  - Incoming path 3: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Type
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (FromPurchLine."Appl.-to Item Entry" <> 0) AND          NOT MoveNegLines
- Source: AllObjects.txt:2931926
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLine -> Table 39 (Purchase Line).Appl.-to Item Entry [Field 38, Integer]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True
    - Unresolved incoming values: ExactCostRevMandatory, FromPurchLine.Type, FromPurchLine."Appl.-to Item Entry", MoveNegLines
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True
    - Unresolved incoming values: ExactCostRevMandatory, FromPurchLine.Type, FromPurchLine."Appl.-to Item Entry", MoveNegLines
  - Incoming path 3: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True
    - Unresolved incoming values: ExactCostRevMandatory, FromPurchLine.Type, FromPurchLine."Appl.-to Item Entry", MoveNegLines
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateAmount
- Source: AllObjects.txt:2931931
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 3: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader
- Source: AllObjects.txt:2931942
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = False -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Expected Receipt Date" = 0D
- Source: AllObjects.txt:2931943
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Expected Receipt Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - Incoming path 2: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - Incoming path 3: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchHeader."Expected Receipt Date" <> 0D
- Source: AllObjects.txt:2931944
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Expected Receipt Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchHeader."Expected Receipt Date"
  - Incoming path 2: IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchHeader."Expected Receipt Date"
  - Incoming path 3: IF (ToPurchLine.Type = ToPurchLine.Type::Item) = True -> IF (ToPurchLine.Type <> ToPurchLine.Type::" ") = True -> IF (ExactCostRevMandatory AND          (FromPurchLine.Type = FromPurchLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchHeader."Expected Receipt Date"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")
- Source: AllObjects.txt:2931951
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MoveNegLines, ToPurchLine.Type
  - Incoming path 2: CASE 
    - Unresolved incoming values: MoveNegLines, ToPurchLine.Type
  - Incoming path 3: CASE 
    - Unresolved incoming values: MoveNegLines, ToPurchLine.Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines
- Source: AllObjects.txt:2931956
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
  - FromPurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader."Language Code", FromPurchHeader."Language Code", RecalculateLines
  - Incoming path 2: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader."Language Code", FromPurchHeader."Language Code", RecalculateLines
  - Incoming path 3: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader."Language Code", FromPurchHeader."Language Code", RecalculateLines
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)
- Source: AllObjects.txt:2931957
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToPurchLine
  - Incoming path 2: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToPurchLine
  - Incoming path 3: CASE  -> IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToPurchLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RecalculateLines
- Source: AllObjects.txt:2931975
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 2: IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 3: IF (MoveNegLines AND (ToPurchLine.Type <> ToPurchLine.Type::" ")) = True -> CASE  -> IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: AllObjects.txt:2931981
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 2: IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 3: IF ((ToPurchHeader."Language Code" <> FromPurchHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchRcptExtTextToDoc

IF condition: ToPurchLine2.ISEMPTY
- Source: AllObjects.txt:2933509
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2933513
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToPurchLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchRcptLinesToDoc

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2933420
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchRcptHeader."No." <> "Document No."
- Source: AllObjects.txt:2933422
- Table field references:
  - FromPurchRcptHeader -> Table 120 (Purch. Rcpt. Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromPurchRcptHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromPurchRcptHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldDocNo
- Source: AllObjects.txt:2933432
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchRcptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = False
    - Unresolved incoming values: OldDocNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPurchLineBuf,                  FromPurchLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,TRUE)
- Source: AllObjects.txt:2933439
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2933443
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: AllObjects.txt:2933451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933444)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933444)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933444)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyLine
- Source: AllObjects.txt:2933458
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromPurchRcptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertDocNoLine
- Source: AllObjects.txt:2933460
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 2: IF (FromPurchRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 3: IF (FromPurchRcptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLineBuf.Type <> FromPurchLineBuf.Type::" ") OR                  (FromPurchLineBuf."Attached to Line No." = 0)
- Source: AllObjects.txt:2933464
- Table field references:
  - FromPurchLineBuf -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLineBuf -> Table 39 (Purchase Line).Attached to Line No. [Field 80, Integer]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - Incoming path 2: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - Incoming path 3: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2933469
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine."Prod. Order No." <> ''
- Source: AllObjects.txt:2933471
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Prod. Order No. [Field 5401, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: FromPurchLine."Prod. Order No."
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: FromPurchLine."Prod. Order No."
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: FromPurchLine."Prod. Order No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)
- Source: AllObjects.txt:2933473
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2933476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitLine
- Source: AllObjects.txt:2933477
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 2: IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 3: IF (IsTimeForUpdate) = True -> CASE  -> IF (FromPurchLine."Prod. Order No." <> '') = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchReturnShptExtTxtToDoc

IF condition: ToPurchLine2.ISEMPTY
- Source: AllObjects.txt:2933993
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2933997
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToPurchLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyPurchReturnShptLinesToDoc

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2933906
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnShptHeader."No." <> "Document No."
- Source: AllObjects.txt:2933908
- Table field references:
  - FromReturnShptHeader -> Table 6650 (Return Shipment Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromReturnShptHeader."No."
  - Incoming path 2: IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromReturnShptHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldDocNo
- Source: AllObjects.txt:2933918
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromReturnShptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = False
    - Unresolved incoming values: OldDocNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPurchLineBuf,                  FromPurchLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,TRUE)
- Source: AllObjects.txt:2933925
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToPurchHeader, FromPurchHeader, ItemLedgEntry, FromPurchLineBuf, FromPurchLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2933929
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: AllObjects.txt:2933937
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933930)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933930)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitPurchDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromPurchLineBuf,                     FromPurchLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933930)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyLine
- Source: AllObjects.txt:2933944
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 2: IF (IsTimeForUpdate) = False -> IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 3: IF (IsTimeForUpdate) = True -> IF (FromReturnShptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertDocNoLine
- Source: AllObjects.txt:2933946
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 2: IF (FromReturnShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 3: IF (FromReturnShptHeader."No." <> "Document No.") = False -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLineBuf.Type <> FromPurchLineBuf.Type::" ") OR                  (FromPurchLineBuf."Attached to Line No." = 0)
- Source: AllObjects.txt:2933950
- Table field references:
  - FromPurchLineBuf -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLineBuf -> Table 39 (Purchase Line).Attached to Line No. [Field 80, Integer]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - Incoming path 2: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - Incoming path 3: IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdPurchLinesPerILE(                  ToPurchHeader,FromPurchHeader,ItemLedgEntry,FromPur…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True -> IF (InsertDocNoLine) = True
    - Unresolved incoming values: FromPurchLineBuf.Type, FromPurchLineBuf."Attached to Line No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2933955
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,NextLineNo,LinesNotCopied,FALSE)
- Source: AllObjects.txt:2933957
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToPurchHeader, ToPurchLine, FromPurchHeader, FromPurchLineBuf, NextLineNo, LinesNotCopied
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2933960
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitLine
- Source: AllObjects.txt:2933961
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 2: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 3: CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopyPurchLine(                        ToPurchHeader,ToPurchLine,FromPurchHeader,FromPurchLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyReturnRcptExtTextToDoc

IF condition: ToSalesLine2.ISEMPTY
- Source: AllObjects.txt:2933188
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2933192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToSalesLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesCrMemoExtTextToDoc

IF condition: ToSalesLine2.ISEMPTY
- Source: AllObjects.txt:2933042
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2933046
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToSalesLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesCrMemoLinesToDoc

IF condition: (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: AllObjects.txt:2932900
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2932917
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesCrMemoHeader."No." <> "Document No."
- Source: AllObjects.txt:2932919
- Table field references:
  - FromSalesCrMemoHeader -> Table 114 (Sales Cr.Memo Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromSalesCrMemoHeader."No."
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromSalesCrMemoHeader."No."
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromSalesCrMemoHeader."No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,FromSalesLineBuf,                  FromSalesLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,FALSE)
- Source: AllObjects.txt:2932936
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2932940
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: AllObjects.txt:2932948
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2932941)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2932941)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2932941)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency Code",                    FromSalesHeader."Prices Including VAT",ToSalesHeader."Prices Including VAT")
- Source: AllObjects.txt:2932955
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - ToSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
  - ToSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2932971
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (IsTimeForUpdate) = True -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (IsTimeForUpdate) = False -> IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True
    - Unresolved incoming values: FINDSET
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2932975
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: IF (FromSalesCrMemoHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency…) = True -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipment No." <> OldCrMemoDocNo
- Source: AllObjects.txt:2932977
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OldCrMemoDocNo
  - Incoming path 2: CASE 
    - Unresolved incoming values: OldCrMemoDocNo
  - Incoming path 3: CASE 
    - Unresolved incoming values: OldCrMemoDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)
- Source: AllObjects.txt:2932982
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE 
  - Incoming path 2: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE 
  - Incoming path 3: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type <> Type::" ") OR ("Attached to Line No." = 0)
- Source: AllObjects.txt:2932987
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')
- Source: AllObjects.txt:2932995
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromSalesLine2 := FromSalesLineBuf (source line 2932989)
      - Upstream FromSalesLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2932984)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2932984
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, LinesNotCopied
  - Incoming path 2: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromSalesLine2 := FromSalesLineBuf (source line 2932989)
      - Upstream FromSalesLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2932984)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2932984
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, LinesNotCopied
  - Incoming path 3: CASE  -> IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - FromSalesLine2 := FromSalesLineBuf (source line 2932989)
      - Upstream FromSalesLineBuf has no tracked assignment on this path
    - NextLineNo := NextLineNo + 10000 (source line 2932984)
      - Depends on NextLineNo assigned NextLineNo + 10000 at line 2932984
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, LinesNotCopied
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND (Quantity <> 0)
- Source: AllObjects.txt:2933002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 2: IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 3: IF ("Shipment No." <> OldCrMemoDocNo) = True -> CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)
- Source: AllObjects.txt:2933006
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 2: CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 3: CASE  -> IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: AllObjects.txt:2933007
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: IF (("Document No." <> OldReturnRcptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesDoc

IF condition: FromDocNo = ''
- Source: AllObjects.txt:2930836
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: AllObjects.txt:2930841
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2930853
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp…
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "No.")
- Source: AllObjects.txt:2930855
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - FromSalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True
    - Unresolved incoming values: FromSalesHeader."Document Type", FromSalesHeader."No."
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = False
    - Unresolved incoming values: FromSalesHeader."Document Type", FromSalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <= "Document Type"::Invoice
- Source: AllObjects.txt:2930860
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2930867
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2930875
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Shipment")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <= "Document Type"::Invoice
- Source: AllObjects.txt:2930887
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Invoice")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: AllObjects.txt:2930890
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Invoice") -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: IncludeHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2930896
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Invoice") -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (IncludeHeader) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Invoice") -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (IncludeHeader) = False
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Invoice") -> IF ("Document Type" <= "Document Type"::Invoice) = False
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2930904
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Return Receipt")
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <= "Document Type"::Invoice
- Source: AllObjects.txt:2930911
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Credit Memo")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: AllObjects.txt:2930914
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Credit Memo") -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: IncludeHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IncludeHeader AND NOT RecalculateLines
- Source: AllObjects.txt:2930920
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Credit Memo") -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (IncludeHeader) = True
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Credit Memo") -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (IncludeHeader) = False
    - Unresolved incoming values: IncludeHeader, RecalculateLines
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::"Posted Credit Memo") -> IF ("Document Type" <= "Document Type"::Invoice) = False
    - Unresolved incoming values: IncludeHeader, RecalculateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: AllObjects.txt:2930926
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True
    - Unresolved incoming values: CreateToHeader
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: AllObjects.txt:2930933
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ToSalesLine.ISEMPTY
- Source: AllObjects.txt:2930934
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToSalesLine.ISEMPTY
  - Incoming path 2: IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToSalesLine.ISEMPTY
  - Incoming path 3: IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToSalesLine.ISEMPTY
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CONFIRM(                    Text002 +                    Text003,TRUE,                    "Document Type","No.")
- Source: AllObjects.txt:2930936
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToSalesLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 2: IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToSalesLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 3: IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (NOT IncludeHeader AND NOT RecalculateLines) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToSalesLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.FINDLAST
- Source: AllObjects.txt:2930947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE 
    - Unresolved incoming values: ToSalesLine.FINDLAST
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE 
    - Unresolved incoming values: ToSalesLine.FINDLAST
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE 
    - Unresolved incoming values: ToSalesLine.FINDLAST
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: AllObjects.txt:2930952
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE 
    - Unresolved incoming values: IncludeHeader
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(FromSalesHeader."Sell-to Customer No.")
- Source: AllObjects.txt:2930953
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Quote,           SalesDocType::"Blanket Order",           SalesDocTyp… -> CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(FromSalesHeader."Bill-to Customer No.")
- Source: AllObjects.txt:2930955
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE  -> IF (IncludeHeader) = True -> IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - Incoming path 2: CASE  -> IF (ToSalesLine.FINDLAST) = True -> CASE  -> IF (IncludeHeader) = True -> IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: AllObjects.txt:2930958
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <> "Document Type"::Order
- Source: AllObjects.txt:2930969
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo…
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = SalesDocType::"Return Order"
- Source: AllObjects.txt:2930971
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = False
    - Unresolved incoming values: FromDocType, SalesDocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType IN [SalesDocType::Quote,SalesDocType::"Blanket Order"]
- Source: AllObjects.txt:2930973
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = True -> IF (FromDocType = SalesDocType::"Return Order") = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = False -> IF (FromDocType = SalesDocType::"Return Order") = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = True -> IF (FromDocType = SalesDocType::"Return Order") = False
    - Unresolved incoming values: FromDocType, SalesDocType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldSalesHeader."Posting Date" = 0D
- Source: AllObjects.txt:2930974
- Table field references:
  - OldSalesHeader -> Table 36 (Sales Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = True -> IF (FromDocType = SalesDocType::"Return Order") = True -> IF (FromDocType IN [SalesDocType::Quote,SalesDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldSalesHeader."Posting Date"
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = False -> IF (FromDocType = SalesDocType::"Return Order") = True -> IF (FromDocType IN [SalesDocType::Quote,SalesDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldSalesHeader."Posting Date"
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> IF ("Document Type" <> "Document Type"::Order) = True -> IF (FromDocType = SalesDocType::"Return Order") = False -> IF (FromDocType IN [SalesDocType::Quote,SalesDocType::"Blanket Order"]) = True
    - Unresolved incoming values: OldSalesHeader."Posting Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (UPPERCASE(USERID) = 'DATASCRIP\ARI_FERDIAN')
- Source: AllObjects.txt:2930988
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::"Posted Invoice")
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Released
- Source: AllObjects.txt:2931007
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE  -> IF (Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE  -> IF (Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> CASE  -> CASE FromDocType IN (SalesDocType::Quote,             SalesDocType::"Blanket Order",             SalesDo… -> CASE 
    - Unresolved incoming values: Status
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR IncludeHeader
- Source: AllObjects.txt:2931011
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 2: CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 3: CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateLines
- Source: AllObjects.txt:2931015
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 2: CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 3: CASE 
    - Unresolved incoming values: RecalculateLines
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((FromDocType = SalesDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) OR              ((FromDocType = SalesDocType::"Posted Credit Memo") AND               …
- Source: AllObjects.txt:2931028
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 2: CASE 
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 3: CASE 
    - Unresolved incoming values: FromDocType, SalesDocType
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = SalesDocType::"Posted Invoice"
- Source: AllObjects.txt:2931034
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (((FromDocType = SalesDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 2: CASE  -> IF (((FromDocType = SalesDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 3: CASE  -> IF (((FromDocType = SalesDocType::"Posted Invoice") AND               ("Document Type" IN ["Document Ty…) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.FINDFIRST
- Source: AllObjects.txt:2931041
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = SalesDocType::"Posted Invoice"
- Source: AllObjects.txt:2931042
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 2: CASE  -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - Incoming path 3: CASE  -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: FromDocType, SalesDocType
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Blanket Order","Document Type"::Quote]
- Source: AllObjects.txt:2931057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2931061
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Payment Terms Code" <> '') AND ("Document Date" <> 0D)
- Source: AllObjects.txt:2931065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - Incoming path 2: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - Incoming path 3: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
- Source: AllObjects.txt:2931069
- Table field references:
  - PaymentTerms -> Table 3 (Payment Terms).Calc. Pmt. Disc. on Cr. Memos [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (("Payment Terms Code" <> '') AND ("Document Date" <> 0D)) = True -> CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - Incoming path 2: CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - Incoming path 3: CASE 
    - Unresolved incoming values: PaymentTerms."Calc. Pmt. Disc. on Cr. Memos"
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: AllObjects.txt:2931076
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: CASE 
    - Unresolved incoming values: CreateToHeader
  - 116 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 16 additional IF/CASE nodes omitted for report size.

### Codeunit 6620.CopySalesDocToProforma

IF condition: FromDocNo = ''
- Source: AllObjects.txt:2935968
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: AllObjects.txt:2935973
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2935980
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order)
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "No.")
- Source: AllObjects.txt:2935982
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - FromSalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True
    - Unresolved incoming values: FromSalesHeader."Document Type", FromSalesHeader."No."
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False
    - Unresolved incoming values: FromSalesHeader."Document Type", FromSalesHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <= "Document Type"::Invoice
- Source: AllObjects.txt:2935987
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: AllObjects.txt:2936000
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True
    - Unresolved incoming values: CreateToHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: AllObjects.txt:2936007
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False
    - Unresolved incoming values: IncludeHeader
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ToProformaInvLine.ISEMPTY
- Source: AllObjects.txt:2936008
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToProformaInvLine.ISEMPTY
  - Incoming path 2: CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToProformaInvLine.ISEMPTY
  - Incoming path 3: CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True
    - Unresolved incoming values: ToProformaInvLine.ISEMPTY
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CONFIRM(                    Text002 +                    Text003,TRUE,                    "Document Type","No.")
- Source: AllObjects.txt:2936010
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToProformaInvLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 2: IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToProformaInvLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 3: IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = False -> IF (IncludeHeader) = True -> IF (NOT ToProformaInvLine.ISEMPTY) = True
    - Unresolved incoming values: Text002, Text003
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvLine.FINDLAST
- Source: AllObjects.txt:2936021
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine.FINDLAST
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = True -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine.FINDLAST
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF ((FromSalesHeader."Document Type" = "Document Type") AND                  (FromSalesHeader."No." = "…) = False -> IF ("Document Type" <= "Document Type"::Invoice) = True -> IF (CreateToHeader) = True
    - Unresolved incoming values: ToProformaInvLine.FINDLAST
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader
- Source: AllObjects.txt:2936026
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE 
    - Unresolved incoming values: IncludeHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE 
    - Unresolved incoming values: IncludeHeader
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(FromSalesHeader."Sell-to Customer No.")
- Source: AllObjects.txt:2936027
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Sell-to Customer No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - Incoming path 3: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE  -> IF (IncludeHeader) = True
    - Unresolved incoming values: FromSalesHeader."Sell-to Customer No."
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(FromSalesHeader."Bill-to Customer No.")
- Source: AllObjects.txt:2936029
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE  -> IF (IncludeHeader) = True -> IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - Incoming path 2: IF (FromDocNo = '') = True -> CASE FromDocType IN (SalesDocType::Order) -> CASE  -> IF (IncludeHeader) = True -> IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - Incoming path 3: CASE 
    - Unresolved incoming values: FromSalesHeader."Bill-to Customer No."
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: AllObjects.txt:2936032
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Released
- Source: AllObjects.txt:2936040
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IncludeHeader) = True -> IF (Cust.GET(FromSalesHeader."Sell-to Customer No.")) = True -> CASE  -> IF (Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> CASE  -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Status
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR IncludeHeader
- Source: AllObjects.txt:2936044
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 2: CASE  -> CASE  -> IF (Status = Status::Released) = True -> CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - Incoming path 3: CASE  -> CASE  -> IF (Status = Status::Released) = True -> CASE 
    - Unresolved incoming values: MoveNegLines, IncludeHeader
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: AllObjects.txt:2936064
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: CASE  -> CASE  -> IF (Status = Status::Released) = True -> CASE  -> IF (MoveNegLines OR IncludeHeader) = True -> CASE 
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: CASE 
    - Unresolved incoming values: CreateToHeader
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromDocType
- Source: AllObjects.txt:2936072
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2936079
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order)
    - Unresolved incoming values: MoveNegLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesLine.FIND('-')
- Source: AllObjects.txt:2936081
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHdrExistsForFromDocLine
- Source: AllObjects.txt:2936086
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF (FromSalesLine.FIND('-')) = True
    - AsmHdrExistsForFromDocLine := FromSalesLine.AsmToOrderExists(AsmHeader) (source line 2936085)
      - Upstream AsmHeader has no tracked assignment on this path
  - Incoming path 2: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF (FromSalesLine.FIND('-')) = True
    - AsmHdrExistsForFromDocLine := FromSalesLine.AsmToOrderExists(AsmHeader) (source line 2936085)
      - Upstream AsmHeader has no tracked assignment on this path
  - Incoming path 3: IF (FromDocNo = '') = False -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF (FromSalesLine.FIND('-')) = False
    - AsmHdrExistsForFromDocLine := FromSalesLine.AsmToOrderExists(AsmHeader) (source line 2936085)
      - Upstream AsmHeader has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToProformaInvLine."Document Type"
- Source: AllObjects.txt:2936087
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyProformaInvLine(ToProformaInvHeader,ToProformaInvLine,FromSalesHeader,FromSalesLine,NextLineNo,LinesNotCopied,FALSE)
- Source: AllObjects.txt:2936096
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF (FromSalesLine.FIND('-')) = True -> IF (AsmHdrExistsForFromDocLine) = True -> CASE ToProformaInvLine."Document Type" IN (ToProformaInvLine."Document Type"::Order)
    - Unresolved incoming values: ToProformaInvHeader, ToProformaInvLine, FromSalesHeader, FromSalesLine, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = True -> IF (FromSalesLine.FIND('-')) = True -> IF (AsmHdrExistsForFromDocLine) = True -> CASE ToProformaInvLine."Document Type" unmatched
    - Unresolved incoming values: ToProformaInvHeader, ToProformaInvLine, FromSalesHeader, FromSalesLine, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> CASE FromDocType IN (SalesDocType::Order) -> IF (MoveNegLines) = False -> IF (FromSalesLine.FIND('-')) = True -> IF (AsmHdrExistsForFromDocLine) = True -> CASE ToProformaInvLine."Document Type" IN (ToProformaInvLine."Document Type"::Order)
    - Unresolved incoming values: ToProformaInvHeader, ToProformaInvLine, FromSalesHeader, FromSalesLine, NextLineNo, LinesNotCopied
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines
- Source: AllObjects.txt:2936105
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE FromDocType IN (SalesDocType::Order) -> CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 2: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines
  - Incoming path 3: CASE 
    - Unresolved incoming values: MoveNegLines
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReleaseDocument
- Source: AllObjects.txt:2936110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ReleaseDocument
  - Incoming path 2: CASE 
    - Unresolved incoming values: ReleaseDocument
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReleaseDocument
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromDocType = SalesDocType::Order) AND (NOT IncludeHeader) AND (NOT RecalculateLines)
- Source: AllObjects.txt:2936115
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (ReleaseDocument) = False
    - Unresolved incoming values: FromDocType, SalesDocType, IncludeHeader, RecalculateLines
  - Incoming path 2: CASE  -> IF (ReleaseDocument) = False
    - Unresolved incoming values: FromDocType, SalesDocType, IncludeHeader, RecalculateLines
  - Incoming path 3: CASE  -> IF (ReleaseDocument) = False
    - Unresolved incoming values: FromDocType, SalesDocType, IncludeHeader, RecalculateLines
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesHeader.Status = FromSalesHeader.Status::Released
- Source: AllObjects.txt:2936117
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (ReleaseDocument) = False -> IF ((FromDocType = SalesDocType::Order) AND (NOT IncludeHeader) AND (NOT RecalculateLines)) = True
    - Unresolved incoming values: FromSalesHeader.Status
  - Incoming path 2: CASE  -> IF (ReleaseDocument) = False -> IF ((FromDocType = SalesDocType::Order) AND (NOT IncludeHeader) AND (NOT RecalculateLines)) = True
    - Unresolved incoming values: FromSalesHeader.Status
  - Incoming path 3: CASE  -> IF (ReleaseDocument) = False -> IF ((FromDocType = SalesDocType::Order) AND (NOT IncludeHeader) AND (NOT RecalculateLines)) = True
    - Unresolved incoming values: FromSalesHeader.Status
  - 122 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2936121
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesInvExtTextToDoc

IF condition: ToSalesLine2.ISEMPTY
- Source: AllObjects.txt:2932853
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2932857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToSalesLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesInvLinesToDoc

IF condition: (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: AllObjects.txt:2932681
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2932701
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::Item
- Source: AllObjects.txt:2932703
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesInvHeader."No." <> "Document No."
- Source: AllObjects.txt:2932709
- Table field references:
  - FromSalesInvHeader -> Table 112 (Sales Invoice Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True
    - Unresolved incoming values: FromSalesInvHeader."No."
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True
    - Unresolved incoming values: FromSalesInvHeader."No."
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (Type = Type::Item) = True
    - Unresolved incoming values: FromSalesInvHeader."No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,FromSalesLineBuf,                  FromSalesLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,FALSE)
- Source: AllObjects.txt:2932727
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntryBuf, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2932731
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: AllObjects.txt:2932739
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2932732)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2932732)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntryBuf,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,FALSE) (source line 2932732)
      - Upstream ItemLedgEntryBuf has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsRecalculateAmount(                    FromSalesHeader."Currency Code",ToSalesHeader."Currency Code",                    FromSalesHeader."Prices Including VAT",ToSalesHeader."Prices Including VAT")
- Source: AllObjects.txt:2932746
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - ToSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
  - ToSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 2: IF (IsTimeForUpdate) = True -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 3: IF (IsTimeForUpdate) = False -> IF (Type = Type::Item) = True -> IF (FromSalesInvHeader."No." <> "Document No.") = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntryBuf,From…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2932764
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: FINDSET
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2932769
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FINDSET) = True -> CASE 
    - Unresolved incoming values: FINDSET
  - Incoming path 2: CASE  -> IF (FINDSET) = True -> CASE 
    - Unresolved incoming values: FINDSET
  - Incoming path 3: CASE  -> IF (FINDSET) = True -> CASE 
    - Unresolved incoming values: FINDSET
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2932773
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True
    - Unresolved incoming values: IsTimeForUpdate
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipment No." <> OldInvDocNo
- Source: AllObjects.txt:2932775
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: OldInvDocNo
  - Incoming path 2: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: OldInvDocNo
  - Incoming path 3: CASE  -> IF (FINDSET) = True -> CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: OldInvDocNo
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)
- Source: AllObjects.txt:2932780
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE 
  - Incoming path 2: CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE 
  - Incoming path 3: CASE  -> IF (FINDSET) = True -> IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type <> Type::" ") OR ("Attached to Line No." = 0)
- Source: AllObjects.txt:2932785
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: IF (IsTimeForUpdate) = True -> CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE 
    - Unresolved incoming values: Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::Item
- Source: AllObjects.txt:2932793
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - Unresolved incoming values: Type
  - Incoming path 2: CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - Unresolved incoming values: Type
  - Incoming path 3: CASE  -> IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True
    - Unresolved incoming values: Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHdrExistsForFromDocLine
- Source: AllObjects.txt:2932797
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - Incoming path 2: IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - Incoming path 3: IF ("Shipment No." <> OldInvDocNo) = True -> CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHdrExistsForFromDocLine
- Source: AllObjects.txt:2932799
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True -> IF (AsmHdrExistsForFromDocLine) = True
    - AsmHdrExistsForFromDocLine := GetAsmDataFromSalesInvLine(ToSalesHeader."Document Type") (source line 2932798)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True -> IF (AsmHdrExistsForFromDocLine) = True
    - AsmHdrExistsForFromDocLine := GetAsmDataFromSalesInvLine(ToSalesHeader."Document Type") (source line 2932798)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (("Document No." <> OldShptDocNo) AND ("Shipment Line No." > 0)) = True -> CASE  -> IF ((Type <> Type::" ") OR ("Attached to Line No." = 0)) = True -> IF (Type = Type::Item) = True -> IF (AsmHdrExistsForFromDocLine) = True
    - AsmHdrExistsForFromDocLine := GetAsmDataFromSalesInvLine(ToSalesHeader."Document Type") (source line 2932798)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    FromSalesLine2,NextLineNo,LinesNotCopied,"Return Receipt No." = '')
- Source: AllObjects.txt:2932805
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLine2, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLine2, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLine2, NextLineNo, LinesNotCopied
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND (Quantity <> 0)
- Source: AllObjects.txt:2932812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True
    - Unresolved incoming values: Type, Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)
- Source: AllObjects.txt:2932816
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True
    - Unresolved incoming values: ItemLedgEntryBuf, CopyItemTrkg, FillExactCostRevLink
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: AllObjects.txt:2932817
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (CopySalesLine(                    ToSalesHeader,ToSalesLine,FromSalesHeader,                    Fro…) = True -> IF ((Type = Type::Item) AND (Quantity <> 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntryBuf,CopyItemTrkg,FillExactCostRevLink)) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesLine

IF condition: (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: AllObjects.txt:2931678
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")
- Source: AllObjects.txt:2931683
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
  - FromSalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding", FromSalesHeader."Bill-to Customer No."
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False
    - Unresolved incoming values: SalesSetup."Invoice Rounding", FromSalesHeader."Bill-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND          (FromSalesLine."Attached to Line No." <> 0) OR          FromSalesLine."Prepayment Line" OR RoundingLineInserted
- Source: AllObjects.txt:2931688
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
  - FromSalesLine -> Table 37 (Sales Line).Attached to Line No. [Field 80, Integer]
  - FromSalesLine -> Table 37 (Sales Line).Prepayment Line [Field 123, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True
    - RoundingLineInserted := FromSalesLine."No." = CustPostingGroup."Invoice Rounding Account" (source line 2931686)
      - Upstream FromSalesLine."No." has no tracked assignment on this path
      - Upstream CustPostingGroup."Invoice Rounding Account" has no tracked assignment on this path
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line"
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True
    - RoundingLineInserted := FromSalesLine."No." = CustPostingGroup."Invoice Rounding Account" (source line 2931686)
      - Upstream FromSalesLine."No." has no tracked assignment on this path
      - Upstream CustPostingGroup."Invoice Rounding Account" has no tracked assignment on this path
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line"
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines, FromSalesLine."Attached to Line No.", FromSalesLine."Prepayment Line", RoundingLineInserted
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateLines AND NOT FromSalesLine."System-Created Entry"
- Source: AllObjects.txt:2931694
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLine."Document Type"::"Return Order",ToSalesLine."Document Type"::"Credit Memo"])
- Source: AllObjects.txt:2931702
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToSalesLine."Document Type" := ToSalesHeader."Document Type" (source line 2931699)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToSalesLine.Type
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToSalesLine."Document Type" := ToSalesHeader."Document Type" (source line 2931699)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToSalesLine.Type
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - ToSalesLine."Document Type" := ToSalesHeader."Document Type" (source line 2931699)
      - Upstream ToSalesHeader."Document Type" has no tracked assignment on this path
    - Unresolved incoming values: ToSalesLine.Type
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (FromSalesLine."Appl.-from Item Entry" <> 0) AND          NOT MoveNegLines
- Source: AllObjects.txt:2931715
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).Appl.-from Item Entry [Field 5811, Integer]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True
    - Unresolved incoming values: ExactCostRevMandatory, FromSalesLine.Type, FromSalesLine."Appl.-from Item Entry", MoveNegLines
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateAmount
- Source: AllObjects.txt:2931720
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True
    - Unresolved incoming values: RecalculateAmount
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader
- Source: AllObjects.txt:2931731
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = True -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (SalesSetup."Invoice Rounding" AND Cust.GET(FromSalesHeader."Bill-to Customer No.")) = False -> IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True
    - Unresolved incoming values: CreateToHeader
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Shipment Date" = 0D
- Source: AllObjects.txt:2931732
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Shipment Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - Incoming path 2: IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - Incoming path 3: IF (((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) AND       …) = True -> IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True
    - Unresolved incoming values: ToSalesLine."Shipment Date"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesHeader."Shipment Date" <> 0D
- Source: AllObjects.txt:2931733
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND          (ToSalesLine."Document Type" IN [ToSalesLi…) = True -> IF (ExactCostRevMandatory AND          (FromSalesLine.Type = FromSalesLine.Type::Item) AND          (Fr…) = True -> IF (RecalculateAmount) = True -> IF (NOT CreateToHeader) = True -> IF (ToSalesLine."Shipment Date" = 0D) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")
- Source: AllObjects.txt:2931740
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToSalesLine.Type
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToSalesLine.Type
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: MoveNegLines, ToSalesLine.Type
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines
- Source: AllObjects.txt:2931749
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines
  - Incoming path 2: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines
  - Incoming path 3: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader."Language Code", FromSalesHeader."Language Code", RecalculateLines
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)
- Source: AllObjects.txt:2931750
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToSalesLine
  - Incoming path 2: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToSalesLine
  - Incoming path 3: CASE  -> CASE  -> IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True
    - Unresolved incoming values: ToSalesLine
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RecalculateLines
- Source: AllObjects.txt:2931761
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 2: IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - Incoming path 3: IF (MoveNegLines AND (ToSalesLine.Type <> ToSalesLine.Type::" ")) = True -> CASE  -> IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE 
    - Unresolved incoming values: RecalculateLines
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: AllObjects.txt:2931767
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 2: IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - Incoming path 3: IF ((ToSalesHeader."Language Code" <> FromSalesHeader."Language Code") OR RecalculateLines) = True -> IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE 
    - Unresolved incoming values: CopyThisLine
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.Reserve = ToSalesLine.Reserve::Always
- Source: AllObjects.txt:2931770
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Reserve [Field 96, Option]
- Option member: Reserve::Always - resolved; allowed values: Never, Optional, Always
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE  -> IF (CopyThisLine) = True
    - Unresolved incoming values: ToSalesLine.Reserve
  - Incoming path 2: IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE  -> IF (CopyThisLine) = True
    - Unresolved incoming values: ToSalesLine.Reserve
  - Incoming path 3: IF (TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)) = True -> CASE  -> CASE  -> IF (NOT RecalculateLines) = True -> CASE  -> IF (CopyThisLine) = True
    - Unresolved incoming values: ToSalesLine.Reserve
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesReturnRcptLinesToDoc

IF condition: (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: AllObjects.txt:2933089
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2933101
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReturnRcptHeader."No." <> "Document No."
- Source: AllObjects.txt:2933103
- Table field references:
  - FromReturnRcptHeader -> Table 6660 (Return Receipt Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromReturnRcptHeader."No."
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromReturnRcptHeader."No."
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromReturnRcptHeader."No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldDocNo
- Source: AllObjects.txt:2933113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromReturnRcptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSalesLineBuf,                  FromSalesLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,TRUE)
- Source: AllObjects.txt:2933120
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2933124
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: AllObjects.txt:2933132
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933125)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933125)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2933125)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyLine
- Source: AllObjects.txt:2933139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 2: IF (IsTimeForUpdate) = True -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 3: IF (IsTimeForUpdate) = False -> IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertDocNoLine
- Source: AllObjects.txt:2933141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 2: IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 3: IF (FromReturnRcptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: InsertDocNoLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attached to Line No." = 0)
- Source: AllObjects.txt:2933145
- Table field references:
  - FromSalesLineBuf -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLineBuf -> Table 37 (Sales Line).Attached to Line No. [Field 80, Integer]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - Incoming path 2: CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - Incoming path 3: CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2933150
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)
- Source: AllObjects.txt:2933152
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 2: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 3: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2933155
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitLine
- Source: AllObjects.txt:2933156
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 2: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 3: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesShptExtTextToDoc

IF condition: ToSalesLine2.ISEMPTY
- Source: AllObjects.txt:2932631
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2932635
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine2.ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (ToSalesLine2.ISEMPTY) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopySalesShptLinesToDoc

IF condition: (ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"]) AND (gVar_SkipCopyLine)
- Source: AllObjects.txt:2932525
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesHeader."Document Type", gVar_SkipCopyLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2932537
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False
    - Unresolved incoming values: IsTimeForUpdate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesShptHeader."No." <> "Document No."
- Source: AllObjects.txt:2932539
- Table field references:
  - FromSalesShptHeader -> Table 110 (Sales Shipment Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromSalesShptHeader."No."
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True
    - Unresolved incoming values: FromSalesShptHeader."No."
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False
    - Unresolved incoming values: FromSalesShptHeader."No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document No." <> OldDocNo
- Source: AllObjects.txt:2932549
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesShptHeader."No." <> "Document No.") = True
    - Unresolved incoming values: OldDocNo
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSalesLineBuf,                  FromSalesLine,NextLineNo,CopyItemTrkg,MissingExCostRevLink,FillExactCostRevLink,TRUE)
- Source: AllObjects.txt:2932556
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True
    - Unresolved incoming values: ToSalesHeader, FromSalesHeader, ItemLedgEntry, FromSalesLineBuf, FromSalesLine, NextLineNo, CopyItemTrkg, MissingExCostRevLink (+1 more)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2932560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SplitLine
- Source: AllObjects.txt:2932568
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2932561)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 2: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = False -> IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2932561)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - Incoming path 3: IF ((ToSalesHeader."Document Type" IN [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Doc…) = True -> IF (IsTimeForUpdate) = False -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True
    - SplitLine := SplitSalesDocLinesPerItemTrkg(                     ItemLedgEntry,TempItemTrkgEntry,FromSalesLineBuf,                     FromSalesLine,NextLineNo,NextItemTrkgEntryNo,MissingExCostRevLink,TRUE) (source line 2932561)
      - Upstream ItemLedgEntry has no tracked assignment on this path
      - Upstream TempItemTrkgEntry has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyLine
- Source: AllObjects.txt:2932575
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 2: IF (IsTimeForUpdate) = True -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - Incoming path 3: IF (IsTimeForUpdate) = False -> IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True
    - Unresolved incoming values: CopyLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHdrExistsForFromDocLine
- Source: AllObjects.txt:2932579
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - Incoming path 2: IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - Incoming path 3: IF (FromSalesShptHeader."No." <> "Document No.") = True -> IF ("Document No." <> OldDocNo) = True -> IF (NOT SplitPstdSalesLinesPerILE(                  ToSalesHeader,FromSalesHeader,ItemLedgEntry,FromSal…) = True -> IF (CopyItemTrkg) = True -> IF (NOT SplitLine) = True -> IF (CopyLine) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertDocNoLine
- Source: AllObjects.txt:2932584
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 2: CASE 
    - Unresolved incoming values: InsertDocNoLine
  - Incoming path 3: CASE 
    - Unresolved incoming values: InsertDocNoLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attached to Line No." = 0)
- Source: AllObjects.txt:2932588
- Table field references:
  - FromSalesLineBuf -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLineBuf -> Table 37 (Sales Line).Attached to Line No. [Field 80, Integer]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (InsertDocNoLine) = True -> CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - Incoming path 2: CASE  -> IF (InsertDocNoLine) = True -> CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - Incoming path 3: CASE  -> IF (InsertDocNoLine) = True -> CASE 
    - Unresolved incoming values: FromSalesLineBuf.Type, FromSalesLineBuf."Attached to Line No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTimeForUpdate
- Source: AllObjects.txt:2932593
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 2: CASE  -> IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - Incoming path 3: CASE  -> IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE 
    - Unresolved incoming values: IsTimeForUpdate
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,NextLineNo,LinesNotCopied,FALSE)
- Source: AllObjects.txt:2932595
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 2: IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - Incoming path 3: IF (InsertDocNoLine) = True -> CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE 
    - Unresolved incoming values: ToSalesHeader, ToSalesLine, FromSalesHeader, FromSalesLineBuf, NextLineNo, LinesNotCopied
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyItemTrkg
- Source: AllObjects.txt:2932598
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 2: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - Incoming path 3: CASE  -> IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True
    - Unresolved incoming values: CopyItemTrkg
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitLine
- Source: AllObjects.txt:2932599
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 2: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - Incoming path 3: IF ((FromSalesLineBuf.Type <> FromSalesLineBuf.Type::" ") OR                  (FromSalesLineBuf."Attach…) = True -> CASE  -> IF (IsTimeForUpdate) = True -> CASE  -> IF (CopySalesLine(                        ToSalesHeader,ToSalesLine,FromSalesHeader,FromSalesLineBuf,Ne…) = True -> IF (CopyItemTrkg) = True
    - Unresolved incoming values: SplitLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyServContractLines

IF condition: FromDocNo = ''
- Source: AllObjects.txt:2932425
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExistingServContractLine.FINDLAST
- Source: AllObjects.txt:2932432
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True
    - Unresolved incoming values: ExistingServContractLine.FINDLAST
  - Incoming path 2: IF (FromDocNo = '') = False
    - Unresolved incoming values: ExistingServContractLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromServContractLine.FIND('-')
- Source: AllObjects.txt:2932441
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> IF (ExistingServContractLine.FINDLAST) = True
  - Incoming path 2: IF (FromDocNo = '') = False -> IF (ExistingServContractLine.FINDLAST) = True
  - Incoming path 3: IF (FromDocNo = '') = True -> IF (ExistingServContractLine.FINDLAST) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CopyTransDoc

IF condition: FromDocNo = ''
- Source: AllObjects.txt:2935663
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromDocType = TransferDocType::"Posted Transfer Receipts"
- Source: AllObjects.txt:2935669
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True
    - Unresolved incoming values: FromDocType, TransferDocType
  - Incoming path 2: IF (FromDocNo = '') = False
    - Unresolved incoming values: FromDocType, TransferDocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Transfer Type" = "Transfer Type"::"Return Loan"
- Source: AllObjects.txt:2935672
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True
  - Incoming path 2: IF (FromDocNo = '') = False -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromTrnfRcptLine.FIND('-')
- Source: AllObjects.txt:2935676
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True
  - Incoming path 2: IF (FromDocNo = '') = False -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTrnfHeader."Transfer-to Code" = ''
- Source: AllObjects.txt:2935692
- Table field references:
  - ToTrnfHeader -> Table 5740 (Transfer Header).Transfer-to Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - Incoming path 2: IF (FromDocNo = '') = False -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - Incoming path 3: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDFIRST
- Source: AllObjects.txt:2935704
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST
  - Incoming path 2: IF (FromDocNo = '') = False -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST
  - Incoming path 3: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False -> IF (ToTrnfHeader."Transfer-to Code" = '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateToHeader
- Source: AllObjects.txt:2935716
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (FromDocNo = '') = False -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (FromDocNo = '') = True -> IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CreateToHeader
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTrnfLine.FIND('-')
- Source: AllObjects.txt:2935724
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False
  - Incoming path 2: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False
  - Incoming path 3: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text002 + Text003, TRUE, "No.")
- Source: AllObjects.txt:2935727
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False -> IF (ToTrnfLine.FIND('-')) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 2: IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False -> IF (ToTrnfLine.FIND('-')) = True
    - Unresolved incoming values: Text002, Text003
  - Incoming path 3: IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = False -> IF (ToTrnfLine.FIND('-')) = True
    - Unresolved incoming values: Text002, Text003
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTrnfLine.FIND('+')
- Source: AllObjects.txt:2935733
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = True
  - Incoming path 2: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = True -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = True
  - Incoming path 3: IF (FromDocType = TransferDocType::"Posted Transfer Receipts") = True -> IF ("Transfer Type" = "Transfer Type"::"Return Loan") = True -> IF (FromTrnfRcptLine.FIND('-')) = False -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (CreateToHeader) = True
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTrnfHeader."Transfer-to Code" = ''
- Source: AllObjects.txt:2935743
- Table field references:
  - ToTrnfHeader -> Table 5740 (Transfer Header).Transfer-to Code [Field 11, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - Incoming path 3: CASE 
    - Unresolved incoming values: ToTrnfHeader."Transfer-to Code"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromTrnfRcptLine.FIND('-')
- Source: AllObjects.txt:2935785
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE 
  - Incoming path 2: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE 
  - Incoming path 3: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FIND('-')
- Source: AllObjects.txt:2935799
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE 
  - Incoming path 2: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE 
  - Incoming path 3: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToTrnfLine."Item No." <> '')
- Source: AllObjects.txt:2935801
- Table field references:
  - ToTrnfLine -> Table 5741 (Transfer Line).Item No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True
    - ToTrnfLine."Item No." := FromTrnfRcptLine."Item No." (source line 2935789)
      - Upstream FromTrnfRcptLine."Item No." has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True
    - ToTrnfLine."Item No." := FromTrnfRcptLine."Item No." (source line 2935789)
      - Upstream FromTrnfRcptLine."Item No." has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True
    - ToTrnfLine."Item No." := FromTrnfRcptLine."Item No." (source line 2935789)
      - Upstream FromTrnfRcptLine."Item No." has no tracked assignment on this path
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemRec."Item Tracking Code" = '')
- Source: AllObjects.txt:2935804
- Table field references:
  - ItemRec -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True -> IF ((ToTrnfLine."Item No." <> '')) = True
    - Unresolved incoming values: ItemRec."Item Tracking Code"
  - Incoming path 2: IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True -> IF ((ToTrnfLine."Item No." <> '')) = True
    - Unresolved incoming values: ItemRec."Item Tracking Code"
  - Incoming path 3: IF (ToTrnfHeader."Transfer-to Code" = '') = True -> CASE  -> IF (FromTrnfRcptLine.FIND('-')) = True -> CASE  -> IF (ItemLedgEntry.FIND('-')) = True -> IF ((ToTrnfLine."Item No." <> '')) = True
    - Unresolved incoming values: ItemRec."Item Tracking Code"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsChangeLocation
- Source: AllObjects.txt:2935857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.FIND('-')) = True -> IF ((ToTrnfLine."Item No." <> '')) = True -> IF ((ItemRec."Item Tracking Code" = '')) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: IsChangeLocation
  - Incoming path 2: IF (ItemLedgEntry.FIND('-')) = True -> IF ((ToTrnfLine."Item No." <> '')) = True -> IF ((ItemRec."Item Tracking Code" = '')) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: IsChangeLocation
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: IsChangeLocation
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.CreateToAsmLines

IF condition: AvailabilityCheck
- Source: AllObjects.txt:2935158
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AvailabilityCheck
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromAsmLine.FINDSET
- Source: AllObjects.txt:2935162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True
    - Unresolved incoming values: FromAsmLine.FINDSET
  - Incoming path 2: IF (AvailabilityCheck) = False
    - Unresolved incoming values: FromAsmLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityCheck
- Source: AllObjects.txt:2935169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False
    - Unresolved incoming values: AvailabilityCheck
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAssemblyLine.Type <> ToAssemblyLine.Type::" "
- Source: AllObjects.txt:2935181
- Table field references:
  - ToAssemblyLine -> Table 901 (Assembly Line).Type [Field 10, Option]
- Option member: Type:: - unverified; allowed values: [, Item, Resource]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = False
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = False
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False -> IF (AvailabilityCheck) = False
    - Unresolved incoming values: ToAssemblyLine.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAssemblyLine.Type <> ToAssemblyLine.Type::" "
- Source: AllObjects.txt:2935192
- Table field references:
  - ToAssemblyLine -> Table 901 (Assembly Line).Type [Field 10, Option]
- Option member: Type:: - unverified; allowed values: [, Item, Resource]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityCheck
- Source: AllObjects.txt:2935194
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True
    - Unresolved incoming values: AvailabilityCheck
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAssemblyLine.Type = ToAssemblyLine.Type::Item
- Source: AllObjects.txt:2935204
- Table field references:
  - ToAssemblyLine -> Table 901 (Assembly Line).Type [Field 10, Option]
- Option member: Type::Item - resolved; allowed values: [, Item, Resource]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True
    - Unresolved incoming values: ToAssemblyLine.Type
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailabilityCheck
- Source: AllObjects.txt:2935205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type = ToAssemblyLine.Type::Item) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 2: IF (AvailabilityCheck) = False -> IF (FromAsmLine.FINDSET) = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type = ToAssemblyLine.Type::Item) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 3: IF (AvailabilityCheck) = True -> IF (FromAsmLine.FINDSET) = False -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type <> ToAssemblyLine.Type::" ") = True -> IF (AvailabilityCheck) = True -> IF (ToAssemblyLine.Type = ToAssemblyLine.Type::Item) = True
    - Unresolved incoming values: AvailabilityCheck
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.DeletePurchLinesWithNegQty

IF condition: OnlyTest
- Source: AllObjects.txt:2931653
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyTest
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FIND('-')
- Source: AllObjects.txt:2931654
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyTest) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.DeleteSalesLinesWithNegQty

IF condition: OnlyTest
- Source: AllObjects.txt:2931631
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyTest
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FIND('-')
- Source: AllObjects.txt:2931632
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyTest) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.FindTrackingEntries

IF condition: FINDSET
- Source: AllObjects.txt:2935463
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GenerateAsmDataFromNonPosted

IF condition: AsmLine.FINDSET
- Source: AllObjects.txt:2935008
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GenerateAsmDataFromPosted

CASE condition: DocType
- Source: AllObjects.txt:2935021
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedAsmLine.FINDSET
- Source: AllObjects.txt:2935033
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE DocType IN (DocType::Quote)
    - Unresolved incoming values: PostedAsmLine.FINDSET
  - Incoming path 2: CASE DocType IN (DocType::Order)
    - Unresolved incoming values: PostedAsmLine.FINDSET
  - Incoming path 3: CASE DocType IN (DocType::"Blanket Order")
    - Unresolved incoming values: PostedAsmLine.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetAppliedQuantityForAsmLine

IF condition: BasicAsmOrderCopy
- Source: AllObjects.txt:2935251
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BasicAsmOrderCopy
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToSalesLine."Document Type"
- Source: AllObjects.txt:2935253
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetAsmDataFromSalesInvLine

IF condition: TempSalesInvLine.Type <> TempSalesInvLine.Type::Item
- Source: AllObjects.txt:2935050
- Table field references:
  - TempSalesInvLine -> Table 113 (Sales Invoice Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempSalesInvLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ValueEntry.FINDFIRST
- Source: AllObjects.txt:2935056
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True
    - Unresolved incoming values: ValueEntry.FINDFIRST
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False
    - Unresolved incoming values: ValueEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")
- Source: AllObjects.txt:2935058
- Table field references:
  - ValueEntry -> Table 5802 (Value Entry).Item Ledger Entry No. [Field 11, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = True
    - Unresolved incoming values: ValueEntry."Item Ledger Entry No."
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False -> IF (NOT ValueEntry.FINDFIRST) = True
    - Unresolved incoming values: ValueEntry."Item Ledger Entry No."
  - Incoming path 3: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = False
    - Unresolved incoming values: ValueEntry."Item Ledger Entry No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment"
- Source: AllObjects.txt:2935060
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Document Type [Field 79, Option]
- Option member: Document Type::Sales Shipment - resolved; allowed values: [, Sales Shipment, Sales Invoice, Sales Return Receipt, Sales Credit Memo, Purchase Receipt, Purchase Invoice, Purchase Return Shipment, Purchase Credit Memo, Transfer Shipment, Transfer Receipt, Service Shipment, Service Invoice, Service Credit Memo, Posted Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Document Type"
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Document Type"
  - Incoming path 3: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = False -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)
- Source: AllObjects.txt:2935063
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True
    - Unresolved incoming values: PostedAsmHeader
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True
    - Unresolved incoming values: PostedAsmHeader
  - Incoming path 3: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = False -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True
    - Unresolved incoming values: PostedAsmHeader
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.COUNT > 1
- Source: AllObjects.txt:2935065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True
    - Unresolved incoming values: ValueEntry.COUNT
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True
    - Unresolved incoming values: ValueEntry.COUNT
  - Incoming path 3: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = False -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True
    - Unresolved incoming values: ValueEntry.COUNT
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ValueEntry2.ISEMPTY
- Source: AllObjects.txt:2935068
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True -> IF (ValueEntry.COUNT > 1) = True
    - Unresolved incoming values: ValueEntry2.ISEMPTY
  - Incoming path 2: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = False -> IF (NOT ValueEntry.FINDFIRST) = True -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True -> IF (ValueEntry.COUNT > 1) = True
    - Unresolved incoming values: ValueEntry2.ISEMPTY
  - Incoming path 3: IF (TempSalesInvLine.Type <> TempSalesInvLine.Type::Item) = True -> IF (NOT ValueEntry.FINDFIRST) = False -> IF (NOT ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.")) = True -> IF (ItemLedgerEntry."Document Type" <> ItemLedgerEntry."Document Type"::"Sales Shipment") = True -> IF (NOT SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True -> IF (ValueEntry.COUNT > 1) = True
    - Unresolved incoming values: ValueEntry2.ISEMPTY
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetAsmOrderType

IF condition: SalesLineDocType IN [SalesLineDocType::Quote,SalesLineDocType::Order,SalesLineDocType::"Blanket Order"]
- Source: AllObjects.txt:2935109
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLineDocType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetItem

IF condition: ItemNo <> Item."No."
- Source: AllObjects.txt:2934547
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.GET(ItemNo)
- Source: AllObjects.txt:2934548
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> Item."No.") = True
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetLastToPurchLineNo

IF condition: ToPurchLine.FINDLAST
- Source: AllObjects.txt:2934360
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetLastToSalesLineNo

IF condition: ToSalesLine.FINDLAST
- Source: AllObjects.txt:2934348
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.GetQtyOfPurchILENotShipped

IF condition: NOT FINDFIRST
- Source: AllObjects.txt:2934901
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FINDSET(FALSE,FALSE)
- Source: AllObjects.txt:2934905
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
  - Incoming path 2: IF (NOT FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemLedgerEntryLocal."Entry Type" IN               [ItemLedgerEntryLocal."Entry Type"::Sale,                ItemLedgerEntryLocal."Entry Type"::Purchase]) OR              ((ItemLedgerEntryLocal."Entry Type" IN                [ItemLedgerEnt…
- Source: AllObjects.txt:2934909
- Table field references:
  - ItemLedgerEntryLocal -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
  - ItemLedgerEntryLocal -> Table 32 (Item Ledger Entry).Job No. [Field 1000, Code20]
- Option member: Entry Type::Sale - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Purchase - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Positive Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Negative Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (NOT FINDSET(FALSE,FALSE)) = True
    - Unresolved incoming values: ItemLedgerEntryLocal."Entry Type"
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (NOT FINDSET(FALSE,FALSE)) = True
    - Unresolved incoming values: ItemLedgerEntryLocal."Entry Type"
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (NOT FINDSET(FALSE,FALSE)) = False
    - Unresolved incoming values: ItemLedgerEntryLocal."Entry Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.HandleAsmAttachedToSalesLine

IF condition: NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Order"])
- Source: AllObjects.txt:2931866
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHdrExistsForFromDocLine
- Source: AllObjects.txt:2931869
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Or…) = True
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
  - Incoming path 2: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Or…) = False
    - Unresolved incoming values: AsmHdrExistsForFromDocLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Assembly Policy" = Item."Assembly Policy"::"Assemble-to-Order") AND            (Item."Replenishment System" = Item."Replenishment System"::Assembly)
- Source: AllObjects.txt:2931876
- Table field references:
  - Item -> Table 27 (Item).Assembly Policy [Field 910, Option]
  - Item -> Table 27 (Item).Replenishment System [Field 5419, Option]
- Option member: Assembly Policy::Assemble-to-Order - resolved; allowed values: Assemble-to-Stock, Assemble-to-Order
- Option member: Replenishment System::Assembly - resolved; allowed values: Purchase, Prod. Order, , Assembly
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Or…) = True -> IF (AsmHdrExistsForFromDocLine) = False
    - Unresolved incoming values: Item."Assembly Policy", Item."Replenishment System"
  - Incoming path 2: IF (NOT ("Document Type" IN ["Document Type"::Quote,"Document Type"::Order,"Document Type"::"Blanket Or…) = False -> IF (AsmHdrExistsForFromDocLine) = False
    - Unresolved incoming values: Item."Assembly Policy", Item."Replenishment System"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InitAsmCopyHandling

IF condition: ResetQuantities
- Source: AllObjects.txt:2935077
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ResetQuantities
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InitCurrency

IF condition: CurrencyCode <> ''
- Source: AllObjects.txt:2934784
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InitialToAsmHeaderCheck

IF condition: IncludeHeader
- Source: AllObjects.txt:2935098
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IncludeHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InsertOldPurchCombDocNoLine

IF condition: CopyFromInvoice
- Source: AllObjects.txt:2934456
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CopyFromInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InsertOldPurchDocNoLine

IF condition: SkipCopyFromDescription
- Source: AllObjects.txt:2934435
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipCopyFromDescription
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InsertOldSalesCombDocNoLine

IF condition: CopyFromInvoice
- Source: AllObjects.txt:2934416
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CopyFromInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InsertOldSalesDocNoLine

IF condition: SkipCopyFromDescription
- Source: AllObjects.txt:2934395
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipCopyFromDescription
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.InsertTempItemTrkgEntry

IF condition: QtyBase = 0
- Source: AllObjects.txt:2934300
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FillExactCostRevLink
- Source: AllObjects.txt:2934307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyBase = 0) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF (QtyBase = 0) = False
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.IsCopyItemTrkg

IF condition: NOT ISEMPTY
- Source: AllObjects.txt:2934281
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: AllObjects.txt:2934282
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISEMPTY
- Source: AllObjects.txt:2934288
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ISEMPTY) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: IF (NOT ISEMPTY) = True -> IF (FillExactCostRevLink) = False
    - Unresolved incoming values: ISEMPTY
  - Incoming path 3: IF (NOT ISEMPTY) = False
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: AllObjects.txt:2934289
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ISEMPTY) = True -> IF (FillExactCostRevLink) = True -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF (NOT ISEMPTY) = True -> IF (FillExactCostRevLink) = False -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 3: IF (NOT ISEMPTY) = False -> IF (NOT ISEMPTY) = True
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.IsTimeForUpdate

IF condition: CURRENTDATETIME - WindowUpdateDateTime >= 1000
- Source: AllObjects.txt:2934804
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CURRENTDATETIME, WindowUpdateDateTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.LinkJobPlanningLine

IF condition: JobPlanningLine.FINDFIRST
- Source: AllObjects.txt:2934860
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: JobPlanningLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesHeader."Document Type"
- Source: AllObjects.txt:2934864
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ProcessServContractLine

IF condition: FromServContractLine."Service Item No." <> ''
- Source: AllObjects.txt:2932473
- Table field references:
  - FromServContractLine -> Table 5964 (Service Contract Line).Service Item No. [Field 5, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromServContractLine."Service Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServItem."Customer No." <> ToServContractHeader."Customer No."
- Source: AllObjects.txt:2932475
- Table field references:
  - ServItem -> Table 5940 (Service Item).Customer No. [Field 8, Code20]
  - ToServContractHeader -> Table 5965 (Service Contract Header).Customer No. [Field 7, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractLine."Service Item No." <> '') = True
    - Unresolved incoming values: ServItem."Customer No.", ToServContractHeader."Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExistingServContractLine.FINDFIRST
- Source: AllObjects.txt:2932483
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServContractLine."Service Item No." <> '') = True -> IF (ServItem."Customer No." <> ToServContractHeader."Customer No.") = True
    - Unresolved incoming values: ExistingServContractLine.FINDFIRST
  - Incoming path 2: IF (FromServContractLine."Service Item No." <> '') = True -> IF (ServItem."Customer No." <> ToServContractHeader."Customer No.") = False
    - Unresolved incoming values: ExistingServContractLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ProcessToAsmHeader

IF condition: BasicAsmOrderCopy
- Source: AllObjects.txt:2935128
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BasicAsmOrderCopy
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Shipment Date" <> 0D
- Source: AllObjects.txt:2935133
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Shipment Date [Field 10, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (BasicAsmOrderCopy) = False
    - Unresolved incoming values: ToSalesLine."Shipment Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT AvailabilityCheck
- Source: AllObjects.txt:2935144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BasicAsmOrderCopy) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 2: IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine."Shipment Date" <> 0D) = True
    - Unresolved incoming values: AvailabilityCheck
  - Incoming path 3: IF (BasicAsmOrderCopy) = False -> IF (ToSalesLine."Shipment Date" <> 0D) = False
    - Unresolved incoming values: AvailabilityCheck
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.PurchHeaderDocType

CASE condition: DocType
- Source: AllObjects.txt:2930787
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ReCalcPurchLine

IF condition: FromPurchHeader."Currency Code" <> "Currency Code"
- Source: AllObjects.txt:2934641
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromPurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.Quantity <> 0
- Source: AllObjects.txt:2934642
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True
    - Unresolved incoming values: PurchLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchHeader."Currency Code" <> ''
- Source: AllObjects.txt:2934646
- Table field references:
  - FromPurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = True
    - Unresolved incoming values: FromPurchHeader."Currency Code"
  - Incoming path 2: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = False
    - Unresolved incoming values: FromPurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: AllObjects.txt:2934661
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = True -> IF (FromPurchHeader."Currency Code" <> '') = True
  - Incoming path 2: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = False -> IF (FromPurchHeader."Currency Code" <> '') = True
  - Incoming path 3: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = True -> IF (FromPurchHeader."Currency Code" <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.Quantity <> 0
- Source: AllObjects.txt:2934675
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = True -> IF (FromPurchHeader."Currency Code" <> '') = True -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: PurchLine.Quantity
  - Incoming path 2: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = False -> IF (FromPurchHeader."Currency Code" <> '') = True -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: PurchLine.Quantity
  - Incoming path 3: IF (FromPurchHeader."Currency Code" <> "Currency Code") = True -> IF (PurchLine.Quantity <> 0) = True -> IF (FromPurchHeader."Currency Code" <> '') = False -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: PurchLine.Quantity
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ReCalcSalesLine

IF condition: FromSalesHeader."Currency Code" <> "Currency Code"
- Source: AllObjects.txt:2934575
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromSalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.Quantity <> 0
- Source: AllObjects.txt:2934576
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True
    - Unresolved incoming values: SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesHeader."Currency Code" <> ''
- Source: AllObjects.txt:2934580
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code"
  - Incoming path 2: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = False
    - Unresolved incoming values: FromSalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: AllObjects.txt:2934595
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = True -> IF (FromSalesHeader."Currency Code" <> '') = True
  - Incoming path 2: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = False -> IF (FromSalesHeader."Currency Code" <> '') = True
  - Incoming path 3: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = True -> IF (FromSalesHeader."Currency Code" <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.Quantity <> 0
- Source: AllObjects.txt:2934609
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = True -> IF (FromSalesHeader."Currency Code" <> '') = True -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: SalesLine.Quantity
  - Incoming path 2: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = False -> IF (FromSalesHeader."Currency Code" <> '') = True -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: SalesLine.Quantity
  - Incoming path 3: IF (FromSalesHeader."Currency Code" <> "Currency Code") = True -> IF (SalesLine.Quantity <> 0) = True -> IF (FromSalesHeader."Currency Code" <> '') = False -> IF ("Currency Code" <> '') = True
    - Unresolved incoming values: SalesLine.Quantity
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.RetrieveSalesInvLine

IF condition: NOT LineCountsEqual
- Source: AllObjects.txt:2935087
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineCountsEqual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PosNo > 1
- Source: AllObjects.txt:2935090
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LineCountsEqual) = True
    - Unresolved incoming values: PosNo
  - Incoming path 2: IF (NOT LineCountsEqual) = False
    - Unresolved incoming values: PosNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SalesHeaderDocType

CASE condition: DocType
- Source: AllObjects.txt:2930767
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ServContractHeaderDocType

CASE condition: DocType
- Source: AllObjects.txt:2932459
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SetDefaultValuesToProformaInvLine

IF condition: "Document Type" = "Document Type"::"Blanket Order"
- Source: AllObjects.txt:2936382
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN            ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2936387
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::"Blanket Order") = True
  - Incoming path 2: IF ("Document Type" = "Document Type"::"Blanket Order") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader AND RecalculateLines
- Source: AllObjects.txt:2936394
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::"Blanket Order") = True -> IF ("Document Type" IN            ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - Incoming path 2: IF ("Document Type" = "Document Type"::"Blanket Order") = False -> IF ("Document Type" IN            ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - Incoming path 3: IF ("Document Type" = "Document Type"::"Blanket Order") = True -> IF ("Document Type" IN            ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SetDefaultValuesToPurchLine

IF condition: ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order
- Source: AllObjects.txt:2935367
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order"
- Source: AllObjects.txt:2935409
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Blanket Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 2: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = False
    - Unresolved incoming values: ToPurchLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Document Type" IN          [ToPurchLine."Document Type"::"Return Order",ToPurchLine."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2935415
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = True -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 2: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = False -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 3: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = True -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = False
    - Unresolved incoming values: ToPurchLine."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader
- Source: AllObjects.txt:2935424
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = True -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = True -> IF (ToPurchLine."Document Type" IN          [ToPurchLine."Document Type"::"Return Order",ToPurchLine."D…) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 2: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = False -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = True -> IF (ToPurchLine."Document Type" IN          [ToPurchLine."Document Type"::"Return Order",ToPurchLine."D…) = True
    - Unresolved incoming values: CreateToHeader
  - Incoming path 3: IF (ToPurchLine."Document Type" <> ToPurchLine."Document Type"::Order) = True -> IF (ToPurchLine."Document Type" = ToPurchLine."Document Type"::"Blanket Order") = False -> IF (ToPurchLine."Document Type" IN          [ToPurchLine."Document Type"::"Return Order",ToPurchLine."D…) = True
    - Unresolved incoming values: CreateToHeader
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SetDefaultValuesToSalesLine

IF condition: ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order
- Source: AllObjects.txt:2935297
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order"
- Source: AllObjects.txt:2935342
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Blanket Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 2: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False
    - Unresolved incoming values: ToSalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" IN          [ToSalesLine."Document Type"::"Return Order",ToSalesLine."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2935347
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 2: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 3: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = False
    - Unresolved incoming values: ToSalesLine."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CreateToHeader AND RecalculateLines
- Source: AllObjects.txt:2935354
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = True -> IF (ToSalesLine."Document Type" IN          [ToSalesLine."Document Type"::"Return Order",ToSalesLine."D…) = True
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - Incoming path 2: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = True -> IF (ToSalesLine."Document Type" IN          [ToSalesLine."Document Type"::"Return Order",ToSalesLine."D…) = True
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - Incoming path 3: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (ToSalesLine."Document Type" = ToSalesLine."Document Type"::"Blanket Order") = False -> IF (ToSalesLine."Document Type" IN          [ToSalesLine."Document Type"::"Return Order",ToSalesLine."D…) = True
    - Unresolved incoming values: CreateToHeader, RecalculateLines
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ShowMessageReapply

IF condition: SkippedLine
- Source: AllObjects.txt:2934838
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkippedLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OriginalQuantity AND ReappDone
- Source: AllObjects.txt:2934840
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SkippedLine) = True
    - Unresolved incoming values: OriginalQuantity, ReappDone
  - Incoming path 2: IF (SkippedLine) = False
    - Unresolved incoming values: OriginalQuantity, ReappDone
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Text = ''
- Source: AllObjects.txt:2934841
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SkippedLine) = True -> IF (OriginalQuantity AND ReappDone) = True
    - Text := Text029 (source line 2934839)
      - Upstream Text029 has no tracked assignment on this path
  - Incoming path 2: IF (SkippedLine) = False -> IF (OriginalQuantity AND ReappDone) = True
    - Text := '' (source line 2934837)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SomeAreFixed
- Source: AllObjects.txt:2934843
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SkippedLine) = True -> IF (OriginalQuantity AND ReappDone) = True -> IF (Text = '') = True
    - Unresolved incoming values: SomeAreFixed
  - Incoming path 2: IF (SkippedLine) = False -> IF (OriginalQuantity AND ReappDone) = True -> IF (Text = '') = True
    - Unresolved incoming values: SomeAreFixed
  - Incoming path 3: IF (SkippedLine) = True -> IF (OriginalQuantity AND ReappDone) = True -> IF (Text = '') = False
    - Unresolved incoming values: SomeAreFixed
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Text <> ''
- Source: AllObjects.txt:2934845
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SkippedLine) = True -> IF (OriginalQuantity AND ReappDone) = True -> IF (Text = '') = True -> IF (SomeAreFixed) = True
    - Unresolved incoming values: Text
  - Incoming path 2: IF (SkippedLine) = False -> IF (OriginalQuantity AND ReappDone) = True -> IF (Text = '') = True -> IF (SomeAreFixed) = True
    - Unresolved incoming values: Text
  - Incoming path 3: IF (SkippedLine) = True -> IF (OriginalQuantity AND ReappDone) = True -> IF (Text = '') = False -> IF (SomeAreFixed) = True
    - Unresolved incoming values: Text
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.Sign

IF condition: Quantity < 0
- Source: AllObjects.txt:2934828
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SplitPstdPurchLinesPerILE

IF condition: FromShptOrRcpt
- Source: AllObjects.txt:2934023
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromShptOrRcpt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine."Prod. Order No." <> '')
- Source: AllObjects.txt:2934031
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - FromPurchLine -> Table 39 (Purchase Line).Prod. Order No. [Field 5401, Code20]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine.Quantity, FromPurchLine."Prod. Order No."
  - Incoming path 2: IF (FromShptOrRcpt) = False
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine.Quantity, FromPurchLine."Prod. Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.Type = Item.Type::Service
- Source: AllObjects.txt:2934036
- Table field references:
  - Item -> Table 27 (Item).Type [Field 10, Option]
- Option member: Type::Service - resolved; allowed values: Inventory, Service
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True
    - Unresolved incoming values: Item.Type
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True
    - Unresolved incoming values: Item.Type
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False
    - Unresolved incoming values: Item.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLink OR MoveNegLines OR          NOT ExactCostRevMandatory
- Source: AllObjects.txt:2934039
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True
    - Unresolved incoming values: ItemLedgEntry, CopyItemTrkg, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True
    - Unresolved incoming values: ItemLedgEntry, CopyItemTrkg, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False -> IF (Item.Type = Item.Type::Service) = True
    - Unresolved incoming values: ItemLedgEntry, CopyItemTrkg, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine."Job No." <> ''
- Source: AllObjects.txt:2934045
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Job No. [Field 45, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: FromPurchLine."Job No."
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: FromPurchLine."Job No."
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: FromPurchLine."Job No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <= 0
- Source: AllObjects.txt:2934050
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True
    - Unresolved incoming values: Quantity
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetPurchDocType(ItemLedgEntry) IN              [FromPurchLineBuf."Document Type"::Order,FromPurchLineBuf."Document Type"::"Return Order"]
- Source: AllObjects.txt:2934052
- Table field references:
  - FromPurchLineBuf -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyRec.FIND('-')
- Source: AllObjects.txt:2934062
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [FromPurchLineBuf."Document Type"::Order,FromPurchLi…) = True
  - Incoming path 2: IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = True -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [FromPurchLineBuf."Document Type"::Order,FromPurchLi…) = True
  - Incoming path 3: IF ((FromPurchLine.Type <> FromPurchLine.Type::Item) OR (FromPurchLine.Quantity = 0) OR (FromPurchLine.…) = False -> IF (Item.Type = Item.Type::Service) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (FromPurchLine."Job No." <> '') = True -> IF (Quantity <= 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [FromPurchLineBuf."Document Type"::Order,FromPurchLi…) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyFully
- Source: AllObjects.txt:2934065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ApplyFully
  - Incoming path 2: CASE 
    - Unresolved incoming values: ApplyFully
  - Incoming path 3: CASE 
    - Unresolved incoming values: ApplyFully
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ApplyRec.FIND('-')
- Source: AllObjects.txt:2934067
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ApplyFully) = True
  - Incoming path 2: CASE  -> IF (ApplyFully) = True
  - Incoming path 3: CASE  -> IF (ApplyFully) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AskApply AND ("Item Tracking" = "Item Tracking"::None)
- Source: AllObjects.txt:2934073
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - Incoming path 3: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)
- Source: AllObjects.txt:2934074
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True
  - Incoming path 3: CASE  -> IF (ApplyFully) = True -> IF (ApplyRec.FIND('-')) = True -> CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AskApply
- Source: AllObjects.txt:2934076
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - Incoming path 2: CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - Incoming path 3: CASE  -> CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE 
    - Unresolved incoming values: AskApply
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")
- Source: AllObjects.txt:2934077
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE  -> IF (AskApply) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 2: CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE  -> IF (AskApply) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 3: CASE  -> IF (AskApply AND ("Item Tracking" = "Item Tracking"::None)) = True -> IF (NOT ("Remaining Quantity" > 0) OR ("Item Tracking" <> "Item Tracking"::None)) = True -> CASE  -> CASE  -> IF (AskApply) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Remaining Quantity" > 0) OR ApplyFully
- Source: AllObjects.txt:2934079
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE 
    - Unresolved incoming values: ApplyFully
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> CASE 
    - Unresolved incoming values: ApplyFully
  - Incoming path 3: CASE  -> CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE 
    - Unresolved incoming values: ApplyFully
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")
- Source: AllObjects.txt:2934081
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 3: CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ApplyFully
- Source: AllObjects.txt:2934082
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True
    - Unresolved incoming values: ApplyFully
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True
    - Unresolved incoming values: ApplyFully
  - Incoming path 3: IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True
    - Unresolved incoming values: ApplyFully
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine."Quantity (Base)" > 0
- Source: AllObjects.txt:2934083
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> IF (NOT ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> IF (NOT ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 3: IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> IF (NOT ApplyFully) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetPurchDocType(ItemLedgEntry) IN                [FromPurchLineBuf."Document Type"::Order,FromPurchLineBuf."Document Type"::"Return Order"]
- Source: AllObjects.txt:2934106
- Table field references:
  - FromPurchLineBuf -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ItemLedgEntry, FromPurchLineBuf."Document Type"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: AllObjects.txt:2934111
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLineBuf.Quantity <> 0
- Source: AllObjects.txt:2934115
- Table field references:
  - FromPurchLineBuf -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLineBuf.Quantity
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLineBuf.Quantity
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLineBuf.Quantity
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity" = 0
- Source: AllObjects.txt:2934121
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = False
  - Incoming path 2: CASE  -> IF (ApplyFully) = True -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = False
  - Incoming path 3: CASE  -> IF (AskApply) = True -> IF ("Remaining Quantity" < ABS(FromPurchLine."Quantity (Base)")) = True -> CASE  -> CASE  -> IF (("Remaining Quantity" > 0) OR ApplyFully) = False
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLine."Quantity (Base)" <> 0) AND FillExactCostRevLink
- Source: AllObjects.txt:2934125
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", FillExactCostRevLink
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", FillExactCostRevLink
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", FillExactCostRevLink
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SplitPstdSalesLinesPerILE

IF condition: FromShptOrRcpt
- Source: AllObjects.txt:2933216
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromShptOrRcpt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)
- Source: AllObjects.txt:2933224
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine.Quantity
  - Incoming path 2: IF (FromShptOrRcpt) = False
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLink OR MoveNegLines OR          NOT ExactCostRevMandatory
- Source: AllObjects.txt:2933226
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True
    - Unresolved incoming values: ItemLedgEntry, CopyItemTrkg, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True
    - Unresolved incoming values: ItemLedgEntry, CopyItemTrkg, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False
    - CopyItemTrkg := FALSE (source line 2933222)
    - Unresolved incoming values: ItemLedgEntry, FillExactCostRevLink, MoveNegLines, ExactCostRevMandatory
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity >= 0
- Source: AllObjects.txt:2933234
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True
    - Unresolved incoming values: Quantity
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLineBuf."Document Type"::"Return Order"]
- Source: AllObjects.txt:2933236
- Table field references:
  - FromSalesLineBuf -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipped Qty. Not Returned" < 0
- Source: AllObjects.txt:2933247
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: -"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")
- Source: AllObjects.txt:2933250
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesLine."Quantity (Base)" > 0
- Source: AllObjects.txt:2933251
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 2: IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = True -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 3: IF ((FromSalesLine.Type <> FromSalesLine.Type::Item) OR (FromSalesLine.Quantity = 0)) = False -> IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesLineBuf."Qty. per Unit of Measure" = 0
- Source: AllObjects.txt:2933255
- Table field references:
  - FromSalesLineBuf -> Table 37 (Sales Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True
    - Unresolved incoming values: FromSalesLineBuf."Qty. per Unit of Measure"
  - Incoming path 2: IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True
    - Unresolved incoming values: FromSalesLineBuf."Qty. per Unit of Measure"
  - Incoming path 3: IF (IsCopyItemTrkg(ItemLedgEntry,CopyItemTrkg,FillExactCostRevLink) OR          NOT FillExactCostRevLin…) = True -> IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True
    - Unresolved incoming values: FromSalesLineBuf."Qty. per Unit of Measure"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetSalesDocType(ItemLedgEntry) IN                [FromSalesLineBuf."Document Type"::Order,FromSalesLineBuf."Document Type"::"Return Order"]
- Source: AllObjects.txt:2933267
- Table field references:
  - FromSalesLineBuf -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True -> IF (FromSalesLineBuf."Qty. per Unit of Measure" = 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - Incoming path 2: IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True -> IF (FromSalesLineBuf."Qty. per Unit of Measure" = 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - Incoming path 3: IF (Quantity >= 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [FromSalesLineBuf."Document Type"::Order,FromSalesLi…) = True -> IF ("Shipped Qty. Not Returned" < 0) = True -> IF (-"Shipped Qty. Not Returned" < ABS(FromSalesLine."Quantity (Base)")) = True -> IF (FromSalesLine."Quantity (Base)" > 0) = True -> IF (FromSalesLineBuf."Qty. per Unit of Measure" = 0) = True
    - Unresolved incoming values: ItemLedgEntry, FromSalesLineBuf."Document Type"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: AllObjects.txt:2933272
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine."Quantity (Base)" <> 0) AND FillExactCostRevLink
- Source: AllObjects.txt:2933281
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", FillExactCostRevLink
  - Incoming path 2: CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", FillExactCostRevLink
  - Incoming path 3: CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", FillExactCostRevLink
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SplitPurchDocLinesPerItemTrkg

IF condition: FromShptOrRcpt
- Source: AllObjects.txt:2934141
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromShptOrRcpt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: AllObjects.txt:2934149
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF (FromShptOrRcpt) = False
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine."Quantity (Base)" < 0
- Source: AllObjects.txt:2934152
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False
    - Unresolved incoming values: FromPurchLine."Quantity (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf[1]."Document Type"::"Return Order"]
- Source: AllObjects.txt:2934166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, PurchLineBuf
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, PurchLineBuf
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, PurchLineBuf
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: AllObjects.txt:2934173
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: AllObjects.txt:2934180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit Memo"]
- Source: AllObjects.txt:2934185
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: -"Shipped Qty. Not Returned" < FromPurchLine."Quantity (Base)" * SignFactor
- Source: AllObjects.txt:2934186
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - Incoming path 2: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - Incoming path 3: IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor
- Source: AllObjects.txt:2934191
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - Incoming path 2: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - Incoming path 3: IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", SignFactor
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Item Tracking" = "Item Tracking"::None) AND AskApply
- Source: AllObjects.txt:2934192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True
    - Unresolved incoming values: AskApply
  - Incoming path 2: IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True
    - Unresolved incoming values: AskApply
  - Incoming path 3: IF (FromPurchLine."Quantity (Base)" < 0) = True -> IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True
    - Unresolved incoming values: AskApply
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT ApplyFully) OR ("Item Tracking" <> "Item Tracking"::None)
- Source: AllObjects.txt:2934194
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True -> IF (("Item Tracking" = "Item Tracking"::None) AND AskApply) = True
    - Unresolved incoming values: ApplyFully
  - Incoming path 2: IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True -> IF (("Item Tracking" = "Item Tracking"::None) AND AskApply) = True
    - Unresolved incoming values: ApplyFully
  - Incoming path 3: IF (GetPurchDocType(ItemLedgEntry) IN              [PurchLineBuf[1]."Document Type"::Order,PurchLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (Positive) = True -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = False -> IF ("Remaining Quantity" < FromPurchLine."Quantity (Base)" * SignFactor) = True -> IF (("Item Tracking" = "Item Tracking"::None) AND AskApply) = True
    - Unresolved incoming values: ApplyFully
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainingQtyBase <> 0
- Source: AllObjects.txt:2934201
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - RemainingQtyBase := -"Shipped Qty. Not Returned" * SignFactor (source line 2934187)
      - Upstream SignFactor has no tracked assignment on this path
  - Incoming path 2: CASE 
    - RemainingQtyBase := -"Shipped Qty. Not Returned" * SignFactor (source line 2934187)
      - Upstream SignFactor has no tracked assignment on this path
  - Incoming path 3: CASE 
    - RemainingQtyBase := -"Shipped Qty. Not Returned" * SignFactor (source line 2934187)
      - Upstream SignFactor has no tracked assignment on this path
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: AllObjects.txt:2934202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (RemainingQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: CASE  -> IF (RemainingQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: CASE  -> IF (RemainingQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsSplitItemLedgEntry(ItemLedgEntry)
- Source: AllObjects.txt:2934203
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - Incoming path 2: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - Incoming path 3: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLineBuf[i]."Qty. per Unit of Measure" = 0
- Source: AllObjects.txt:2934207
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: PurchLineBuf, i
  - Incoming path 2: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: PurchLineBuf, i
  - Incoming path 3: CASE  -> IF (RemainingQtyBase <> 0) = True -> IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: PurchLineBuf, i
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit Memo"]
- Source: AllObjects.txt:2934214
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE 
  - Incoming path 2: IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE 
  - Incoming path 3: IF (Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE 
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: AllObjects.txt:2934232
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: CASE  -> IF (PurchLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLine."Quantity (Base)" <> 0) AND Positive AND TempItemTrkgEntry.ISEMPTY
- Source: AllObjects.txt:2934238
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Document Type" IN ["Document Type"::"Purchase Return Shipment","Document Type"::"Purchase Credit M…) = True -> CASE  -> CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FromPurchLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.SplitSalesDocLinesPerItemTrkg

IF condition: FromShptOrRcpt
- Source: AllObjects.txt:2933295
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromShptOrRcpt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MoveNegLines OR NOT ExactCostRevMandatory
- Source: AllObjects.txt:2933303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
  - Incoming path 2: IF (FromShptOrRcpt) = False
    - Unresolved incoming values: MoveNegLines, ExactCostRevMandatory
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromSalesLine."Quantity (Base)" < 0
- Source: AllObjects.txt:2933306
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False
    - Unresolved incoming values: FromSalesLine."Quantity (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf[1]."Document Type"::"Return Order"]
- Source: AllObjects.txt:2933320
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, SalesLineBuf
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, SalesLineBuf
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True
    - Unresolved incoming values: ItemLedgEntry, SalesLineBuf
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: AllObjects.txt:2933327
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True
    - Unresolved incoming values: FromShptOrRcpt
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Positive
- Source: AllObjects.txt:2933334
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True
    - Unresolved incoming values: Positive
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]
- Source: AllObjects.txt:2933339
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True
  - Incoming path 2: IF (FromShptOrRcpt) = False -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True
  - Incoming path 3: IF (FromShptOrRcpt) = True -> IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Remaining Quantity" < FromSalesLine."Quantity (Base)" * SignFactor
- Source: AllObjects.txt:2933340
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - Incoming path 2: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - Incoming path 3: IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = True
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: -"Shipped Qty. Not Returned" < FromSalesLine."Quantity (Base)" * SignFactor
- Source: AllObjects.txt:2933345
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = False
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - Incoming path 2: IF (MoveNegLines OR NOT ExactCostRevMandatory) = True -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = False
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - Incoming path 3: IF (MoveNegLines OR NOT ExactCostRevMandatory) = False -> IF (FromSalesLine."Quantity (Base)" < 0) = True -> IF (GetSalesDocType(ItemLedgEntry) IN              [SalesLineBuf[1]."Document Type"::Order,SalesLineBuf…) = True -> IF (NOT FromShptOrRcpt) = True -> IF (NOT Positive) = True -> IF ("Document Type" IN ["Document Type"::"Sales Return Receipt","Document Type"::"Sales Credit Memo"]) = False
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", SignFactor
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReversibleQtyBase <> 0
- Source: AllObjects.txt:2933350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - ReversibleQtyBase := "Remaining Quantity" * SignFactor (source line 2933341)
      - Upstream SignFactor has no tracked assignment on this path
  - Incoming path 2: CASE 
    - ReversibleQtyBase := "Remaining Quantity" * SignFactor (source line 2933341)
      - Upstream SignFactor has no tracked assignment on this path
  - Incoming path 3: CASE 
    - ReversibleQtyBase := "Remaining Quantity" * SignFactor (source line 2933341)
      - Upstream SignFactor has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Positive
- Source: AllObjects.txt:2933351
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ReversibleQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: CASE  -> IF (ReversibleQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: CASE  -> IF (ReversibleQtyBase <> 0) = True
    - Unresolved incoming values: Positive
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsSplitItemLedgEntry(ItemLedgEntry)
- Source: AllObjects.txt:2933352
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - Incoming path 2: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - Incoming path 3: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True
    - Unresolved incoming values: ItemLedgEntry
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineBuf[i]."Qty. per Unit of Measure" = 0
- Source: AllObjects.txt:2933356
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: SalesLineBuf, i
  - Incoming path 2: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: SalesLineBuf, i
  - Incoming path 3: CASE  -> IF (ReversibleQtyBase <> 0) = True -> IF (NOT Positive) = True -> IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE 
    - Unresolved incoming values: SalesLineBuf, i
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: AllObjects.txt:2933376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: IF (IsSplitItemLedgEntry(ItemLedgEntry)) = True -> CASE  -> CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: FromShptOrRcpt
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine."Quantity (Base)" <> 0) AND NOT Positive AND TempItemTrkgEntry.ISEMPTY
- Source: AllObjects.txt:2933383
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - Incoming path 2: CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - Incoming path 3: CASE  -> IF (SalesLineBuf[i]."Qty. per Unit of Measure" = 0) = True -> CASE  -> CASE  -> IF (NOT FromShptOrRcpt) = True -> CASE 
    - Unresolved incoming values: FromSalesLine."Quantity (Base)", Positive, TempItemTrkgEntry.ISEMPTY
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.TransfldsFromSalesToPurchLine

IF condition: (Type = Type::Item) AND ("No." <> '')
- Source: AllObjects.txt:2931606
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine."Document Type" = FromSalesLine."Document Type"::"Return Order") AND            ("Document Type" = "Document Type"::"Return Order")
- Source: AllObjects.txt:2931610
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Type = Type::Item) AND ("No." <> '')) = True
    - Unresolved incoming values: FromSalesLine."Document Type"
  - Incoming path 2: IF ((Type = Type::Item) AND ("No." <> '')) = False
    - Unresolved incoming values: FromSalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdAllLineDim

IF condition: TransferLine.FIND('-')
- Source: AllObjects.txt:2935932
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferLine."Dimension Set ID" <> NewDimSetID
- Source: AllObjects.txt:2935935
- Table field references:
  - TransferLine -> Table 5741 (Transfer Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransferLine.FIND('-')) = True
    - Unresolved incoming values: TransferLine."Dimension Set ID", NewDimSetID
  - Incoming path 2: IF (TransferLine.FIND('-')) = False
    - Unresolved incoming values: TransferLine."Dimension Set ID", NewDimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateProformaInvLine

IF condition: RecalculateLines AND NOT FromSalesLine."System-Created Entry"
- Source: AllObjects.txt:2936265
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')
- Source: AllObjects.txt:2936269
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account"
- Source: AllObjects.txt:2936270
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Type [Field 5, Option]
- Option member: Type::G/L Account - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True
    - Unresolved incoming values: ToProformaInvLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc."No." <> FromSalesLine."No."
- Source: AllObjects.txt:2936272
- Table field references:
  - GLAcc -> Table 15 (G/L Account).No. [Field 1, Code20]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True
    - Unresolved incoming values: GLAcc."No.", FromSalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: AllObjects.txt:2936275
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True
    - CopyThisLine := GLAcc."Direct Posting" (source line 2936274)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False
    - CopyThisLine := GLAcc."Direct Posting" (source line 2936274)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])
- Source: AllObjects.txt:2936285
- Table field references:
  - FromSalesLine.Type IN: unresolved (field_not_found)
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Type::Resource - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSalesHeader."Prices Including VAT" <> ToProformaInvHeader."Prices Including VAT")
- Source: AllObjects.txt:2936286
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - ToProformaInvHeader -> Table 50003 (Proforma Inv. Header).Currency Code [Field 32, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
  - ToProformaInvHeader -> Table 50003 (Proforma Inv. Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToProformaInvHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToProformaInvHeader."Prices Including VAT"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToProformaInvHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToProformaInvHeader."Prices Including VAT"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToProformaInvHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToProformaInvHeader."Prices Including VAT"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvLine.Quantity <> 0
- Source: AllObjects.txt:2936295
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True
    - Unresolved incoming values: ToProformaInvLine.Quantity
  - Incoming path 2: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True
    - Unresolved incoming values: ToProformaInvLine.Quantity
  - Incoming path 3: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True
    - Unresolved incoming values: ToProformaInvLine.Quantity
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToProformaInvLine."Document Type" = ToProformaInvLine."Document Type"::Order) AND              (FromSalesLine."Purchasing Code" <> '')
- Source: AllObjects.txt:2936299
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Document Type [Field 1, Option]
  - FromSalesLine -> Table 37 (Sales Line).Purchasing Code [Field 5711, Code10]
- Option member: Document Type::Order - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True
    - Unresolved incoming values: ToProformaInvLine."Document Type", FromSalesLine."Purchasing Code"
  - Incoming path 2: IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True
    - Unresolved incoming values: ToProformaInvLine."Document Type", FromSalesLine."Purchasing Code"
  - Incoming path 3: IF (ToProformaInvLine.Type = ToProformaInvLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True
    - Unresolved incoming values: ToProformaInvLine."Document Type", FromSalesLine."Purchasing Code"
  - 22 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine.Type = FromSalesLine.Type::" ") AND (FromSalesLine."No." <> '')
- Source: AllObjects.txt:2936304
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True -> IF ((ToProformaInvLine."Document Type" = ToProformaInvLine."Document Type"::Order) AND              (Fr…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - Incoming path 2: IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True -> IF ((ToProformaInvLine."Document Type" = ToProformaInvLine."Document Type"::Order) AND              (Fr…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - Incoming path 3: IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToProformaInvHeader."Currency Code") OR                (FromSal…) = True -> IF (ToProformaInvLine.Quantity <> 0) = True -> IF ((ToProformaInvLine."Document Type" = ToProformaInvLine."Document Type"::Order) AND              (Fr…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - 48 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order
- Source: AllObjects.txt:2936308
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False
    - Unresolved incoming values: ToProformaInvLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)
- Source: AllObjects.txt:2936312
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Appl.-from Item Entry [Field 5811, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True
    - Unresolved incoming values: RecalculateAmount, FromSalesLine."Appl.-from Item Entry"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = False
    - Unresolved incoming values: RecalculateAmount, FromSalesLine."Appl.-from Item Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')
- Source: AllObjects.txt:2936313
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Type [Field 5, Option]
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).No. [Field 6, Code20]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True
    - Unresolved incoming values: ToProformaInvLine.Type, ToProformaInvLine."No."
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True
    - Unresolved incoming values: ToProformaInvLine.Type, ToProformaInvLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting Group")
- Source: AllObjects.txt:2936320
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).VAT Bus. Posting Group [Field 89, Code10]
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).VAT Prod. Posting Group [Field 90, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True
    - Unresolved incoming values: ToProformaInvLine."VAT Bus. Posting Group", ToProformaInvLine."VAT Prod. Posting Group"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True
    - Unresolved incoming values: ToProformaInvLine."VAT Bus. Posting Group", ToProformaInvLine."VAT Prod. Posting Group"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = False
    - Unresolved incoming values: ToProformaInvLine."VAT Bus. Posting Group", ToProformaInvLine."VAT Prod. Posting Group"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToProformaInvLine.Type = ToProformaInvLine.Type::Item) AND (ToProformaInvLine."No." <> '')
- Source: AllObjects.txt:2936324
- Table field references:
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).Type [Field 5, Option]
  - ToProformaInvLine -> Table 50004 (Proforma Inv. Line).No. [Field 6, Code20]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True
    - Unresolved incoming values: ToProformaInvLine.Type, ToProformaInvLine."No."
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True
    - Unresolved incoming values: ToProformaInvLine.Type, ToProformaInvLine."No."
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True
    - Unresolved incoming values: ToProformaInvLine.Type, ToProformaInvLine."No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Costing Method" = Item."Costing Method"::Standard)
- Source: AllObjects.txt:2936326
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True -> IF ((ToProformaInvLine.Type = ToProformaInvLine.Type::Item) AND (ToProformaInvLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True -> IF ((ToProformaInvLine.Type = ToProformaInvLine.Type::Item) AND (ToProformaInvLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToProformaInvLine."Document Type" <> ToProformaInvLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToProformaInvLine.Type <> ToProformaInvLine.Type::" ") AND (ToProformaInvLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToProformaInvLine."VAT Bus. Posting Group",ToProformaInvLine."VAT Prod. Posting…) = True -> IF ((ToProformaInvLine.Type = ToProformaInvLine.Type::Item) AND (ToProformaInvLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdatePurchLine

IF condition: RecalculateLines AND NOT FromPurchLine."System-Created Entry"
- Source: AllObjects.txt:2931993
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecalculateLines, FromPurchLine."System-Created Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')
- Source: AllObjects.txt:2931997
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.Type = ToPurchLine.Type::"G/L Account"
- Source: AllObjects.txt:2931998
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::G/L Account - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True
    - Unresolved incoming values: ToPurchLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc."No." <> FromPurchLine."No."
- Source: AllObjects.txt:2932000
- Table field references:
  - GLAcc -> Table 15 (G/L Account).No. [Field 1, Code20]
  - FromPurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True
    - Unresolved incoming values: GLAcc."No.", FromPurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: AllObjects.txt:2932003
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True
    - CopyThisLine := GLAcc."Direct Posting" (source line 2932002)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
  - Incoming path 2: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = False
    - CopyThisLine := GLAcc."Direct Posting" (source line 2932002)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine.Type <> FromPurchLine.Type::Item
- Source: AllObjects.txt:2932012
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromPurchLine.Type
  - Incoming path 2: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = False -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromPurchLine.Type
  - Incoming path 3: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = False
    - Unresolved incoming values: FromPurchLine.Type
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.Quantity <> 0
- Source: AllObjects.txt:2932016
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Quantity
  - Incoming path 2: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = False -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Quantity
  - Incoming path 3: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = True -> IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = False -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True
    - Unresolved incoming values: ToPurchLine.Quantity
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToPurchLine."Document Type" = ToPurchLine."Document Type"::Order) AND              (FromPurchLine."Purchasing Code" <> '') AND NOT FromPurchLine."Drop Shipment" AND              NOT FromPurchLine."Special Order"
- Source: AllObjects.txt:2932019
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - FromPurchLine -> Table 39 (Purchase Line).Purchasing Code [Field 5711, Code10]
  - FromPurchLine -> Table 39 (Purchase Line).Drop Shipment [Field 73, Boolean]
  - FromPurchLine -> Table 39 (Purchase Line).Special Order [Field 5713, Boolean]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True
    - Unresolved incoming values: ToPurchLine."Document Type", FromPurchLine."Purchasing Code", FromPurchLine."Drop Shipment", FromPurchLine."Special Order"
  - Incoming path 2: IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = False -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True
    - Unresolved incoming values: ToPurchLine."Document Type", FromPurchLine."Purchasing Code", FromPurchLine."Drop Shipment", FromPurchLine."Special Order"
  - Incoming path 3: IF ((FromPurchLine.Type <> 0) AND (FromPurchLine."No." <> '')) = True -> IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = False -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True
    - Unresolved incoming values: ToPurchLine."Document Type", FromPurchLine."Purchasing Code", FromPurchLine."Drop Shipment", FromPurchLine."Special Order"
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromPurchLine.Type = FromPurchLine.Type::" ") AND (FromPurchLine."No." <> '')
- Source: AllObjects.txt:2932025
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - FromPurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Option member: Type:: - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True -> IF ((ToPurchLine."Document Type" = ToPurchLine."Document Type"::Order) AND              (FromPurchLine.…) = True
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine."No."
  - Incoming path 2: IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = False -> IF (CopyThisLine) = True -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True -> IF ((ToPurchLine."Document Type" = ToPurchLine."Document Type"::Order) AND              (FromPurchLine.…) = True
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine."No."
  - Incoming path 3: IF (ToPurchLine.Type = ToPurchLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromPurchLine."No.") = True -> IF (CopyThisLine) = False -> IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> IF (ToPurchLine.Quantity <> 0) = True -> IF ((ToPurchLine."Document Type" = ToPurchLine."Document Type"::Order) AND              (FromPurchLine.…) = True
    - Unresolved incoming values: FromPurchLine.Type, FromPurchLine."No."
  - 28 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromPurchLine."Drop Shipment" OR FromPurchLine."Special Order"
- Source: AllObjects.txt:2932029
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Drop Shipment [Field 73, Boolean]
  - FromPurchLine -> Table 39 (Purchase Line).Special Order [Field 5713, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False
    - Unresolved incoming values: FromPurchLine."Drop Shipment", FromPurchLine."Special Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup.GET(ToPurchLine."VAT Bus. Posting Group",ToPurchLine."VAT Prod. Posting Group")
- Source: AllObjects.txt:2932033
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).VAT Bus. Posting Group [Field 89, Code10]
  - ToPurchLine -> Table 39 (Purchase Line).VAT Prod. Posting Group [Field 90, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (FromPurchLine."Drop Shipment" OR FromPurchLine."Special Order") = True
    - Unresolved incoming values: ToPurchLine."VAT Bus. Posting Group", ToPurchLine."VAT Prod. Posting Group"
  - Incoming path 2: IF (RecalculateLines AND NOT FromPurchLine."System-Created Entry") = False -> IF (FromPurchLine."Drop Shipment" OR FromPurchLine."Special Order") = False
    - Unresolved incoming values: ToPurchLine."VAT Bus. Posting Group", ToPurchLine."VAT Prod. Posting Group"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateRevPurchLineAmount

IF condition: (OrgQtyBase = 0) OR (PurchLine.Quantity = 0)
- Source: AllObjects.txt:2934746
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OrgQtyBase, PurchLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateRevSalesLineAmount

IF condition: (OrgQtyBase = 0) OR (SalesLine.Quantity = 0)
- Source: AllObjects.txt:2934706
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OrgQtyBase, SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateSalesLine

IF condition: RecalculateLines AND NOT FromSalesLine."System-Created Entry"
- Source: AllObjects.txt:2931782
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).System-Created Entry [Field 101, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecalculateLines, FromSalesLine."System-Created Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')
- Source: AllObjects.txt:2931786
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.Type = ToSalesLine.Type::"G/L Account"
- Source: AllObjects.txt:2931787
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::G/L Account - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True
    - Unresolved incoming values: ToSalesLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc."No." <> FromSalesLine."No."
- Source: AllObjects.txt:2931789
- Table field references:
  - GLAcc -> Table 15 (G/L Account).No. [Field 1, Code20]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True
    - Unresolved incoming values: GLAcc."No.", FromSalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CopyThisLine
- Source: AllObjects.txt:2931792
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True
    - CopyThisLine := GLAcc."Direct Posting" (source line 2931791)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False
    - CopyThisLine := GLAcc."Direct Posting" (source line 2931791)
      - Upstream GLAcc."Direct Posting" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])
- Source: AllObjects.txt:2931802
- Table field references:
  - FromSalesLine.Type IN: unresolved (field_not_found)
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Type::Resource - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False
    - Unresolved incoming values: FromSalesLine.Type IN, FromSalesLine.Type
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHeader."Prices Including VAT" <> ToSalesHeader."Prices Including VAT")
- Source: AllObjects.txt:2931803
- Table field references:
  - FromSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - ToSalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
  - FromSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
  - ToSalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = True -> IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True
    - Unresolved incoming values: FromSalesHeader."Currency Code", ToSalesHeader."Currency Code", FromSalesHeader."Prices Including VAT", ToSalesHeader."Prices Including VAT"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.Quantity <> 0
- Source: AllObjects.txt:2931812
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True
    - Unresolved incoming values: ToSalesLine.Quantity
  - Incoming path 2: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True
    - Unresolved incoming values: ToSalesLine.Quantity
  - Incoming path 3: IF ((FromSalesLine.Type <> 0) AND (FromSalesLine."No." <> '')) = True -> IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True
    - Unresolved incoming values: ToSalesLine.Quantity
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) AND              (FromSalesLine."Purchasing Code" <> '')
- Source: AllObjects.txt:2931816
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - FromSalesLine -> Table 37 (Sales Line).Purchasing Code [Field 5711, Code10]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True
    - Unresolved incoming values: ToSalesLine."Document Type", FromSalesLine."Purchasing Code"
  - Incoming path 2: IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True
    - Unresolved incoming values: ToSalesLine."Document Type", FromSalesLine."Purchasing Code"
  - Incoming path 3: IF (ToSalesLine.Type = ToSalesLine.Type::"G/L Account") = True -> IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True
    - Unresolved incoming values: ToSalesLine."Document Type", FromSalesLine."Purchasing Code"
  - 22 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromSalesLine.Type = FromSalesLine.Type::" ") AND (FromSalesLine."No." <> '')
- Source: AllObjects.txt:2931821
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - FromSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True -> IF ((ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) AND              (FromSalesLine.…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - Incoming path 2: IF (GLAcc."No." <> FromSalesLine."No.") = False -> IF (CopyThisLine) = True -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True -> IF ((ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) AND              (FromSalesLine.…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - Incoming path 3: IF (GLAcc."No." <> FromSalesLine."No.") = True -> IF (CopyThisLine) = False -> IF (NOT (FromSalesLine.Type IN [FromSalesLine.Type::Item,FromSalesLine.Type::Resource])) = True -> IF ((FromSalesHeader."Currency Code" <> ToSalesHeader."Currency Code") OR                (FromSalesHead…) = True -> IF (ToSalesLine.Quantity <> 0) = True -> IF ((ToSalesLine."Document Type" = ToSalesLine."Document Type"::Order) AND              (FromSalesLine.…) = True
    - Unresolved incoming values: FromSalesLine.Type, FromSalesLine."No."
  - 48 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order
- Source: AllObjects.txt:2931825
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False
    - Unresolved incoming values: ToSalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)
- Source: AllObjects.txt:2931829
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Appl.-from Item Entry [Field 5811, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True
    - Unresolved incoming values: RecalculateAmount, FromSalesLine."Appl.-from Item Entry"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False
    - Unresolved incoming values: RecalculateAmount, FromSalesLine."Appl.-from Item Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')
- Source: AllObjects.txt:2931830
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - ToSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine."No."
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")
- Source: AllObjects.txt:2931837
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).VAT Bus. Posting Group [Field 89, Code10]
  - ToSalesLine -> Table 37 (Sales Line).VAT Prod. Posting Group [Field 90, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True
    - Unresolved incoming values: ToSalesLine."VAT Bus. Posting Group", ToSalesLine."VAT Prod. Posting Group"
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True
    - Unresolved incoming values: ToSalesLine."VAT Bus. Posting Group", ToSalesLine."VAT Prod. Posting Group"
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False
    - Unresolved incoming values: ToSalesLine."VAT Bus. Posting Group", ToSalesLine."VAT Prod. Posting Group"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')
- Source: AllObjects.txt:2931841
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - ToSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine."No."
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine."No."
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine."No."
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment
- Source: AllObjects.txt:2931843
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
  - ToSalesLine.IsShipment: unresolved (field_not_found)
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method", ToSalesLine.IsShipment
  - Incoming path 2: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method", ToSalesLine.IsShipment
  - Incoming path 3: IF (RecalculateLines AND NOT FromSalesLine."System-Created Entry") = False -> IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True
    - Unresolved incoming values: Item."Costing Method", ToSalesLine.IsShipment
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.Reserve = Item.Reserve::Optional
- Source: AllObjects.txt:2931846
- Table field references:
  - Item -> Table 27 (Item).Reserve [Field 100, Option]
- Option member: Reserve::Optional - resolved; allowed values: Never, Optional, Always
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True
    - Unresolved incoming values: Item.Reserve
  - Incoming path 2: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = False -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True
    - Unresolved incoming values: Item.Reserve
  - Incoming path 3: IF (ToSalesLine."Document Type" <> ToSalesLine."Document Type"::Order) = True -> IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True
    - Unresolved incoming values: Item.Reserve
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.Reserve = ToSalesLine.Reserve::Always
- Source: AllObjects.txt:2931850
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Reserve [Field 96, Option]
- Option member: Reserve::Always - resolved; allowed values: Never, Optional, Always
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True
    - ToSalesLine.Reserve := ToSalesHeader.Reserve (source line 2931847)
      - Upstream ToSalesHeader.Reserve has no tracked assignment on this path
  - Incoming path 2: IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True
    - ToSalesLine.Reserve := ToSalesHeader.Reserve (source line 2931847)
      - Upstream ToSalesHeader.Reserve has no tracked assignment on this path
  - Incoming path 3: IF (RecalculateAmount AND (FromSalesLine."Appl.-from Item Entry" = 0)) = True -> IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True
    - ToSalesLine.Reserve := ToSalesHeader.Reserve (source line 2931847)
      - Upstream ToSalesHeader.Reserve has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesHeader."Shipment Date" <> 0D
- Source: AllObjects.txt:2931851
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True -> IF (ToSalesLine.Reserve = ToSalesLine.Reserve::Always) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = True -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True -> IF (ToSalesLine.Reserve = ToSalesLine.Reserve::Always) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::" ") AND (ToSalesLine."No." <> '')) = False -> IF (VATPostingSetup.GET(ToSalesLine."VAT Bus. Posting Group",ToSalesLine."VAT Prod. Posting Group")) = True -> IF ((ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine."No." <> '')) = True -> IF ((Item."Costing Method" = Item."Costing Method"::Standard) AND NOT ToSalesLine.IsShipment) = True -> IF (Item.Reserve = Item.Reserve::Optional) = True -> IF (ToSalesLine.Reserve = ToSalesLine.Reserve::Always) = True
    - Unresolved incoming values: ToSalesHeader."Shipment Date"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.ValidateShrtcutDimCode

IF condition: OldDimSetID <> ToTrnfHeader."Dimension Set ID"
- Source: AllObjects.txt:2935906
- Table field references:
  - ToTrnfHeader -> Table 5740 (Transfer Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldDimSetID, ToTrnfHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldDimSetID <> ToTrnfHeader."Dimension Set ID"
- Source: AllObjects.txt:2935915
- Table field references:
  - ToTrnfHeader -> Table 5740 (Transfer Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldDimSetID <> ToTrnfHeader."Dimension Set ID") = True
    - Unresolved incoming values: OldDimSetID, ToTrnfHeader."Dimension Set ID"
  - Incoming path 2: IF (OldDimSetID <> ToTrnfHeader."Dimension Set ID") = False
    - Unresolved incoming values: OldDimSetID, ToTrnfHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.WarnPurchInvoicePmtDisc

IF condition: HideDialog
- Source: AllObjects.txt:2932156
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Type"::"Return Order",ToPurchHeader."Document Type"::"Credit Memo"])
- Source: AllObjects.txt:2932159
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: IncludeHeader, ToPurchHeader."Document Type"
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: IncludeHeader, ToPurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.FINDFIRST
- Source: AllObjects.txt:2932166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = '')
- Source: AllObjects.txt:2932167
- Table field references:
  - VendLedgEntry.Pmt. Disc. Rcd.(LCY) Journal Batch Name: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Type"::Invoice,ToPurchHeader."Document Type"::Order,            ToPurchHeader."Document Type"::Quote,ToPurchHeader."Document Type"::"Blanket Or…
- Source: AllObjects.txt:2932174
- Table field references:
  - ToPurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Blanket Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True
    - Unresolved incoming values: IncludeHeader, ToPurchHeader."Document Type", FromDocType
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True
    - Unresolved incoming values: IncludeHeader, ToPurchHeader."Document Type", FromDocType
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = False
    - Unresolved incoming values: IncludeHeader, ToPurchHeader."Document Type", FromDocType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.FINDFIRST
- Source: AllObjects.txt:2932183
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True
    - Unresolved incoming values: VendLedgEntry.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = '')
- Source: AllObjects.txt:2932184
- Table field references:
  - VendLedgEntry.Pmt. Disc. Rcd.(LCY) Journal Batch Name: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True -> IF ((VendLedgEntry."Pmt. Disc. Rcd.(LCY)" <> 0) AND              (VendLedgEntry."Journal Batch Name" = …) = False -> IF (IncludeHeader AND          (ToPurchHeader."Document Type" IN           [ToPurchHeader."Document Typ…) = True -> IF (VendLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: VendLedgEntry."Pmt. Disc. Rcd.(LCY)", VendLedgEntry."Journal Batch Name"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.WarnSalesInvoicePmtDisc

IF condition: HideDialog
- Source: AllObjects.txt:2932116
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Type"::"Return Order",ToSalesHeader."Document Type"::"Credit Memo"])
- Source: AllObjects.txt:2932119
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True
    - Unresolved incoming values: IncludeHeader, ToSalesHeader."Document Type"
  - Incoming path 2: IF (HideDialog) = False
    - Unresolved incoming values: IncludeHeader, ToSalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.FINDFIRST
- Source: AllObjects.txt:2932126
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" = '')
- Source: AllObjects.txt:2932127
- Table field references:
  - CustLedgEntry.Pmt. Disc. Given (LCY) Journal Batch Name: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CustLedgEntry."Pmt. Disc. Given (LCY)", CustLedgEntry."Journal Batch Name"
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CustLedgEntry."Pmt. Disc. Given (LCY)", CustLedgEntry."Journal Batch Name"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Type"::Invoice,ToSalesHeader."Document Type"::Order,            ToSalesHeader."Document Type"::Quote,ToSalesHeader."Document Type"::"Blanket Or…
- Source: AllObjects.txt:2932134
- Table field references:
  - ToSalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Quote - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Blanket Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True
    - Unresolved incoming values: IncludeHeader, ToSalesHeader."Document Type", FromDocType
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True
    - Unresolved incoming values: IncludeHeader, ToSalesHeader."Document Type", FromDocType
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = False
    - Unresolved incoming values: IncludeHeader, ToSalesHeader."Document Type", FromDocType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.FINDFIRST
- Source: AllObjects.txt:2932143
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True
    - Unresolved incoming values: CustLedgEntry.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" = '')
- Source: AllObjects.txt:2932144
- Table field references:
  - CustLedgEntry.Pmt. Disc. Given (LCY) Journal Batch Name: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CustLedgEntry."Pmt. Disc. Given (LCY)", CustLedgEntry."Journal Batch Name"
  - Incoming path 2: IF (HideDialog) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CustLedgEntry."Pmt. Disc. Given (LCY)", CustLedgEntry."Journal Batch Name"
  - Incoming path 3: IF (HideDialog) = True -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True -> IF ((CustLedgEntry."Pmt. Disc. Given (LCY)" <> 0) AND              (CustLedgEntry."Journal Batch Name" …) = False -> IF (IncludeHeader AND          (ToSalesHeader."Document Type" IN           [ToSalesHeader."Document Typ…) = True -> IF (CustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: CustLedgEntry."Pmt. Disc. Given (LCY)", CustLedgEntry."Journal Batch Name"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.SalesLineCheck

IF condition: SalesLineShowWarning(SalesLine,Recalculate)
- Source: AllObjects.txt:2787607
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine, Recalculate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Rollback
- Source: AllObjects.txt:2787610
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineShowWarning(SalesLine,Recalculate)) = True
    - Rollback := ShowAndHandleAvailabilityPage (source line 2787608)
      - Upstream ShowAndHandleAvailabilityPage has no tracked assignment on this path
  - Incoming path 2: IF (SalesLineShowWarning(SalesLine,Recalculate)) = False
    - Unresolved incoming values: Rollback
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLink.SalesLineCheckAvailShowWarning(SalesLine,TempAsmHeader,TempAsmLine)
- Source: AllObjects.txt:2787611
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineShowWarning(SalesLine,Recalculate)) = True -> IF (NOT Rollback) = True
    - Unresolved incoming values: SalesLine, TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (SalesLineShowWarning(SalesLine,Recalculate)) = False -> IF (NOT Rollback) = True
    - Unresolved incoming values: SalesLine, TempAsmHeader, TempAsmLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.TransferLineCheck

IF condition: TransferLineShowWarning(TransLine)
- Source: AllObjects.txt:2787617
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TransLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 312.SalesHeaderCheck

IF condition: NOT GUIALLOWED
- Source: AllObjects.txt:2788123
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustCheckCreditLimit.SalesHeaderShowWarning(SalesHeader)
- Source: AllObjects.txt:2788126
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED) = True
    - Unresolved incoming values: SalesHeader
  - Incoming path 2: IF (NOT GUIALLOWED) = False
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 905.ShowAvailability

IF condition: NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warning" AND NOT ShowPageEvenIfEnoughComponentsAvailable) OR          NOT GetWarningMode
- Source: AllObjects.txt:2830616
- Table field references:
  - AssemblySetup -> Table 905 (Assembly Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED, AssemblySetup."Stockout Warning", ShowPageEvenIfEnoughComponentsAvailable, GetWarningMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowPageEvenIfEnoughComponentsAvailable OR QtyAvailTooLow
- Source: AllObjects.txt:2830631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warnin…) = True
    - QtyAvailTooLow := QtyAvailToMake < TmpAssemblyHeader."Remaining Quantity" (source line 2830629)
      - Upstream QtyAvailToMake has no tracked assignment on this path
      - Upstream TmpAssemblyHeader."Remaining Quantity" has no tracked assignment on this path
    - Unresolved incoming values: ShowPageEvenIfEnoughComponentsAvailable
  - Incoming path 2: IF (NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warnin…) = False
    - QtyAvailTooLow := QtyAvailToMake < TmpAssemblyHeader."Remaining Quantity" (source line 2830629)
      - Upstream QtyAvailToMake has no tracked assignment on this path
      - Upstream TmpAssemblyHeader."Remaining Quantity" has no tracked assignment on this path
    - Unresolved incoming values: ShowPageEvenIfEnoughComponentsAvailable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 111.AsmToShipmentExists

IF condition: NOT PostedAssembleToOrderLink.AsmExistsForPostedShipmentLine(Rec)
- Source: AllObjects.txt:40888
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: AllObjects.txt:19610
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 900.ShowDueDateBeforeWorkDateMsg

IF condition: TempAssemblyLine.FINDSET
- Source: AllObjects.txt:95508
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempAssemblyLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.ATOCopyCheckAvailShowWarning

IF condition: SalesLine."Qty. to Assemble to Order" = 0
- Source: AllObjects.txt:97825
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Qty. to Assemble to Order [Field 900, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Qty. to Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesSetup."Stockout Warning"
- Source: AllObjects.txt:97829
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True
    - Unresolved incoming values: SalesSetup."Stockout Warning"
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False
    - Unresolved incoming values: SalesSetup."Stockout Warning"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Recalculate
- Source: AllObjects.txt:97837
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: Recalculate
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: Recalculate
  - Incoming path 3: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = False
    - Unresolved incoming values: Recalculate
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.PstdATOCopyCheckAvailShowWarn

IF condition: SalesLine."Qty. to Assemble to Order" = 0
- Source: AllObjects.txt:97846
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Qty. to Assemble to Order [Field 900, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Qty. to Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesSetup."Stockout Warning"
- Source: AllObjects.txt:97850
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True
    - Unresolved incoming values: SalesSetup."Stockout Warning"
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False
    - Unresolved incoming values: SalesSetup."Stockout Warning"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Recalculate
- Source: AllObjects.txt:97858
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: Recalculate
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: Recalculate
  - Incoming path 3: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = False
    - Unresolved incoming values: Recalculate
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 8 | 0 |
| Table 110 — Sales Shipment Header | READ | 3 | 0 |
| Table 111 — Sales Shipment Line | READ | 14 | 0 |
| Table 112 — Sales Invoice Header | READ | 3 | 0 |
| Table 113 — Sales Invoice Line | READ | 10 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | READ | 9 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 4 | 0 |
| Table 122 — Purch. Inv. Header | READ | 2 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 14 — Location | READ | 9 | 0 |
| Table 15 — G/L Account | READ | 6 | 1 |
| Table 156 — Resource | READ | 5 | 0 |
| Table 18 — Customer | READ | 7 | 1 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 16 | 0 |
| Table 23 — Vendor | READ | 3 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 16 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 25 | 1 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 7 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 55 | 1 |
| Table 325 — VAT Posting Setup | READ | 5 | 1 |
| Table 336 — Tracking Specification | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 45 | 0 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 25 | 1 |
| Table 37 — Sales Line | READ | 112 | 1 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 39 — Purchase Line | READ | 36 | 0 |
| Table 4 — Currency | READ | 10 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 44 — Sales Comment Line | READ | 14 | 0 |
| Table 50004 — Proforma Inv. Line | READ | 6 | 1 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 2 | 0 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5741 — Transfer Line | READ | 9 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 8 | 1 |
| Table 5765 — Warehouse Request | READ | 3 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 8 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5790 — Shipping Agent Services | READ | 2 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 14 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 55 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 65 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 3 | 0 |
| Table 5902 — Service Line | READ | 2 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5940 — Service Item | READ | 7 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 0 |
| Table 6651 — Return Shipment Line | READ | 4 | 0 |
| Table 6660 — Return Receipt Header | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 12 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7302 — Bin Content | READ | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 4 | 1 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 79 — Company Information | READ | 3 | 0 |
| Table 90 — BOM Component | READ | 12 | 0 |
| Table 900 — Assembly Header | READ | 11 | 0 |
| Table 901 — Assembly Line | READ | 64 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 905 — Assembly Setup | READ | 8 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 910 — Posted Assembly Header | READ | 1 | 0 |
| Table 911 — Posted Assembly Line | READ | 7 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 4 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 5 | 0 |
| Table 111 — Sales Shipment Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 156 — Resource | REF | 1 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 27 — Item | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 9 | 0 |
| Table 5071 — Campaign | REF | 2 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 5 | 0 |
| Table 900 — Assembly Header | REF | 2 | 0 |
| Table 901 — Assembly Line | REF | 2 | 0 |
| Table 1001 — Job Task | RELATION | 2 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 111 — Sales Shipment Line | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 15 | 0 |
| Table 15 — G/L Account | RELATION | 3 | 0 |
| Table 156 — Resource | RELATION | 6 | 0 |
| Table 167 — Job | RELATION | 6 | 0 |
| Table 18 — Customer | RELATION | 4 | 0 |
| Table 200 — Work Type | RELATION | 2 | 0 |
| Table 204 — Unit of Measure | RELATION | 2 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 2 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 3 | 0 |
| Table 258 — Transaction Type | RELATION | 2 | 0 |
| Table 259 — Transport Method | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 40 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 2 | 0 |
| Table 284 — Area | RELATION | 2 | 0 |
| Table 285 — Transaction Specification | RELATION | 2 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 2 | 0 |
| Table 318 — Tax Area | RELATION | 3 | 0 |
| Table 321 — Tax Group | RELATION | 3 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 2 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 340 — Customer Discount Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 8 | 0 |
| Table 349 — Dimension Value | RELATION | 8 | 0 |
| Table 36 — Sales Header | RELATION | 3 | 0 |
| Table 37 — Sales Line | RELATION | 4 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 3 | 0 |
| Table 5401 — Item Variant | RELATION | 4 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 5 | 0 |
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
| Table 6 — Customer Price Group | RELATION | 2 | 0 |
| Table 6635 — Return Reason | RELATION | 2 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 3 | 0 |
| Table 7354 — Bin | RELATION | 3 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 3 | 0 |
| Table 1003 — Job Planning Line | VAR | 5 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 5 | 0 |
| Table 111 — Sales Shipment Line | VAR | 12 | 0 |
| Table 112 — Sales Invoice Header | VAR | 4 | 0 |
| Table 113 — Sales Invoice Line | VAR | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 4 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 5 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 3 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 10 | 0 |
| Table 15 — G/L Account | VAR | 6 | 0 |
| Table 156 — Resource | VAR | 4 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 5 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 3 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 246 — Requisition Line | VAR | 5 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 2 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 26 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 3 — Payment Terms | VAR | 3 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 8 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 33 | 0 |
| Table 325 — VAT Posting Setup | VAR | 4 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 5 | 0 |
| Table 336 — Tracking Specification | VAR | 6 | 0 |
| Table 337 — Reservation Entry | VAR | 10 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 76 | 0 |
| Table 37 — Sales Line | VAR | 123 | 0 |
| Table 38 — Purchase Header | VAR | 44 | 0 |
| Table 39 — Purchase Line | VAR | 50 | 0 |
| Table 4 — Currency | VAR | 11 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 4 | 0 |
| Table 480 — Dimension Set Entry | VAR | 2 | 1 |
| Table 50003 — Proforma Inv. Header | VAR | 7 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 4 | 1 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 5 | 1 |
| Table 5741 — Transfer Line | VAR | 6 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 2 | 1 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 7 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 4 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 17 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 13 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 3 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6651 — Return Shipment Line | VAR | 5 | 0 |
| Table 6660 — Return Receipt Header | VAR | 4 | 0 |
| Table 6661 — Return Receipt Line | VAR | 9 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 6 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 5 | 0 |
| Table 81 — Gen. Journal Line | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 2 | 0 |
| Table 90 — BOM Component | VAR | 9 | 0 |
| Table 900 — Assembly Header | VAR | 71 | 0 |
| Table 901 — Assembly Line | VAR | 47 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 13 | 0 |
| Table 905 — Assembly Setup | VAR | 3 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 910 — Posted Assembly Header | VAR | 8 | 0 |
| Table 911 — Posted Assembly Line | VAR | 2 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 3 | 0 |
| Table 92 — Customer Posting Group | VAR | 3 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 4 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 336 — Tracking Specification | WRITE | 3 | 0 |
| Table 337 — Reservation Entry | WRITE | 8 | 0 |
| Table 36 — Sales Header | WRITE | 1 | 0 |
| Table 37 — Sales Line | WRITE | 22 | 0 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 13 | 0 |
| Table 44 — Sales Comment Line | WRITE | 2 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 5740 — Transfer Header | WRITE | 3 | 1 |
| Table 5741 — Transfer Line | WRITE | 3 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 4 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 7 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 9 | 0 |
| Table 901 — Assembly Line | WRITE | 17 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 311.ShowAsmWarningYesNo | MODIFIED_STANDARD | Codeunit 905.ShowAvailability | STANDARD_UNCHANGED |
| Codeunit 6620.CheckATOItemAvailable | MODIFIED_STANDARD | Table 904.ATOCopyCheckAvailShowWarning | STANDARD_UNCHANGED |
| Codeunit 6620.CheckAsmOrderAvailability | MODIFIED_STANDARD | Codeunit 905.ShowAvailability | STANDARD_UNCHANGED |
| Codeunit 6620.CheckCreditLimit | MODIFIED_STANDARD | Codeunit 312.SalesHeaderCheck | CHANGED |
| Codeunit 6620.CheckItemAvailableTransfer | ADDED | Codeunit 311.TransferLineCheck | MODIFIED_STANDARD |
| Codeunit 6620.CheckPostedATOItemAvailable | MODIFIED_STANDARD | Table 904.PstdATOCopyCheckAvailShowWarn | STANDARD_UNCHANGED |
| Codeunit 6620.CopyAsmOrderToAsmOrder | MODIFIED_STANDARD | Table 900.ShowDueDateBeforeWorkDateMsg | STANDARD_UNCHANGED |
| Codeunit 6620.CopyAsmOrderToAsmOrder | MODIFIED_STANDARD | Table 904.InsertAsmHeader | STANDARD_UNCHANGED |
| Codeunit 6620.CopyFromPurchDocAssgntToLine | MODIFIED_STANDARD | Codeunit 5805.InsertItemChargeAssgnt | STANDARD_UNCHANGED |
| Codeunit 6620.CopyFromSalesDocAssgntToLine | MODIFIED_STANDARD | Codeunit 5807.InsertItemChargeAssgnt | STANDARD_UNCHANGED |
| Codeunit 6620.CopyPurchCrMemoLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchInvLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchLine | CHANGED | Codeunit 6620.CheckRounding | MODIFIED_STANDARD |
| Codeunit 6620.CopyPurchLine | CHANGED | Codeunit 6620.UpdatePurchLine | MODIFIED_STANDARD |
| Codeunit 6620.CopyPurchRcptLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopyPurchReturnShptLinesToDoc | MODIFIED_STANDARD | Codeunit 6620.CopyPurchLine | CHANGED |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.CollectItemTrkgPerPstDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.CopySalesCrMemoExtTextToDoc | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.GetLastToSalesLineNo | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.InitCurrency | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesCombDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.IsCopyItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.IsRecalculateAmount | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.IsSalesFillExactCostRevLink | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.IsTimeForUpdate | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.OpenWindow | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.ReCalcSalesLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.SplitPstdSalesLinesPerILE | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesCrMemoLinesToDoc | CHANGED | Codeunit 6620.SplitSalesDocLinesPerItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCopyFromSalesCrMemoAvail | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCopyFromSalesHeaderAvail | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCopyFromSalesInvoiceAvail | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCopyFromSalesRetRcptAvail | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCopyFromSalesShptAvail | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckCreditLimit | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckFromSalesCrMemoHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckFromSalesHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckFromSalesInvHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckFromSalesReturnRcptHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CheckFromSalesShptHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CopyFieldsFromOldSalesHeader | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.CopyFromSalesDocAssgntToLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.DeleteSalesLinesWithNegQty | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.GenerateAsmDataFromNonPosted | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.InitAsmCopyHandling | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.LinkJobPlanningLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.SalesHeaderDocType | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Codeunit 6620.WarnSalesInvoicePmtDisc | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDoc | CHANGED | Table 37.AsmToOrderExists | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDocForInvoiceCancelling | MODIFIED_STANDARD | Codeunit 6620.CopySalesDoc | CHANGED |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Codeunit 6620.DeleteSalesLinesWithNegQty | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Codeunit 6620.GenerateAsmDataFromNonPosted | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Codeunit 6620.InitAsmCopyHandling | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Codeunit 6620.SalesHeaderDocType | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesDocToProforma | ADDED | Table 37.AsmToOrderExists | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.CollectItemTrkgPerPstDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.CopySalesInvExtTextToDoc | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.GetAsmDataFromSalesInvLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.GetLastToSalesLineNo | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.InitAsmCopyHandling | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.InitCurrency | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesCombDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.IsCopyItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.IsRecalculateAmount | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.IsSalesFillExactCostRevLink | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.IsTimeForUpdate | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.OpenWindow | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.ReCalcSalesLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.RetrieveSalesInvLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.SplitPstdSalesLinesPerILE | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesInvLinesToDoc | CHANGED | Codeunit 6620.SplitSalesDocLinesPerItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesLine | CHANGED | Codeunit 6620.HandleAsmAttachedToSalesLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesLine | CHANGED | Codeunit 6620.UpdateSalesLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.CollectItemTrkgPerPstDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.CopyReturnRcptExtTextToDoc | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.GetLastToSalesLineNo | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.InitCurrency | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.IsSalesFillExactCostRevLink | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.IsTimeForUpdate | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.OpenWindow | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.SplitPstdSalesLinesPerILE | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesReturnRcptLinesToDoc | CHANGED | Codeunit 6620.SplitSalesDocLinesPerItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.CollectItemTrkgPerPstDocLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.CopySalesShptExtTextToDoc | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.GenerateAsmDataFromPosted | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.GetLastToSalesLineNo | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.InitAsmCopyHandling | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.InitCurrency | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.InsertOldSalesDocNoLine | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.IsSalesFillExactCostRevLink | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.IsTimeForUpdate | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.OpenWindow | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.SplitPstdSalesLinesPerILE | MODIFIED_STANDARD |
| Codeunit 6620.CopySalesShptLinesToDoc | CHANGED | Codeunit 6620.SplitSalesDocLinesPerItemTrkg | MODIFIED_STANDARD |
| Codeunit 6620.UpdateProformaInvLine | ADDED | Codeunit 6620.GetItem | MODIFIED_STANDARD |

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

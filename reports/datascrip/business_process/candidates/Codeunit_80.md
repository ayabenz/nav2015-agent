# NAV Business Process: Codeunit 80

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 80`
- Maximum call depth: `2`
- Procedures discovered: `150`
- CALL edges: `162`
- Procedures with condition analysis: `150`
- Table metadata loaded: `83`
- Traversal truncated: `True`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 150 |
| Call edges | 162 |
| Tables referenced | 86 |
| Unresolved call targets | 0 |
| Table usage READ | 554 |
| Table usage REF | 35 |
| Table usage SOURCE | 1 |
| Table usage VAR | 350 |
| Table usage WRITE | 96 |
| Source effect commit | 1 |
| Source effect error | 29 |
| Source effect exit | 93 |
| Source effect message | 1 |
| Source effect record_calculation | 10 |
| Source effect record_filter | 237 |
| Source effect record_lookup | 73 |
| Source effect record_validation | 47 |
| Source effect record_write | 94 |

## 3. Procedure call paths

### Codeunit 80.AdjustFinalInvWith100PctPrepmt

- Depth: 0
- Call path: Codeunit 80.AdjustFinalInvWith100PctPrepmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (DiffToLineDiscAmt <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770778` — `TempSalesLine.GET("Document Type","Document No.","Line No.");`
- **record_write** — IF (DiffToLineDiscAmt <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770780` — `TempSalesLine.MODIFY;`

---

### Codeunit 80.AdjustInvLineWith100PctPrepmt

- Depth: 0
- Call path: Codeunit 80.AdjustInvLineWith100PctPrepmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesInvoiceLine."Prepayment %" = 100) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771006` — `SalesOrderLine.FIND;`
- **record_write** — IF (SalesInvoiceLine."Prepayment %" = 100) THEN → IF (TempTotalSalesLine."Qty. to Invoice" = SalesOrderLine.Quantity - SalesOrderLine."Quantity Invoiced") THEN → IF (DiffAmtToDeduct <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771014` — `SalesInvoiceLine.MODIFY;`

---

### Codeunit 80.AdjustPrepmtAmountLCY

- Depth: 0
- Call path: Codeunit 80.AdjustPrepmtAmountLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PrepmtSalesLine."Prepayment Line") THEN → IF (FINDSET(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770589` — `SalesLine.FIND;`

---

### Codeunit 80.ArchiveUnpostedOrder

- Depth: 0
- Call path: Codeunit 80.ArchiveUnpostedOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NOT SalesSetup."Archive Quotes and Orders") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771026` — `EXIT;`
- **exit** — IF (NOT (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order,SalesHeader."Document Type"::"Return Order"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771028` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771029` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771030` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771031` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771032` — `SalesLine.SETFILTER(Quantity,'<>0');`
- **record_filter** — IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771034` — `SalesLine.SETFILTER("Qty. to Ship",'<>0')`
- **record_filter** — IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771036` — `SalesLine.SETFILTER("Return Qty. to Receive",'<>0');`
- **commit** — IF (NOT SalesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771039` — `COMMIT;`

---

### Codeunit 80.AuthorizeCreditCard

- Depth: 0
- Call path: Codeunit 80.AuthorizeCreditCard
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771245-2771251` — `WITH SalesHeader DO BEGIN
        IF ("Document Type" = "Document Type"::Order) AND Ship OR
           ("Document Type" = "Document Type"::Invoice) AND Invoice
        THEN
          IF DOPaymentMgt.IsValidPaymentMethod("Payment Method Code") THEN BEGIN
            IF DOPaymentMgt.IsAuthorizationRequired OR AuthorizationRequired THEN
              EXIT(DOPaymentMgt.AuthorizeSalesDoc(SalesHeader,0,TRUE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771255` — `EXIT(0);`

---

### Codeunit 80.CalcInsentifTambahanLineAmt

- Depth: 0
- Call path: Codeunit 80.CalcInsentifTambahanLineAmt
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 6 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772247` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772248` — `SalesLine.SETRANGE(SalesLine."Document Type", TempSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772249` — `SalesLine.SETFILTER(SalesLine."Document No.", TempSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772251` — `SalesLine.SETFILTER(SalesLine.Type, '<>%1', SalesLine.Type::" ");`
- **record_lookup** — IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772257-2772258` — `REPEAT
          SalesLine."Insentif Tambahan Line Amount" := TempSlsHeader."Insentif Tambahan Amount" / SalesLine.COUNT;`
- **record_write** — IF (SalesLine.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772286` — `SalesLine.MODIFY;`

---

### Codeunit 80.CalcInsentifTambahanLineAmt2

- Depth: 0
- Call path: Codeunit 80.CalcInsentifTambahanLineAmt2
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 37 | READ | 5 |
| Table 36 | WRITE | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772316` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772317` — `SalesLine.SETRANGE(SalesLine."Document Type", RecSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772318` — `SalesLine.SETFILTER(SalesLine."Document No.", RecSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772320` — `SalesLine.SETFILTER(SalesLine.Type, '<>%1', SalesLine.Type::" ");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772332` — `SalesLine.MODIFY;`
- **record_lookup** — IF (tipe = 2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772340` — `SalesHeader.GET(RecSlsHeader."Document Type", RecSlsHeader."No.");`
- **record_write** — IF (tipe = 2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772342` — `SalesHeader.MODIFY;`

---

### Codeunit 80.CalcPrepmtAmtToDeduct

- Depth: 0
- Call path: Codeunit 80.CalcPrepmtAmtToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770632` — `EXIT("Prepmt Amt to Deduct");`

---

### Codeunit 80.CalcPrepmtRoundingAmounts

- Depth: 0
- Call path: Codeunit 80.CalcPrepmtRoundingAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.CalcQtyToInvoice

- Depth: 0
- Call path: Codeunit 80.CalcQtyToInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ABS(QtyToHandle) > ABS(QtyToInvoice)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769748` — `EXIT(-QtyToHandle);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769750` — `EXIT(-QtyToInvoice);`

---

### Codeunit 80.CalcRoundedAmount

- Depth: 0
- Call path: Codeunit 80.CalcRoundedAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770742` — `EXIT(AmountRnded);`

---

### Codeunit 80.CalcSlsChrgLineAmt

- Depth: 0
- Call path: Codeunit 80.CalcSlsChrgLineAmt
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 6 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772130` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772131` — `SalesLine.SETRANGE(SalesLine."Document Type", TempSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772132` — `SalesLine.SETFILTER(SalesLine."Document No.", TempSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772134` — `SalesLine.SETFILTER(SalesLine."No.",'<>%1','');`
- **record_lookup** — IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772137-2772138` — `REPEAT
          SalesLine."Sales Charge Line Amount" := TempSlsHeader."Sales Charge Amount" / SalesLine.COUNT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772139` — `SalesLine.MODIFY;`
- **record_write** — IF (SalesLine.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772148` — `SalesLine.MODIFY;`

---

### Codeunit 80.CalcSlsChrgLineAmt2

- Depth: 0
- Call path: Codeunit 80.CalcSlsChrgLineAmt2
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772198` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772199` — `SalesLine.SETRANGE(SalesLine."Document Type", RecSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772200` — `SalesLine.SETFILTER(SalesLine."Document No.", RecSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772202` — `SalesLine.SETFILTER(SalesLine."No.",'<>%1','');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772210` — `SalesLine.MODIFY;`

---

### Codeunit 80.CaptureOrRefundCreditCardPmnt

- Depth: 0
- Call path: Codeunit 80.CaptureOrRefundCreditCardPmnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771227-2771229` — `WITH SalesHeader DO BEGIN
        IF NOT IsOnlinePayment(SalesHeader) THEN
          EXIT(0);`
- **exit** — IF (NOT Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771232` — `EXIT(0);`
- **exit** — IF ("Document Type" = "Document Type"::"Credit Memo") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771235` — `EXIT(DOPaymentMgt.RefundSalesDoc(SalesHeader,CustLedgEntry."Entry No."));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771237` — `EXIT(DOPaymentMgt.CaptureSalesDoc(SalesHeader,CustLedgEntry."Entry No."));`

---

### Codeunit 80.CheckATOLink

- Depth: 0
- Call path: Codeunit 80.CheckATOLink
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (SalesLine."Qty. to Asm. to Order (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771673` — `EXIT;`

---

### Codeunit 80.CheckCertificateOfSupplyStatus

- Depth: 0
- Call path: Codeunit 80.CheckCertificateOfSupplyStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 325 | READ | 1 |

---

### Codeunit 80.CheckCustBlockage

- Depth: 0
- Call path: Codeunit 80.CheckCustBlockage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 37 | READ | 5 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771389` — `Cust.GET(CustCode);`
- **record_filter** — IF (SalesHeader.Receive) ELSE → IF (SalesHeader.Ship AND CheckDocumentType(ExecuteDocCheck)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771394` — `SalesLine.RESET;`
- **record_filter** — IF (SalesHeader.Receive) ELSE → IF (SalesHeader.Ship AND CheckDocumentType(ExecuteDocCheck)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771395` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (SalesHeader.Receive) ELSE → IF (SalesHeader.Ship AND CheckDocumentType(ExecuteDocCheck)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771396` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — IF (SalesHeader.Receive) ELSE → IF (SalesHeader.Ship AND CheckDocumentType(ExecuteDocCheck)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771397` — `SalesLine.SETFILTER("Qty. to Ship",'<>0');`
- **record_filter** — IF (SalesHeader.Receive) ELSE → IF (SalesHeader.Ship AND CheckDocumentType(ExecuteDocCheck)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771398` — `SalesLine.SETRANGE("Shipment No.",'');`

---

### Codeunit 80.CheckDeptMAS

- Depth: 0
- Call path: Codeunit 80.CheckDeptMAS
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 10 |

**Source-level effects by branch**

- **error** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF ((sls_header."Shortcut Dimension 1 Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772732` — `ERROR('Dept. Code masih kosong');`
- **record_filter** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772738` — `recSalesHeader.RESET;`
- **record_filter** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772739` — `recSalesHeader.SETFILTER("Responsibility Center",'MAS JKT|KPC DAERAH|HYPER');`
- **record_filter** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772740` — `recSalesHeader.SETRANGE("Posting Date",0D,DateAkhir);`
- **record_filter** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772741` — `recSalesHeader.SETFILTER("Shortcut Dimension 1 Code",'%1..%2','401','499');`
- **record_filter** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772742` — `recSalesHeader.SETRANGE("No.",sls_header."No.");`
- **error** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN → IF (recSalesHeader.COUNT > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772745` — `ERROR('Dept Code kepala 4 baru digunakan mulai 2 Jan 2017');`
- **record_filter** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772747` — `recSalesHeader.RESET;`
- **record_filter** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772748` — `recSalesHeader.SETFILTER("Responsibility Center",'MAS JKT|KPC DAERAH|HYPER|E-COMM');`
- **record_filter** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772749` — `recSalesHeader.SETRANGE("Posting Date",DateAkhir,DateLama);`
- **record_filter** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772750` — `recSalesHeader.SETFILTER("Shortcut Dimension 1 Code",'%1..%2','301','399');`
- **record_filter** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772751` — `recSalesHeader.SETRANGE("No.",sls_header."No.");`
- **error** — IF (sls_header."Document Type" = sls_header."Document Type"::Order) THEN → IF (NOT (sls_header."No." IN ['371-16-01582'])) THEN → IF (recSalesHeader.COUNT > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772754` — `ERROR('Dept Code kepala 3 sudah tidak boleh digunakan mulai 2 Jan 2017');`

---

### Codeunit 80.CheckDim

- Depth: 0
- Call path: Codeunit 80.CheckDim
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769264` — `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769265` — `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769266` — `SalesLine2.SETFILTER(Type,'<>%1',SalesLine2.Type::" ");`
- **error** — IF (SalesHeader."Shortcut Dimension 1 Code" <> SalesLine2."Shortcut Dimension 1 Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769276` — `ERROR('Check %1 dimension in line no. %2',SalesHeader.FIELDNAME("Shortcut Dimension 1 Code"),SalesLine2."Line No.");`

---

### Codeunit 80.CheckDimComb

- Depth: 0
- Call path: Codeunit 80.CheckDimComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (SalesLine."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769285-2769287` — `ERROR(
            Text028,
            SalesHeader."Document Type",SalesHeader."No.",DimMgt.GetDimCombErr);`
- **error** — IF (SalesLine."Line No." <> 0) THEN → IF (NOT DimMgt.CheckDimIDComb(SalesLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769291-2769293` — `ERROR(
            Text029,
            SalesHeader."Document Type",SalesHeader."No.",SalesLine."Line No.",DimMgt.GetDimCombErr);`

---

### Codeunit 80.CheckDimValuePosting

- Depth: 0
- Call path: Codeunit 80.CheckDimValuePosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | REF | 1 |
| Table 167 | REF | 1 |
| Table 18 | REF | 1 |
| Table 5071 | REF | 1 |
| Table 5714 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (SalesLine2."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769311-2769313` — `ERROR(
            Text030,
            SalesHeader."Document Type",SalesHeader."No.",DimMgt.GetDimValuePostingErr);`
- **error** — IF (SalesLine2."Line No." = 0) ELSE → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesLine2."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769320-2769322` — `ERROR(
            Text031,
            SalesHeader."Document Type",SalesHeader."No.",SalesLine2."Line No.",DimMgt.GetDimValuePostingErr);`

---

### Codeunit 80.CheckDocumentType

- Depth: 0
- Call path: Codeunit 80.CheckDocumentType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ExecuteDocCheck) THEN → IF ((SalesHeader."Document Type" = SalesHeader."Document Type"::Order) OR
           ((SalesHeader."Document Type" = SalesHeader."Document Type"::Invoice) AND
            SalesSetup."Shipment on Invoice")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771413` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771415` — `EXIT(TRUE);`

---

### Codeunit 80.CheckItemCharge

- Depth: 0
- Call path: Codeunit 80.CheckItemCharge
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 2 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771802-2771814` — `WITH ItemChargeAssgntSales DO
        CASE "Applies-to Doc. Type" OF
          "Applies-to Doc. Type"::Order,
          "Applies-to Doc. Type"::Invoice:
            IF SalesLineForCharge.GET(
                 "Applies-to Doc. Type",
                 "Applies-to Doc. No.",
                 "Applies-to Doc. Line No.")
            THEN
              IF (SalesLineForCharge."Quantity (Base)" = SalesLineForCharge."Qty. Shipped (Base)") AND
                 (SalesLineForCharge."Qty. Shipped Not Invd. (Base)" = 0)
              THEN
                ERROR(Text061Err);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771802-2771814` — `WITH ItemChargeAssgntSales DO
        CASE "Applies-to Doc. Type" OF
          "Applies-to Doc. Type"::Order,
          "Applies-to Doc. Type"::Invoice:
            IF SalesLineForCharge.GET(
                 "Applies-to Doc. Type",
                 "Applies-to Doc. No.",
                 "Applies-to Doc. Line No.")
            THEN
              IF (SalesLineForCharge."Quantity (Base)" = SalesLineForCharge."Qty. Shipped (Base)") AND
                 (SalesLineForCharge."Qty. Shipped Not Invd. (Base)" = 0)
              THEN
                ERROR(Text061Err);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771815-2771825` — `"Applies-to Doc. Type"::"Return Order",
          "Applies-to Doc. Type"::"Credit Memo":
            IF SalesLineForCharge.GET(
                 "Applies-to Doc. Type",
                 "Applies-to Doc. No.",
                 "Applies-to Doc. Line No.")
            THEN
              IF (SalesLineForCharge."Quantity (Base)" = SalesLineForCharge."Return Qty. Received (Base)") AND
                 (SalesLineForCharge."Ret. Qty. Rcd. Not Invd.(Base)" = 0)
              THEN
                ERROR(Text061Err);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771815-2771825` — `"Applies-to Doc. Type"::"Return Order",
          "Applies-to Doc. Type"::"Credit Memo":
            IF SalesLineForCharge.GET(
                 "Applies-to Doc. Type",
                 "Applies-to Doc. No.",
                 "Applies-to Doc. Line No.")
            THEN
              IF (SalesLineForCharge."Quantity (Base)" = SalesLineForCharge."Return Qty. Received (Base)") AND
                 (SalesLineForCharge."Ret. Qty. Rcd. Not Invd.(Base)" = 0)
              THEN
                ERROR(Text061Err);`

---

### Codeunit 80.CheckItemReservDisruption

- Depth: 0
- Call path: Codeunit 80.CheckItemReservDisruption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 3 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771833-2771838` — `WITH SalesLine DO BEGIN
        IF NOT ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) OR
           (Type <> Type::Item) OR
           NOT ("Qty. to Ship (Base)" > 0)
        THEN
          EXIT;`
- **exit** — IF (("Job Contract Entry No." <> 0) OR
           Nonstock OR
           "Special Order" OR
           "Drop Shipment" OR
           IsServiceItem OR
           FullQtyIsForAsmToOrder OR
           TempSKU.GET("Location Code","No.","Variant Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771847` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771849` — `Item.SETFILTER("Location Filter","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771850` — `Item.SETFILTER("Variant Filter","Variant Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771851` — `Item.CALCFIELDS("Reserved Qty. on Inventory","Net Change");`
- **error** — IF ((Item."Reserved Qty. on Inventory" > 0) AND
           (AvailableQty < "Qty. to Ship (Base)") AND
           (Item."Reserved Qty. on Inventory" > "Reserved Qty. (Base)")) THEN → IF (NOT CONFIRM(
               Text062Qst,FALSE,FIELDCAPTION("No."),Item."No.",FIELDCAPTION("Location Code"),
               "Location Code",FIELDCAPTION("Variant Code"),"Variant Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771864` — `ERROR('');`

---

### Codeunit 80.CheckTrackingSpecification

- Depth: 0
- Call path: Codeunit 80.CheckTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (SalesHeader."Document Type" IN
         [SalesHeader."Document Type"::Order,SalesHeader."Document Type"::"Return Order"] = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769967` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769972` — `SalesLineToCheck.SETRANGE(Type,SalesLineToCheck.Type::Item);`
- **record_filter** — IF (SalesHeader.Ship) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769974` — `SalesLineToCheck.SETFILTER("Quantity Shipped",'<>%1',0);`
- **record_filter** — IF (SalesHeader.Ship) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769977` — `SalesLineToCheck.SETFILTER("Return Qty. Received",'<>%1',0);`
- **error** — IF (SalesLineToCheck.FINDSET) THEN → IF (CheckSalesLine) THEN → IF (TrackingQtyToHandle <> SalesLineQtyToHandle) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770014` — `ERROR(STRSUBSTNO(Text046,ErrorFieldCaption));`

---

### Codeunit 80.CheckWarehouse

- Depth: 0
- Call path: Codeunit 80.CheckWarehouse
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |
| Table 37 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769760` — `SalesLine2.SETRANGE(Type,SalesLine2.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769761` — `SalesLine2.SETRANGE("Drop Shipment",FALSE);`
- **record_validation** — CASE (SalesLine2."Document Type") = SalesLine2."Document Type"::Invoice,SalesLine2."Document Type"::"Credit Memo" → IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769806` — `Location.TESTFIELD("Adjustment Bin Code");`
- **error** — IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769809-2769816` — `ERROR(
              Text021,
              SalesLine2.FIELDCAPTION("Document Type"),
              SalesLine2."Document Type",
              SalesLine2.FIELDCAPTION("Document No."),
              SalesLine2."Document No.",
              SalesLine2.FIELDCAPTION("Line No."),
              SalesLine2."Line No.");`

---

### Codeunit 80.ClearItemChargeAssgntFilter

- Depth: 0
- Call path: Codeunit 80.ClearItemChargeAssgntFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769661` — `TempItemChargeAssgntSales.SETRANGE("Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769662` — `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769663` — `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769664` — `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. Line No.");`

---

### Codeunit 80.CopyAndCheckItemCharge

- Depth: 0
- Call path: Codeunit 80.CopyAndCheckItemCharge
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 32

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 14 |
| Table 5809 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769517` — `TempItemChargeAssgntSales.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769518` — `TempItemChargeAssgntSales.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769521` — `SalesLine2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769522` — `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769523` — `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769524` — `SalesLine2.SETRANGE(Type,SalesLine2.Type::"Charge (Item)");`
- **exit** — IF (SalesLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769526` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769528` — `SalesLine2.FINDSET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769529-2769530` — `REPEAT
        ItemChargeAssgntSales.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769531` — `ItemChargeAssgntSales.SETRANGE("Document Type",SalesLine2."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769532` — `ItemChargeAssgntSales.SETRANGE("Document No.",SalesLine2."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769533` — `ItemChargeAssgntSales.SETRANGE("Document Line No.",SalesLine2."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769534` — `ItemChargeAssgntSales.SETFILTER("Qty. to Assign",'<>0');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769539` — `TempItemChargeAssgntSales.INSERT;`
- **record_validation** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769543` — `SalesLine.TESTFIELD("Job No.",'');`
- **record_validation** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769544` — `SalesLine2.TESTFIELD("Job Contract Entry No.",0);`
- **record_validation** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN → IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND
             ((SalesHeader.Ship OR SalesHeader.Receive) OR
              (ABS(SalesLine2."Qty. to Invoice") >
               ABS(SalesLine2."Qty. Shipped Not Invoiced" + SalesLine2."Qty. to Ship") +
               ABS(SalesLine2."Ret. Qty. Rcd. Not Invd.(Base)" + SalesLine2."Return Qty. to Receive")))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769551` — `SalesLine2.TESTFIELD("Line Amount");`
- **record_calculation** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769567` — `SalesLine2.CALCFIELDS("Qty. to Assign","Qty. Assigned");`
- **error** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN → IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >
             ABS(SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769571-2769576` — `ERROR(Text032,
              SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced" -
              SalesLine2."Qty. Assigned",SalesLine2.FIELDCAPTION("Document Type"),
              SalesLine2."Document Type",SalesLine2.FIELDCAPTION("Document No."),
              SalesLine2."Document No.",SalesLine2.FIELDCAPTION("Line No."),
              SalesLine2."Line No.");`
- **record_filter** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN → IF (SalesLine2.Quantity =
             SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") THEN → IF (SalesLine2."Qty. to Assign" <> 0) THEN → IF (SalesLine2.Quantity = SalesLine2."Quantity Invoiced") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769582` — `TempItemChargeAssgntSales.SETRANGE("Document Line No.",SalesLine2."Line No.");`
- **record_filter** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN → IF (SalesLine2.Quantity =
             SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") THEN → IF (SalesLine2."Qty. to Assign" <> 0) THEN → IF (SalesLine2.Quantity = SalesLine2."Quantity Invoiced") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769583` — `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. Type",SalesLine2."Document Type");`
- **record_lookup** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN → IF (SalesLine2.Quantity =
             SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") THEN → IF (SalesLine2."Qty. to Assign" <> 0) THEN → IF (SalesLine2.Quantity = SalesLine2."Quantity Invoiced") THEN → IF (TempItemChargeAssgntSales.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769585-2769589` — `REPEAT
                    SalesLine3.GET(
                      TempItemChargeAssgntSales."Applies-to Doc. Type",
                      TempItemChargeAssgntSales."Applies-to Doc. No.",
                      TempItemChargeAssgntSales."Applies-to Doc. Line No.");`
- **error** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN → IF (SalesLine2.Quantity =
             SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") THEN → IF (SalesLine2."Qty. to Assign" <> 0) THEN → IF (SalesLine2.Quantity = SalesLine2."Quantity Invoiced") THEN → IF (SalesLine3.Quantity = SalesLine3."Quantity Invoiced") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769591-2769594` — `ERROR(Text034,SalesLine3.TABLECAPTION,
                        SalesLine3.FIELDCAPTION("Document Type"),SalesLine3."Document Type",
                        SalesLine3.FIELDCAPTION("Document No."),SalesLine3."Document No.",
                        SalesLine3.FIELDCAPTION("Line No."),SalesLine3."Line No.");`
- **error** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN → IF ((SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <
             (SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769605` — `ERROR(Text052,SalesLine2."No.");`
- **record_filter** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769609` — `TempItemChargeAssgntSales.SETRANGE("Document Line No.",SalesLine2."Line No.");`
- **record_lookup** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN → IF (TempItemChargeAssgntSales.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769617-2769620` — `SalesLine3.GET(
                  TempItemChargeAssgntSales."Applies-to Doc. Type",
                  TempItemChargeAssgntSales."Applies-to Doc. No.",
                  TempItemChargeAssgntSales."Applies-to Doc. Line No.");`
- **error** — IF (SalesLine2."Qty. to Invoice" <> 0) THEN → IF (QtyNeeded > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769627` — `ERROR(Text053,SalesLine2."No.");`
- **record_filter** — IF (AssignError) THEN → IF (SalesHeader."Document Type" IN
           [SalesHeader."Document Type"::Invoice,SalesHeader."Document Type"::"Credit Memo"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769638` — `SalesLine2.RESET;`
- **record_filter** — IF (AssignError) THEN → IF (SalesHeader."Document Type" IN
           [SalesHeader."Document Type"::Invoice,SalesHeader."Document Type"::"Credit Memo"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769639` — `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — IF (AssignError) THEN → IF (SalesHeader."Document Type" IN
           [SalesHeader."Document Type"::Invoice,SalesHeader."Document Type"::"Credit Memo"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769640` — `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — IF (AssignError) THEN → IF (SalesHeader."Document Type" IN
           [SalesHeader."Document Type"::Invoice,SalesHeader."Document Type"::"Credit Memo"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769641` — `SalesLine2.SETFILTER(Type,'%1|%2',SalesLine2.Type::Item,SalesLine2.Type::"Charge (Item)");`
- **error** — IF (InvoiceEverything AND AssignError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769656` — `ERROR(Text033);`

---

### Codeunit 80.CopyAprvlToTempApprvl

- Depth: 0
- Call path: Codeunit 80.CopyAprvlToTempApprvl
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 454 | READ | 5 |
| Table 36 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769328` — `TempApprovalEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769329` — `TempApprovalEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769330` — `ApprovalEntry.SETRANGE("Table ID",DATABASE::"Sales Header");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769331` — `ApprovalEntry.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769332` — `ApprovalEntry.SETRANGE("Document No.",SalesHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769337` — `TempApprovalEntry.INSERT;`

---

### Codeunit 80.CopyCommentLines

- Depth: 0
- Call path: Codeunit 80.CopyCommentLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 44 | READ | 4 |
| Table 44 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769240` — `SalesCommentLine.SETRANGE("Document Type",FromDocumentType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769241` — `SalesCommentLine.SETRANGE("No.",FromNumber);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769247` — `SalesCommentLine2.INSERT;`

---

### Codeunit 80.CopyExternalDocumentLine

- Depth: 0
- Call path: Codeunit 80.CopyExternalDocumentLine
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50010 | READ | 5 |
| Table 50010 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772097` — `ExternalDocumentLine.RESET;`
- **record_filter** — IF (WMS) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772101` — `ExternalDocumentLine.SETRANGE("Table No.",7320)`
- **record_filter** — IF (WMS) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772103` — `ExternalDocumentLine.SETRANGE("Table No.",36);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772106` — `ExternalDocumentLine.SETRANGE("No.",FromNumber);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772114` — `ExternalDocumentLine2.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772116` — `ExternalDocumentLine.DELETEALL;`

---

### Codeunit 80.CopyPurchCommentLines

- Depth: 0
- Call path: Codeunit 80.CopyPurchCommentLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 43 | READ | 4 |
| Table 43 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770324` — `PurchCommentLine.SETRANGE("Document Type",FromDocumentType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770325` — `PurchCommentLine.SETRANGE("No.",FromNumber);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770331` — `PurchCommentLine2.INSERT;`

---

### Codeunit 80.CreatePrepaymentLines

- Depth: 0
- Call path: Codeunit 80.CreatePrepaymentLines
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 37 | READ | 3 |
| Table 113 | REF | 1 |
| Table 37 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770377` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770423` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770424` — `GenPostingSetup.TESTFIELD("Sales Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770426` — `GLAcc.GET(GenPostingSetup."Sales Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770429` — `TempPrepmtSalesLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770430` — `TempPrepmtSalesLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770431` — `TempLineFound := TempPrepmtSalesLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770438-2770439` — `TempPrepmtSalesLine.VALIDATE(
                  "Unit Price",TempPrepmtSalesLine."Unit Price" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770440` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770444` — `TempPrepmtSalesLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770452` — `TempPrepmtSalesLine.VALIDATE(Type,TempPrepmtSalesLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770455` — `TempPrepmtSalesLine.VALIDATE("No.",GenPostingSetup."Sales Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770457` — `TempPrepmtSalesLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770461` — `TempPrepmtSalesLine.VALIDATE("Unit Price","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770462` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770471` — `TempPrepmtSalesLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770484` — `TempPrepmtSalesLine.INSERT;`

---

### Codeunit 80.CreateWhseJnlLine

- Depth: 0
- Call path: Codeunit 80.CreateWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

---

### Codeunit 80.DecrementPrepmtAmtInvLCY

- Depth: 0
- Call path: Codeunit 80.DecrementPrepmtAmtInvLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770756` — `TempPrepmtDeductLCYSalesLine.RESET;`

---

### Codeunit 80.DeleteATOLinks

- Depth: 0
- Call path: Codeunit 80.DeleteATOLinks
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.DeleteHeader

- Depth: 0
- Call path: Codeunit 80.DeleteHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | WRITE | 1 |
| Table 111 | WRITE | 1 |
| Table 112 | WRITE | 2 |
| Table 113 | WRITE | 2 |
| Table 114 | WRITE | 2 |
| Table 115 | WRITE | 2 |
| Table 6660 | WRITE | 1 |
| Table 6661 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (SalesShptHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769051` — `SalesShptHeader.INSERT;`
- **record_write** — IF (SalesShptHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769056` — `SalesShptLine.INSERT;`
- **record_write** — IF (ReturnRcptHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769060` — `ReturnRcptHeader.INSERT;`
- **record_write** — IF (ReturnRcptHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769065` — `ReturnRcptLine.INSERT;`
- **record_write** — IF (SalesInvHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769069` — `SalesInvHeader.INSERT;`
- **record_write** — IF (SalesInvHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769074` — `SalesInvLine.INSERT;`
- **record_write** — IF (SalesCrMemoHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769078` — `SalesCrMemoHeader.INSERT;`
- **record_write** — IF (SalesCrMemoHeader."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769083` — `SalesCrMemoLine.INSERT;`
- **record_write** — IF (SalesInvHeaderPrePmt."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769087` — `SalesInvHeaderPrePmt.INSERT;`
- **record_write** — IF (SalesInvHeaderPrePmt."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769091` — `SalesInvLine.INSERT;`
- **record_write** — IF (SalesCrMemoHeaderPrePmt."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769095` — `SalesCrMemoHeaderPrePmt.INSERT;`
- **record_write** — IF (SalesCrMemoHeaderPrePmt."No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769100` — `SalesCrMemoLine.INSERT;`

---

### Codeunit 80.DeleteItemChargeAssgnt

- Depth: 0
- Call path: Codeunit 80.DeleteItemChargeAssgnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5809 | READ | 3 |
| Table 5809 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769345` — `ItemChargeAssgntSales.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769346` — `ItemChargeAssgntSales.SETRANGE("Document No.",SalesLine."Document No.");`
- **record_write** — IF (NOT ItemChargeAssgntSales.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769348` — `ItemChargeAssgntSales.DELETEALL;`

---

### Codeunit 80.DivideAmount

- Depth: 0
- Call path: Codeunit 80.DivideAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768499` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768509` — `TempVATAmountLine.GET("VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0);`
- **record_write** — IF (NOT TempVATAmountLineRemainder.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768515` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768601` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 80.DividePrepmtAmountLCY

- Depth: 0
- Call path: Codeunit 80.DividePrepmtAmountLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.FillInvPostingBuffer

- Depth: 0
- Call path: Codeunit 80.FillInvPostingBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 252 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
         (SalesLine."Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768286` — `GenPostingSetup.GET(SalesLine."Gen. Bus. Posting Group",SalesLine."Gen. Prod. Posting Group");`
- **record_validation** — IF (SalesSetup."Discount Posting" IN
         [SalesSetup."Discount Posting"::"Invoice Discounts",SalesSetup."Discount Posting"::"All Discounts"]) THEN → IF ((InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768310` — `GenPostingSetup.TESTFIELD("Sales Inv. Disc. Account");`
- **record_validation** — IF (SalesSetup."Discount Posting" IN
         [SalesSetup."Discount Posting"::"Line Discounts",SalesSetup."Discount Posting"::"All Discounts"]) THEN → IF ((InvPostingBuffer[1].Amount <> 0) OR
           (InvPostingBuffer[1]."Amount (ACY)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768336` — `GenPostingSetup.TESTFIELD("Sales Line Disc. Account");`
- **record_validation** — IF ((SalesLine.Type = SalesLine.Type::"G/L Account") OR (SalesLine.Type = SalesLine.Type::"Fixed Asset")) ELSE → IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768363` — `GenPostingSetup.TESTFIELD("Sales Credit Memo Account");`
- **record_validation** — IF ((SalesLine.Type = SalesLine.Type::"G/L Account") OR (SalesLine.Type = SalesLine.Type::"Fixed Asset")) ELSE → IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::"Credit Memo"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768371` — `GenPostingSetup.TESTFIELD("Sales Account");`

---

### Codeunit 80.FillPrepmtAdjInvPostingBuffer

- Depth: 0
- Call path: Codeunit 80.FillPrepmtAdjInvPostingBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.FinalizePostATO

- Depth: 0
- Call path: Codeunit 80.FinalizePostATO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 904 | READ | 1 |
| Table 904 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — IF (SalesLine.AsmToOrderExists(AsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771659` — `AsmHeader.TESTFIELD("Remaining Quantity (Base)",0);`
- **record_lookup** — IF (SalesLine.AsmToOrderExists(AsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771661` — `ATOLink.GET(AsmHeader."Document Type",AsmHeader."No.");`
- **record_write** — IF (SalesLine.AsmToOrderExists(AsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771662` — `ATOLink.DELETE;`

---

### Codeunit 80.FindCustLedgEntry

- Depth: 0
- Call path: Codeunit 80.FindCustLedgEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771338` — `CustLedgEntry.SETRANGE("Document Type",DocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771339` — `CustLedgEntry.SETRANGE("Document No.",DocNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771340` — `CustLedgEntry.FINDLAST;`

---

### Codeunit 80.FindTempItemChargeAssgntSales

- Depth: 0
- Call path: Codeunit 80.FindTempItemChargeAssgntSales
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771940` — `TempItemChargeAssgntSales.SETCURRENTKEY("Applies-to Doc. Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771941` — `TempItemChargeAssgntSales.SETRANGE("Document Line No.",SalesLineNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771942` — `EXIT(TempItemChargeAssgntSales.FINDSET);`

---

### Codeunit 80.GetATOItemLedgEntriesNotInvoiced

- Depth: 0
- Call path: Codeunit 80.GetATOItemLedgEntriesNotInvoiced
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 9 |
| Table 914 | READ | 1 |
| Table 32 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771708` — `ItemLedgEntryNotInvoiced.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771709` — `ItemLedgEntryNotInvoiced.DELETEALL;`
- **record_filter** — IF (PostedATOLink.FindLinksFromSalesLine(SalesLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771711-2771712` — `REPEAT
          ItemLedgEntry.SETCURRENTKEY("Document No.","Document Type","Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771713` — `ItemLedgEntry.SETRANGE("Document Type",ItemLedgEntry."Document Type"::"Sales Shipment");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771714` — `ItemLedgEntry.SETRANGE("Document No.",PostedATOLink."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771715` — `ItemLedgEntry.SETRANGE("Document Line No.",PostedATOLink."Document Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771716` — `ItemLedgEntry.SETRANGE("Assemble to Order",TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771717` — `ItemLedgEntry.SETRANGE("Completely Invoiced",FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771722` — `ItemLedgEntryNotInvoiced.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771727` — `EXIT(ItemLedgEntryNotInvoiced.FINDSET);`

---

### Codeunit 80.GetCountryCode

- Depth: 0
- Call path: Codeunit 80.GetCountryCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesLine."Shipment No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771766` — `SalesShipmentHeader.GET(SalesLine."Shipment No.");`
- **exit** — IF (SalesLine."Shipment No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771767-2771771` — `EXIT(
          GetCountryRegionCode(
            SalesLine."Sell-to Customer No.",
            SalesShipmentHeader."Ship-to Code",
            SalesShipmentHeader."Sell-to Country/Region Code"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771773-2771777` — `EXIT(
        GetCountryRegionCode(
          SalesLine."Sell-to Customer No.",
          SalesHeader."Ship-to Code",
          SalesHeader."Sell-to Country/Region Code"));`

---

### Codeunit 80.GetCountryRegionCode

- Depth: 0
- Call path: Codeunit 80.GetCountryRegionCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 222 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ShipToCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771785` — `ShipToAddress.GET(CustNo,ShipToCode);`
- **exit** — IF (ShipToCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771786` — `EXIT(ShipToAddress."Country/Region Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771788` — `EXIT(SellToCountryRegionCode);`

---

### Codeunit 80.GetCurrency

- Depth: 0
- Call path: Codeunit 80.GetCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768491` — `Currency.GET("Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768492` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Codeunit 80.GetGLSetup

- Depth: 0
- Call path: Codeunit 80.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771132` — `GLSetup.GET;`

---

### Codeunit 80.GetItem

- Depth: 0
- Call path: Codeunit 80.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770341` — `Item.GET("No.");`

---

### Codeunit 80.GetItemChargeLine

- Depth: 0
- Call path: Codeunit 80.GetItemChargeLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 37 | READ | 1 |
| Table 6661 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769675-2769680` — `WITH TempItemChargeAssgntSales DO BEGIN
        IF (ItemChargeSalesLine."Document Type" <> "Document Type") OR
           (ItemChargeSalesLine."Document No." <> "Document No.") OR
           (ItemChargeSalesLine."Line No." <> "Document Line No.")
        THEN BEGIN
          ItemChargeSalesLine.GET("Document Type","Document No.","Document Line No.");`
- **record_lookup** — IF (ItemChargeSalesLine."Shipment No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769686` — `SalesShptLine.GET(ItemChargeSalesLine."Shipment No.",ItemChargeSalesLine."Shipment Line No.");`
- **record_lookup** — IF (ItemChargeSalesLine."Return Receipt No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769691` — `ReturnReceiptLine.GET(ItemChargeSalesLine."Return Receipt No.",ItemChargeSalesLine."Return Receipt Line No.");`

---

### Codeunit 80.GetLineDataFromOrder

- Depth: 0
- Call path: Codeunit 80.GetLineDataFromOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770655-2770656` — `WITH SalesLine DO BEGIN
        SalesShptLine.GET("Shipment No.","Shipment Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770657` — `SalesOrderLine.GET("Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.");`

---

### Codeunit 80.GetLocation

- Depth: 0
- Call path: Codeunit 80.GetLocation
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
  - Evidence: `AllObjects.txt:2769882` — `Location.GET(LocationCode);`

---

### Codeunit 80.GetNextSalesline

- Depth: 0
- Call path: Codeunit 80.GetNextSalesline
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT SalesLinesProcessed) THEN → IF (SalesLine.NEXT = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770349` — `EXIT(FALSE);`
- **record_write** — IF (TempPrepaymentSalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770353` — `TempPrepaymentSalesLine.DELETE;`
- **exit** — IF (TempPrepaymentSalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770354` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770356` — `EXIT(TRUE);`

---

### Codeunit 80.GetOpenLinkedATOs

- Depth: 0
- Call path: Codeunit 80.GetOpenLinkedATOs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771555` — `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771556` — `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771562` — `TempAsmHeader.INSERT;`

---

### Codeunit 80.GetPrepmtDiffToLineAmount

- Depth: 0
- Call path: Codeunit 80.GetPrepmtDiffToLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770793-2770796` — `WITH TempPrepmtDeductLCYSalesLine DO
        IF SalesLine."Prepayment %" = 100 THEN
          IF GET(SalesLine."Document Type",SalesLine."Document No.",SalesLine."Line No.") THEN
            EXIT("Prepmt Amt to Deduct" - "Line Amount");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770797` — `EXIT(0);`

---

### Codeunit 80.GetQtyToInvoice

- Depth: 0
- Call path: Codeunit 80.GetQtyToInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Qty. to Invoice" > AllowedQtyToInvoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770645` — `EXIT(AllowedQtyToInvoice);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770646` — `EXIT("Qty. to Invoice");`

---

### Codeunit 80.GetSalesLineAdjCostLCY

- Depth: 0
- Call path: Codeunit 80.GetSalesLineAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — CASE (TRUE) = "Shipment No." <> '',"Return Receipt No." <> '' (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768926` — `EXIT(AdjCostLCY);`
- **exit** — CASE (TRUE) = QtyType = QtyType::General (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768928` — `EXIT(ROUND("Outstanding Quantity" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] → IF ("Qty. to Invoice" > "Qty. to Ship") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768932` — `EXIT(ROUND("Qty. to Ship" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768933` — `EXIT(ROUND("Qty. to Invoice" * "Unit Cost (LCY)"));`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] → IF ("Qty. to Invoice" > "Return Qty. to Receive") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768938` — `EXIT(ROUND("Return Qty. to Receive" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768939` — `EXIT(ROUND("Qty. to Invoice" * "Unit Cost (LCY)"));`

---

### Codeunit 80.GetSalesLines

- Depth: 0
- Call path: Codeunit 80.GetSalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.GetSalesLinesTemp

- Depth: 0
- Call path: Codeunit 80.GetSalesLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.GetSalesOrderLine

- Depth: 0
- Call path: Codeunit 80.GetSalesOrderLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770747` — `SalesShptLine.GET(SalesLine."Shipment No.",SalesLine."Shipment Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770748-2770750` — `SalesOrderLine.GET(
        SalesOrderLine."Document Type"::Order,
        SalesShptLine."Order No.",SalesShptLine."Order Line No.");`

---

### Codeunit 80.GetTrackingQuantities

- Depth: 0
- Call path: Codeunit 80.GetTrackingQuantities
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 2 |
| Table 337 | READ | 7 |
| Table 37 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — CASE (FunctionType) = FunctionType::CheckTrackingExists (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770050` — `TrackingSpecification.SETRANGE(Correction,FALSE);`
- **exit** — CASE (FunctionType) = FunctionType::CheckTrackingExists → IF (NOT TrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770052` — `EXIT(TRUE);`
- **record_filter** — CASE (FunctionType) = FunctionType::CheckTrackingExists (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770053` — `ReservEntry.SETFILTER("Serial No.",'<>%1','');`
- **exit** — CASE (FunctionType) = FunctionType::CheckTrackingExists → IF (NOT ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770055` — `EXIT(TRUE);`
- **record_filter** — CASE (FunctionType) = FunctionType::CheckTrackingExists (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770056` — `ReservEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (FunctionType) = FunctionType::CheckTrackingExists (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770057` — `ReservEntry.SETFILTER("Lot No.",'<>%1','');`
- **exit** — CASE (FunctionType) = FunctionType::CheckTrackingExists → IF (NOT ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770059` — `EXIT(TRUE);`

---

### Codeunit 80.HasInvtPickLine

- Depth: 0
- Call path: Codeunit 80.HasInvtPickLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771933` — `EXIT(NOT ISEMPTY);`

---

### Codeunit 80.HasQtyToAsm

- Depth: 0
- Call path: Codeunit 80.HasQtyToAsm
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (SalesLine."Qty. to Asm. to Order (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771695` — `EXIT(FALSE);`
- **exit** — IF (SalesLine."Qty. to Ship (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771697` — `EXIT(FALSE);`
- **exit** — IF (AsmHeader."Quantity to Assemble (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771699` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771700` — `EXIT(TRUE);`

---

### Codeunit 80.HasSpecificTracking

- Depth: 0
- Call path: Codeunit 80.HasSpecificTracking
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

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771916` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771918` — `ItemTrackingCode.GET(Item."Item Tracking Code");`
- **exit** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771919` — `EXIT(ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking");`

---

### Codeunit 80.IncrAmount

- Depth: 0
- Call path: Codeunit 80.IncrAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.Increment

- Depth: 0
- Call path: Codeunit 80.Increment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.InitPostATO

- Depth: 0
- Call path: Codeunit 80.InitPostATO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (SalesLine.AsmToOrderExists(AsmHeader)) THEN → IF (NOT HasQtyToAsm(SalesLine,AsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771593` — `EXIT;`

---

### Codeunit 80.InitProgressWindow

- Depth: 0
- Call path: Codeunit 80.InitProgressWindow
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.InsentifTmbhnLineAmtUpdToInsentifTmbhnAmtHdr

- Depth: 0
- Call path: Codeunit 80.InsentifTmbhnLineAmtUpdToInsentifTmbhnAmtHdr
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 36 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772301` — `SalesHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772302` — `SalesHeader.GET(RecSlsLine."Document Type", RecSlsLine."Document No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772304` — `SalesHeader.MODIFY;`

---

### Codeunit 80.InsertAssocOrderCharge

- Depth: 0
- Call path: Codeunit 80.InsertAssocOrderCharge
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.InsertedPrepmtVATBaseToDeduct

- Depth: 0
- Call path: Codeunit 80.InsertedPrepmtVATBaseToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770521` — `EXIT(PrepmtVATBaseToDeduct);`

---

### Codeunit 80.InsertICGenJnlLine

- Depth: 0
- Call path: Codeunit 80.InsertICGenJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 2 |
| Table 4 | READ | 1 |
| Table 410 | READ | 1 |
| Table 413 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770848` — `SalesHeader.TESTFIELD("Sell-to IC Partner Code",'');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770849` — `SalesHeader.TESTFIELD("Bill-to IC Partner Code",'');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770850` — `SalesLine.TESTFIELD("IC Partner Ref. Type",SalesLine."IC Partner Ref. Type"::"G/L Account");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770851` — `ICGLAccount.GET(SalesLine."IC Partner Reference");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770855` — `TempICGenJnlLine.VALIDATE("Posting Date",SalesHeader."Posting Date");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770862` — `TempICGenJnlLine.VALIDATE("Account Type",TempICGenJnlLine."Account Type"::"IC Partner");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770863` — `TempICGenJnlLine.VALIDATE("Account No.",SalesLine."IC Partner Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770873` — `TempICGenJnlLine.VALIDATE("Bal. Account Type",TempICGenJnlLine."Bal. Account Type"::"G/L Account");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770874` — `TempICGenJnlLine.VALIDATE("Bal. Account No.",SalesLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770878` — `Vend.SETRANGE("IC Partner Code",SalesLine."IC Partner Code");`
- **record_validation** — IF (Vend.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770880` — `TempICGenJnlLine.VALIDATE("Bal. Gen. Bus. Posting Group",Vend."Gen. Bus. Posting Group");`
- **record_validation** — IF (Vend.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770881` — `TempICGenJnlLine.VALIDATE("Bal. VAT Bus. Posting Group",Vend."VAT Bus. Posting Group");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770883` — `TempICGenJnlLine.VALIDATE("Bal. VAT Prod. Posting Group",SalesLine."VAT Prod. Posting Group");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770887` — `ICPartner.GET(SalesLine."IC Partner Code");`
- **record_lookup** — IF (ICPartner."Cost Distribution in LCY" AND (SalesLine."Currency Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770891` — `Currency.GET(SalesLine."Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770918` — `TempICGenJnlLine.VALIDATE(Amount);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770919` — `TempICGenJnlLine.INSERT;`

---

### Codeunit 80.InsertPrepmtAdjInvPostingBuf

- Depth: 0
- Call path: Codeunit 80.InsertPrepmtAdjInvPostingBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.InsertReturnEntryRelation

- Depth: 0
- Call path: Codeunit 80.InsertReturnEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769918` — `TempTrackingSpecificationInv.RESET;`
- **record_write** — IF (TempTrackingSpecificationInv.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769924` — `TempTrackingSpecificationInv.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769927` — `TempHandlingSpecification.RESET;`
- **record_write** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769935` — `ItemEntryRelation.INSERT;`
- **record_write** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769937` — `TempHandlingSpecification.DELETEALL;`
- **exit** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769938` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769940` — `EXIT(ItemLedgShptEntryNo);`

---

### Codeunit 80.InsertShptEntryRelation

- Depth: 0
- Call path: Codeunit 80.InsertShptEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769889` — `TempTrackingSpecificationInv.RESET;`
- **record_write** — IF (TempTrackingSpecificationInv.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769895` — `TempTrackingSpecificationInv.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769898` — `TempHandlingSpecification.RESET;`
- **record_write** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769906` — `ItemEntryRelation.INSERT;`
- **record_write** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769908` — `TempHandlingSpecification.DELETEALL;`
- **exit** — IF (TempHandlingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769909` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769911` — `EXIT(ItemLedgShptEntryNo);`

---

### Codeunit 80.InsertTempSKU

- Depth: 0
- Call path: Codeunit 80.InsertTempSKU
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.InsertTrackingSpecification

- Depth: 0
- Call path: Codeunit 80.InsertTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770099` — `TempTrackingSpecification.RESET;`
- **record_write** — IF (TempTrackingSpecification.FINDSET) THEN → IF (TempTrackingSpecification."Buffer Status" = TempTrackingSpecification."Buffer Status"::MODIFY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770108` — `TrackingSpecification.MODIFY`
- **record_write** — IF (TempTrackingSpecification.FINDSET) THEN → IF (TempTrackingSpecification."Buffer Status" = TempTrackingSpecification."Buffer Status"::MODIFY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770110` — `TrackingSpecification.INSERT;`
- **record_write** — IF (TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770112` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 80.InsertValueEntryRelation

- Depth: 0
- Call path: Codeunit 80.InsertValueEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6508 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770122` — `TempValueEntryRelation.RESET;`
- **record_write** — IF (TempValueEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770126` — `ValueEntryRelation.INSERT;`
- **record_write** — IF (TempValueEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770128` — `TempValueEntryRelation.DELETEALL;`

---

### Codeunit 80.InsUpdSalesItemCustRegister

- Depth: 0
- Call path: Codeunit 80.InsUpdSalesItemCustRegister
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | READ | 1 |
| Table 27 | READ | 1 |
| Table 50016 | READ | 1 |
| Table 50016 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (PItemNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772499` — `EXIT;`
- **record_write** — IF (LModeInsert) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772572` — `LSalesItem.INSERT`
- **record_write** — IF (LModeInsert) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772574` — `LSalesItem.MODIFY;`

---

### Codeunit 80.InvoiceRounding

- Depth: 0
- Call path: Codeunit 80.InvoiceRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 92 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768716` — `Currency.TESTFIELD("Invoice Rounding Precision");`
- **record_lookup** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768726` — `CustPostingGr.GET(SalesHeader."Customer Posting Group");`
- **record_validation** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768727` — `CustPostingGr.TESTFIELD("Invoice Rounding Account");`

---

### Codeunit 80.IsAuthorized

- Depth: 0
- Call path: Codeunit 80.IsAuthorized
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771363` — `EXIT(TransactionLogEntryNo <> 0);`

---

### Codeunit 80.IsEndLoopForShippedNotInvoiced

- Depth: 0
- Call path: Codeunit 80.IsEndLoopForShippedNotInvoiced
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 2 |
| Table 32 | READ | 1 |
| Table 336 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (TrackingSpecificationExists) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771481` — `EXIT(InvoicingTrackingSpecification.NEXT = 0);`
- **exit** — IF (HasATOShippedNotInvoiced) THEN → IF (NOT HasATOShippedNotInvoiced) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771486` — `EXIT(NOT SalesShptLine.FINDSET OR (ABS(RemQtyToBeInvoiced) <= ABS(SalesLine."Qty. to Ship")));`
- **exit** — IF (HasATOShippedNotInvoiced) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771487` — `EXIT(ABS(RemQtyToBeInvoiced) <= ABS(SalesLine."Qty. to Ship"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771490` — `EXIT((SalesShptLine.NEXT = 0) OR (ABS(RemQtyToBeInvoiced) <= ABS(SalesLine."Qty. to Ship")));`

---

### Codeunit 80.IsOnlinePayment

- Depth: 0
- Call path: Codeunit 80.IsOnlinePayment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771348` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771349` — `EXIT(FALSE);`

---

### Codeunit 80.ItemLedgerEntryExist

- Depth: 0
- Call path: Codeunit 80.ItemLedgerEntryExist
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771382` — `EXIT(HasItemLedgerEntry);`

---

### Codeunit 80.LockTables

- Depth: 0
- Call path: Codeunit 80.LockTables
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 17 | READ | 1 |

---

### Codeunit 80.MAX

- Depth: 0
- Call path: Codeunit 80.MAX
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (number1 > number2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771261` — `EXIT(number1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771262` — `EXIT(number2);`

---

### Codeunit 80.MergeSaleslines

- Depth: 0
- Call path: Codeunit 80.MergeSaleslines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770808` — `MergedSalesline.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770817` — `MergedSalesline.INSERT;`

---

### Codeunit 80.OnlyAssgntPosting

- Depth: 0
- Call path: Codeunit 80.OnlyAssgntPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769716` — `SalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769717` — `SalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769718` — `SalesLine.SETRANGE(Type,SalesLine.Type::"Charge (Item)");`
- **record_calculation** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769720-2769721` — `REPEAT
            SalesLine.CALCFIELDS("Qty. Assigned");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769729` — `TempItemChargeAssgntSales.SETCURRENTKEY("Applies-to Doc. Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769730` — `TempItemChargeAssgntSales.SETFILTER("Applies-to Doc. Type",'<>%1',"Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769731` — `SalesLine.SETRANGE(Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769732` — `SalesLine.SETRANGE("Quantity Invoiced");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769733` — `SalesLine.SETFILTER("Qty. to Assign",'<>0');`
- **record_filter** — IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769735-2769736` — `REPEAT
            TempItemChargeAssgntSales.SETRANGE("Document Line No.",SalesLine."Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769737` — `ItemChargeAssgntOnly := NOT TempItemChargeAssgntSales.ISEMPTY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769742` — `EXIT(ItemChargeAssgntOnly);`

---

### Codeunit 80.PostAssocItemJnlLine

- Depth: 0
- Call path: Codeunit 80.PostAssocItemJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |
| Table 39 | READ | 1 |
| Table 121 | REF | 1 |
| Table 39 | REF | 1 |
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768136-2768138` — `PurchOrderHeader.GET(
        PurchOrderHeader."Document Type"::Order,
        SalesLine."Purchase Order No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768139-2768141` — `PurchOrderLine.GET(
        PurchOrderLine."Document Type"::Order,
        SalesLine."Purchase Order No.",SalesLine."Purch. Order Line No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768161` — `ItemJnlLine."Entry/Exit Point" := PurchOrderLine."Entry Point";`
- **record_write** — IF (PurchOrderLine."Job No." = '') THEN → IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768224` — `ItemEntryRelation.INSERT;`
- **exit** — IF (PurchOrderLine."Job No." = '') THEN → IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768226` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768230` — `EXIT(ItemJnlLine."Item Shpt. Entry No.");`

---

### Codeunit 80.PostATO

- Depth: 0
- Call path: Codeunit 80.PostATO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 914 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (SalesLine.AsmToOrderExists(AsmHeader)) THEN → IF (NOT HasQtyToAsm(SalesLine,AsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771617` — `EXIT;`
- **exit** — IF (SalesLine.AsmToOrderExists(AsmHeader)) THEN → IF (AsmHeader."Remaining Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771619` — `EXIT;`
- **record_write** — IF (SalesLine.AsmToOrderExists(AsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771634` — `PostedATOLink.INSERT;`
- **record_write** — IF (SalesLine.AsmToOrderExists(AsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771637` — `TempPostedATOLink.INSERT;`

---

### Codeunit 80.PostATOAssocItemJnlLine

- Depth: 0
- Call path: Codeunit 80.PostATOAssocItemJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.PostBalanceEntry

- Depth: 0
- Call path: Codeunit 80.PostBalanceEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771299` — `CustLedgEntry.CALCFIELDS(Amount);`

---

### Codeunit 80.PostCustomerEntry

- Depth: 0
- Call path: Codeunit 80.PostCustomerEntry
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.PostICGenJnl

- Depth: 0
- Call path: Codeunit 80.PostICGenJnl
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770927` — `TempICGenJnlLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770928` — `TempICGenJnlLine.SETFILTER(Amount,'<>%1',0);`

---

### Codeunit 80.PostInsentifTambahanEntry

- Depth: 0
- Call path: Codeunit 80.PostInsentifTambahanEntry
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.PostItemCharge

- Depth: 0
- Call path: Codeunit 80.PostItemCharge
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.PostItemChargePerOrder

- Depth: 0
- Call path: Codeunit 80.PostItemChargePerOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767890-2767891` — `WITH TempItemChargeAssgntSales DO BEGIN
        SalesLine.TESTFIELD("Job No.",'');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767892` — `SalesLine.TESTFIELD("Allow Item Charge Assignment",TRUE);`

---

### Codeunit 80.PostItemChargePerRetRcpt

- Depth: 0
- Call path: Codeunit 80.PostItemChargePerRetRcpt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6661 | READ | 1 |
| Table 6661 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (NOT ReturnRcptLine.GET(
           TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAssgntSales."Applies-to Doc. Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768087` — `ERROR(Text013);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768088` — `ReturnRcptLine.TESTFIELD("Job No.",'');`
- **error** — IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) ELSE → IF (NOT ItemTrackingMgt.CollectItemEntryRelation(TempItemLedgEntry,
             DATABASE::"Return Receipt Line",0,ReturnRcptLine."Document No.",
             '',0,ReturnRcptLine."Line No.",ReturnRcptLine."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768100` — `ERROR(Text040);`
- **record_lookup** — IF (DistributeCharge) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768104` — `TempItemLedgEntry.FINDSET;`

---

### Codeunit 80.PostItemChargePerShpt

- Depth: 0
- Call path: Codeunit 80.PostItemChargePerShpt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 111 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (NOT SalesShptLine.GET(
           TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAssgntSales."Applies-to Doc. Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768027` — `ERROR(Text013);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768028` — `SalesShptLine.TESTFIELD("Job No.",'');`
- **error** — IF (SalesShptLine."Item Shpt. Entry No." <> 0) ELSE → IF (NOT ItemTrackingMgt.CollectItemEntryRelation(TempItemLedgEntry,
             DATABASE::"Sales Shipment Line",0,SalesShptLine."Document No.",
             '',0,SalesShptLine."Line No.",-SalesShptLine."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768040` — `ERROR(Text040);`
- **record_lookup** — IF (DistributeCharge) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768044` — `TempItemLedgEntry.FINDSET;`

---

### Codeunit 80.PostItemJnlLine

- Depth: 0
- Call path: Codeunit 80.PostItemJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767669` — `ItemJnlLine."Entry/Exit Point" := "Exit Point";`
- **record_write** — IF (NOT JobContractLine) THEN → IF (PostWhseJnlLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767837` — `TempWhseTrackingSpecification.DELETEALL;`
- **record_filter** — IF (NOT JobContractLine) THEN → IF ((Type = Type::Item) AND SalesHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767842-2767843` — `TempItemChargeAssgntSales.SETCURRENTKEY(
              "Applies-to Doc. Type","Applies-to Doc. No.","Applies-to Doc. Line No.");`
- **record_filter** — IF (NOT JobContractLine) THEN → IF ((Type = Type::Item) AND SalesHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767844` — `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. Type","Document Type");`
- **record_filter** — IF (NOT JobContractLine) THEN → IF ((Type = Type::Item) AND SalesHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767845` — `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. No.","Document No.");`
- **record_filter** — IF (NOT JobContractLine) THEN → IF ((Type = Type::Item) AND SalesHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767846` — `TempItemChargeAssgntSales.SETRANGE("Applies-to Doc. Line No.","Line No.");`
- **record_calculation** — IF (NOT JobContractLine) THEN → IF ((Type = Type::Item) AND SalesHeader.Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767851` — `ItemChargeSalesLine.CALCFIELDS("Qty. Assigned");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767864` — `EXIT(ItemJnlLine."Item Shpt. Entry No.");`

---

### Codeunit 80.PostJobContractLine

- Depth: 0
- Call path: Codeunit 80.PostJobContractLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF (SalesLine."Job Contract Entry No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770825` — `EXIT;`
- **record_validation** — IF ((SalesHeader."Document Type" <> SalesHeader."Document Type"::Invoice) AND
         (SalesHeader."Document Type" <> SalesHeader."Document Type"::"Credit Memo")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770829` — `SalesLine.TESTFIELD("Job Contract Entry No.",0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770831` — `SalesLine.TESTFIELD("Job No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770832` — `SalesLine.TESTFIELD("Job Task No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770839` — `EXIT(JobPostLine.PostInvoiceContractLine(SalesHeader,SalesLine));`

---

### Codeunit 80.PostStampDutyEntry

- Depth: 0
- Call path: Codeunit 80.PostStampDutyEntry
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.PostWhseShptLines

- Depth: 0
- Call path: Codeunit 80.PostWhseShptLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771748` — `SalesShptLine2.TESTFIELD(Quantity,TotalSalesShptLineQty);`

---

### Codeunit 80.ReopenAsmOrders

- Depth: 0
- Call path: Codeunit 80.ReopenAsmOrders
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |
| Table 900 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (TempAsmHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771572-2771573` — `REPEAT
          AsmHeader.GET(TempAsmHeader."Document Type",TempAsmHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771575` — `AsmHeader.MODIFY;`

---

### Codeunit 80.ReverseAmount

- Depth: 0
- Call path: Codeunit 80.ReverseAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.RoundAmount

- Depth: 0
- Call path: Codeunit 80.RoundAmount
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.RunGenJnlPostLine

- Depth: 0
- Call path: Codeunit 80.RunGenJnlPostLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769253` — `EXIT(GenJnlPostLine.RunWithCheck(GenJnlLine));`

---

### Codeunit 80.SaveInvoiceSpecification

- Depth: 0
- Call path: Codeunit 80.SaveInvoiceSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770074` — `TempInvoicingSpecification.RESET;`
- **record_lookup** — IF (TempInvoicingSpecification.FINDSET) THEN → IF (NOT TempTrackingSpecification.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770081` — `TempTrackingSpecification.GET(TempInvoicingSpecification."Entry No.");`
- **record_write** — IF (TempInvoicingSpecification.FINDSET) THEN → IF (NOT TempTrackingSpecification.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770088` — `TempTrackingSpecification.MODIFY;`
- **record_write** — IF (TempInvoicingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770091` — `TempInvoicingSpecification.DELETEALL;`

---

### Codeunit 80.SaveTempWhseSplitSpec

- Depth: 0
- Call path: Codeunit 80.SaveTempWhseSplitSpec
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770187` — `TempWhseSplitSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770188` — `TempWhseSplitSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770196` — `TempWhseSplitSpecification.INSERT;`

---

### Codeunit 80.SendEmailFP

- Depth: 0
- Call path: Codeunit 80.SendEmailFP
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 2 |
| Table 309 | READ | 8 |
| Table 409 | READ | 1 |
| Table 91 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (StartDate > D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772013` — `SMTPMailSetup.FIND('-');`
- **record_filter** — IF (StartDate > D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772018` — `NoSeriesLine.RESET;`
- **record_filter** — IF (StartDate > D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772019` — `NoSeriesLine.SETCURRENTKEY("Series Code","Starting Date");`
- **record_filter** — IF (StartDate > D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772020` — `NoSeriesLine.SETRANGE("Series Code",NoSeriesCode);`
- **record_filter** — IF (StartDate > D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772021` — `NoSeriesLine.SETRANGE("Starting Date",0D,StartDate);`
- **record_filter** — IF (StartDate > D) THEN → IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772023` — `NoSeriesLine.RESET;`
- **record_filter** — IF (StartDate > D) THEN → IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772024` — `NoSeriesLine.SETRANGE("Starting Date",NoSeriesLine."Starting Date");`
- **record_filter** — IF (StartDate > D) THEN → IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772025` — `NoSeriesLine.SETRANGE("Series Code",NoSeriesCode);`
- **record_filter** — IF (StartDate > D) THEN → IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772026` — `NoSeriesLine.SETRANGE(Open,TRUE);`
- **record_filter** — IF (StartDate > D) THEN → IF (MaxNoSeries <> '') THEN → IF ((int_maxseries - int_taxseries) = 5000) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772064` — `NoSeries.RESET;`
- **record_filter** — IF (StartDate > D) THEN → IF (MaxNoSeries <> '') THEN → IF ((int_maxseries - int_taxseries) = 5000) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772065` — `NoSeries.SETFILTER(Code, NoSeriesCode);`
- **record_filter** — IF (StartDate > D) THEN → IF (MaxNoSeries <> '') THEN → IF ((int_maxseries - int_taxseries) = 5000) THEN → IF (NoSeries.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772068` — `UserSetup.RESET;`
- **record_filter** — IF (StartDate > D) THEN → IF (MaxNoSeries <> '') THEN → IF ((int_maxseries - int_taxseries) = 5000) THEN → IF (NoSeries.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772069` — `UserSetup.SETFILTER("User ID", NoSeries."User ID (Email Notification)");`

---

### Codeunit 80.SetInvBayangan

- Depth: 0
- Call path: Codeunit 80.SetInvBayangan
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772761` — `EXIT (VATBusPostGroup IN ['BATAM']);`

---

### Codeunit 80.SetItemEntryRelation

- Depth: 0
- Call path: Codeunit 80.SetItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 2 |
| Table 6507 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (TrackingSpecificationExists) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771496` — `ItemEntryRelation.GET(InvoicingTrackingSpecification."Item Ledger Entry No.");`
- **record_lookup** — IF (TrackingSpecificationExists) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771497` — `SalesShptLine.GET(ItemEntryRelation."Source ID",ItemEntryRelation."Source Ref. No.");`
- **record_lookup** — IF (TrackingSpecificationExists) ELSE → IF (HasATOShippedNotInvoiced) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771501` — `SalesShptLine.GET(ItemLedgEntryNotInvoiced."Document No.",ItemLedgEntryNotInvoiced."Document Line No.");`

---

### Codeunit 80.SetPostingDate

- Depth: 0
- Call path: Codeunit 80.SetPostingDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.SetWhseJnlRegisterCU

- Depth: 0
- Call path: Codeunit 80.SetWhseJnlRegisterCU
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.SetWhseRcptHeader

- Depth: 0
- Call path: Codeunit 80.SetWhseRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770309` — `TempWhseRcptHeader.INSERT;`

---

### Codeunit 80.SetWhseShptHeader

- Depth: 0
- Call path: Codeunit 80.SetWhseShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770316` — `TempWhseShptHeader.INSERT;`

---

### Codeunit 80.ShouldPostWhseJnlLine

- Depth: 0
- Call path: Codeunit 80.ShouldPostWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((("Document Type" IN ["Document Type"::Invoice,"Document Type"::"Credit Memo"]) AND
            Location."Directed Put-away and Pick") OR
           (Location."Bin Mandatory" AND NOT (WhseShip OR WhseReceive OR InvtPickPutaway OR "Drop Shipment"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767875` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2767877` — `EXIT(FALSE);`

---

### Codeunit 80.SlsChrgLineAmtUpdToSlsChrgAmtHdr

- Depth: 0
- Call path: Codeunit 80.SlsChrgLineAmtUpdToSlsChrgAmtHdr
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 36 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772184` — `SalesHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772185` — `SalesHeader.GET(RecSlsLine."Document Type", RecSlsLine."Document No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772187` — `SalesHeader.MODIFY;`

---

### Codeunit 80.SortLines

- Depth: 0
- Call path: Codeunit 80.SortLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — IF (GLSetup.OptimGLEntLockForMultiuserEnv) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771356` — `SalesLine.SETCURRENTKEY("Document Type","Document No.",Type,"No.")`
- **record_filter** — IF (GLSetup.OptimGLEntLockForMultiuserEnv) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771358` — `SalesLine.SETCURRENTKEY("Document Type","Document No.","Line No.")`

---

### Codeunit 80.SumSalesLines

- Depth: 0
- Call path: Codeunit 80.SumSalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.SumSalesLines2

- Depth: 0
- Call path: Codeunit 80.SumSalesLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 37 | READ | 4 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768856` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768860` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768862` — `OldSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768863` — `OldSalesLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertSalesLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768904` — `NewSalesLine.INSERT;`

---

### Codeunit 80.SumSalesLinesTemp

- Depth: 0
- Call path: Codeunit 80.SumSalesLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.SynchBOMSerialNo

- Depth: 0
- Call path: Codeunit 80.SynchBOMSerialNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 10 |
| Table 5941 | READ | 1 |
| Table 5941 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ServItemTmpCmp3.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771055` — `EXIT;`
- **exit** — IF (NOT ServItemTmp3.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771058` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771060` — `TempSalesShipMntLine.DELETEALL;`
- **exit** — IF (NOT TempSalesShipMntLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771069` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771071` — `ServItemTmp3.SETCURRENTKEY("Sales/Serv. Shpt. Document No.","Sales/Serv. Shpt. Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771073` — `ItemLedgEntry.SETCURRENTKEY("Document No.","Document Type","Document Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771077` — `ServItemTmpCmp4.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771078` — `ServItemTmp3.SETRANGE("Sales/Serv. Shpt. Document No.",TempSalesShipMntLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771079` — `ServItemTmp3.SETRANGE("Sales/Serv. Shpt. Line No.",TempSalesShipMntLine."Line No.");`
- **record_filter** — IF (ServItemTmp3.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771081-2771082` — `REPEAT
            ServItemTmpCmp3.SETRANGE(Active,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771083` — `ServItemTmpCmp3.SETRANGE("Parent Service Item No.",ServItemTmp3."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771088` — `ServItemTmpCmp4.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771091` — `ItemLedgEntry.SETRANGE("Document No.",TempSalesShipMntLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771092` — `ItemLedgEntry.SETRANGE("Document Type",ItemLedgEntry."Document Type"::"Sales Shipment");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771093` — `ItemLedgEntry.SETRANGE("Document Line No.",TempSalesShipMntLine."Line No.");`
- **record_lookup** — IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771096` — `ItemLedgEntry2.GET(ItemLedgEntry."Entry No.");`
- **record_filter** — IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771105` — `ItemLedgEntry2.SETRANGE("Entry No.",ItemLedgEntry2."Entry No.",ItemLedgEntry2."Entry No." + ChildCount - 1);`
- **record_write** — IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771109` — `TempItemLedgEntry2.INSERT;`
- **record_filter** — IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771111-2771117` — `REPEAT
            IF ServItemCompLocal.GET(
                 ServItemTmpCmp4.Active,
                 ServItemTmpCmp4."Parent Service Item No.",
                 ServItemTmpCmp4."Line No.")
            THEN BEGIN
              TempItemLedgEntry2.SETRANGE("Item No.",ServItemCompLocal."No.");`
- **record_lookup** — IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771111-2771117` — `REPEAT
            IF ServItemCompLocal.GET(
                 ServItemTmpCmp4.Active,
                 ServItemTmpCmp4."Parent Service Item No.",
                 ServItemTmpCmp4."Line No.")
            THEN BEGIN
              TempItemLedgEntry2.SETRANGE("Item No.",ServItemCompLocal."No.");`
- **record_write** — IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) THEN → IF (TempItemLedgEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771120` — `ServItemCompLocal.MODIFY;`
- **record_write** — IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) THEN → IF (TempItemLedgEntry2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771121` — `TempItemLedgEntry2.DELETE;`

---

### Codeunit 80.TestDeleteHeader

- Depth: 0
- Call path: Codeunit 80.TestDeleteHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 230 | READ | 1 |
| Table 242 | READ | 1 |
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768952` — `SalesSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768954` — `SourceCodeSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768955` — `SourceCodeSetup.TESTFIELD("Deleted Document");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768956` — `SourceCode.GET(SourceCodeSetup."Deleted Document");`

---

### Codeunit 80.TestGetShipmentPPmtAmtToDeduct

- Depth: 0
- Call path: Codeunit 80.TestGetShipmentPPmtAmtToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 37 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770946` — `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770947` — `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770948` — `SalesLine2.SETFILTER(Quantity,'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770949` — `SalesLine2.SETFILTER("Qty. to Invoice",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770950` — `SalesLine2.SETFILTER("Shipment No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770951` — `SalesLine2.SETFILTER("Prepmt Amt to Deduct",'<>0');`
- **exit** — IF (SalesLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770953` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770954` — `SalesLine2.SETRANGE("Prepmt Amt to Deduct");`
- **record_lookup** — IF (SalesLine2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770957-2770959` — `REPEAT
          IF SalesShptLine.GET(SalesLine2."Shipment No.",SalesLine2."Shipment Line No.") THEN BEGIN
            TempSalesLine3 := SalesLine2;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770960` — `TempSalesLine3.INSERT;`
- **record_write** — IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770969` — `TempTotalSalesLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770974` — `TempTotalSalesLine.MODIFY;`
- **record_lookup** — IF (TempSalesLine3.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770979-2770985` — `REPEAT
          IF TempSalesShptLine.GET(TempSalesLine3."Shipment No.",TempSalesLine3."Shipment Line No.") THEN BEGIN
            IF SalesLine2.GET(TempSalesLine3."Document Type"::Order,TempSalesShptLine."Order No.",TempSalesShptLine."Order Line No.") THEN
              IF TempTotalSalesLine.GET(
                   TempSalesLine3."Document Type"::Order,TempSalesShptLine."Order No.",TempSalesShptLine."Order Line No.")
              THEN BEGIN
                MaxAmtToDeduct := SalesLine2."Prepmt. Amt. Inv." - SalesLine2."Prepmt Amt Deducted";`
- **error** — IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770988` — `ERROR(STRSUBSTNO(Text050,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`
- **error** — IF ((TempTotalSalesLine."Qty. to Invoice" = SalesLine2.Quantity - SalesLine2."Quantity Invoiced") AND
                   (TempTotalSalesLine."Prepmt Amt to Deduct" <> MaxAmtToDeduct)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770993` — `ERROR(STRSUBSTNO(Text051,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`

---

### Codeunit 80.TransferReservFromPurchLine

- Depth: 0
- Call path: Codeunit 80.TransferReservFromPurchLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 9 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (QtyToBeShippedBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770265` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770267-2770269` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770270` — `ReservEntry.SETRANGE("Source ID",SalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770271` — `ReservEntry.SETRANGE("Source Ref. No.",SalesLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770272` — `ReservEntry.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770273` — `ReservEntry.SETRANGE("Source Subtype",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770274` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770275` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770276` — `ReservEntry.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770279` — `TempTrackingSpecification2.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_lookup** — IF (TempTrackingSpecification2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770286` — `TempTrackingSpecification2.FINDSET;`
- **error** — IF (TempTrackingSpecification2.ISEMPTY) ELSE → IF (-TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770288` — `ERROR(Text043);`
- **error** — IF (TempTrackingSpecification2.ISEMPTY) ELSE → IF (RemainingQuantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770297` — `ERROR(Text044);`

---

### Codeunit 80.TransferReservToItemJnlLine

- Depth: 0
- Call path: Codeunit 80.TransferReservToItemJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (QtyToBeShippedBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770204` — `EXIT;`
- **record_filter** — IF (NOT SalesOrderLine."Drop Shipment") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770219` — `TempTrackingSpecification2.RESET;`
- **record_filter** — IF (NOT SalesOrderLine."Drop Shipment") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770220` — `TempTrackingSpecification2.SETRANGE("Source Type",DATABASE::"Purchase Line");`
- **record_filter** — IF (NOT SalesOrderLine."Drop Shipment") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770221` — `TempTrackingSpecification2.SETRANGE("Source Subtype",1);`
- **record_filter** — IF (NOT SalesOrderLine."Drop Shipment") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770222` — `TempTrackingSpecification2.SETRANGE("Source ID",SalesOrderLine."Purchase Order No.");`
- **record_filter** — IF (NOT SalesOrderLine."Drop Shipment") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770223` — `TempTrackingSpecification2.SETRANGE("Source Batch Name",'');`
- **record_filter** — IF (NOT SalesOrderLine."Drop Shipment") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770224` — `TempTrackingSpecification2.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — IF (NOT SalesOrderLine."Drop Shipment") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770225` — `TempTrackingSpecification2.SETRANGE("Source Ref. No.",SalesOrderLine."Purch. Order Line No.");`
- **record_lookup** — IF (NOT SalesOrderLine."Drop Shipment") ELSE → IF (TempTrackingSpecification2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770237` — `TempTrackingSpecification2.FINDSET;`
- **error** — IF (NOT SalesOrderLine."Drop Shipment") ELSE → IF (TempTrackingSpecification2.ISEMPTY) ELSE → IF (TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2770239` — `ERROR(Text043);`

---

### Codeunit 80.UpdateAssocLines

- Depth: 0
- Call path: Codeunit 80.UpdateAssocLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768266-2768268` — `PurchOrderLine.GET(
        PurchOrderLine."Document Type"::Order,
        SalesOrderLine."Purchase Order No.",SalesOrderLine."Purch. Order Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768271` — `PurchOrderLine.MODIFY;`

---

### Codeunit 80.UpdateAssocOrder

- Depth: 0
- Call path: Codeunit 80.UpdateAssocOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |
| Table 39 | READ | 1 |
| Table 38 | WRITE | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768237` — `DropShipPostBuffer.RESET;`
- **exit** — IF (DropShipPostBuffer.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768239` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768241` — `DropShipPostBuffer.FINDSET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768242-2768246` — `REPEAT
        IF PurchOrderHeader."No." <> DropShipPostBuffer."Order No." THEN BEGIN
          PurchOrderHeader.GET(
            PurchOrderHeader."Document Type"::Order,
            DropShipPostBuffer."Order No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768249` — `PurchOrderHeader.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768252-2768254` — `PurchOrderLine.GET(
          PurchOrderLine."Document Type"::Order,
          DropShipPostBuffer."Order No.",DropShipPostBuffer."Order Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768259` — `PurchOrderLine.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2768261` — `DropShipPostBuffer.DELETEALL;`

---

### Codeunit 80.UpdateBlanketOrderLine

- Depth: 0
- Call path: Codeunit 80.UpdateBlanketOrderLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 2 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::"Credit Memo"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769113` — `EXIT;`
- **record_validation** — IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND
         ((Ship AND (SalesLine."Qty. to Ship" <> 0)) OR
          (Receive AND (SalesLine."Return Qty. to Receive" <> 0)) OR
          (Invoice AND (SalesLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order",SalesLine."Blanket Order No.",
             SalesLine."Blanket Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769123` — `BlanketOrderSalesLine.TESTFIELD(Type,SalesLine.Type);`
- **record_validation** — IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND
         ((Ship AND (SalesLine."Qty. to Ship" <> 0)) OR
          (Receive AND (SalesLine."Return Qty. to Receive" <> 0)) OR
          (Invoice AND (SalesLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order",SalesLine."Blanket Order No.",
             SalesLine."Blanket Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769124` — `BlanketOrderSalesLine.TESTFIELD("No.",SalesLine."No.");`
- **record_validation** — IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND
         ((Ship AND (SalesLine."Qty. to Ship" <> 0)) OR
          (Receive AND (SalesLine."Return Qty. to Receive" <> 0)) OR
          (Invoice AND (SalesLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order",SalesLine."Blanket Order No.",
             SalesLine."Blanket Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769125` — `BlanketOrderSalesLine.TESTFIELD("Sell-to Customer No.",SalesLine."Sell-to Customer No.");`
- **record_validation** — IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND
         ((Ship AND (SalesLine."Qty. to Ship" <> 0)) OR
          (Receive AND (SalesLine."Return Qty. to Receive" <> 0)) OR
          (Invoice AND (SalesLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order",SalesLine."Blanket Order No.",
             SalesLine."Blanket Order Line No.")) THEN → IF (ModifyLine) THEN → IF ((BlanketOrderSalesLine.Quantity * BlanketOrderSalesLine."Quantity Shipped" < 0) OR
               (ABS(BlanketOrderSalesLine.Quantity) < ABS(BlanketOrderSalesLine."Quantity Shipped"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769200-2769203` — `BlanketOrderSalesLine.FIELDERROR(
                "Quantity Shipped",STRSUBSTNO(
                  Text018,
                  BlanketOrderSalesLine.FIELDCAPTION(Quantity)));`
- **record_validation** — IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND
         ((Ship AND (SalesLine."Qty. to Ship" <> 0)) OR
          (Receive AND (SalesLine."Return Qty. to Receive" <> 0)) OR
          (Invoice AND (SalesLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order",SalesLine."Blanket Order No.",
             SalesLine."Blanket Order Line No.")) THEN → IF (ModifyLine) THEN → IF ((BlanketOrderSalesLine."Quantity (Base)" *
                BlanketOrderSalesLine."Qty. Shipped (Base)" < 0) OR
               (ABS(BlanketOrderSalesLine."Quantity (Base)") <
                ABS(BlanketOrderSalesLine."Qty. Shipped (Base)"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769210-2769214` — `BlanketOrderSalesLine.FIELDERROR(
                "Qty. Shipped (Base)",
                STRSUBSTNO(
                  Text018,
                  BlanketOrderSalesLine.FIELDCAPTION("Quantity (Base)")));`
- **record_calculation** — IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND
         ((Ship AND (SalesLine."Qty. to Ship" <> 0)) OR
          (Receive AND (SalesLine."Return Qty. to Receive" <> 0)) OR
          (Invoice AND (SalesLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order",SalesLine."Blanket Order No.",
             SalesLine."Blanket Order Line No.")) THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769216` — `BlanketOrderSalesLine.CALCFIELDS("Reserved Qty. (Base)");`
- **record_validation** — IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND
         ((Ship AND (SalesLine."Qty. to Ship" <> 0)) OR
          (Receive AND (SalesLine."Return Qty. to Receive" <> 0)) OR
          (Invoice AND (SalesLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order",SalesLine."Blanket Order No.",
             SalesLine."Blanket Order Line No.")) THEN → IF (ModifyLine) THEN → IF (ABS(BlanketOrderSalesLine."Outstanding Qty. (Base)") <
               ABS(BlanketOrderSalesLine."Reserved Qty. (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769220-2769222` — `BlanketOrderSalesLine.FIELDERROR(
                "Reserved Qty. (Base)",
                Text019);`
- **record_write** — IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND
         ((Ship AND (SalesLine."Qty. to Ship" <> 0)) OR
          (Receive AND (SalesLine."Return Qty. to Receive" <> 0)) OR
          (Invoice AND (SalesLine."Qty. to Invoice" <> 0)))) THEN → IF (BlanketOrderSalesLine.GET(
             BlanketOrderSalesLine."Document Type"::"Blanket Order",SalesLine."Blanket Order No.",
             SalesLine."Blanket Order Line No.")) THEN → IF (ModifyLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769233` — `BlanketOrderSalesLine.MODIFY;`

---

### Codeunit 80.UpdateIncomingDocument

- Depth: 0
- Call path: Codeunit 80.UpdateIncomingDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.UpdateInsentifTambahanHdr

- Depth: 0
- Call path: Codeunit 80.UpdateInsentifTambahanHdr
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 37 | READ | 5 |
| Table 36 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772353` — `SalesHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772354` — `SalesHeader.GET(SlsHeader."Document Type", SlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772356` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772357` — `SalesLine.SETRANGE(SalesLine."Document Type", SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772358` — `SalesLine.SETFILTER(SalesLine."Document No.", SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772360` — `SalesLine.SETFILTER(SalesLine.Type, '<>%1', SalesLine.Type::" ");`
- **record_calculation** — IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772364` — `SalesLine.CALCSUMS(SalesLine."Insentif Tambahan Rem.Line Amt", SalesLine."Insentif Tambahan Inv.Line Amt");`
- **record_write** — IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772367` — `SalesHeader.MODIFY;`

---

### Codeunit 80.UpdateInvoicedQtyOnShipmentLine

- Depth: 0
- Call path: Codeunit 80.UpdateInvoicedQtyOnShipmentLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.UpdateItemChargeAssgnt

- Depth: 0
- Call path: Codeunit 80.UpdateItemChargeAssgnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5809 | READ | 1 |
| Table 5809 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769359-2769360` — `REPEAT
            ItemChargeAssgntSales.GET("Document Type","Document No.","Document Line No.","Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769365` — `ItemChargeAssgntSales.MODIFY;`

---

### Codeunit 80.UpdatePrepmtAmountInvBuf

- Depth: 0
- Call path: Codeunit 80.UpdatePrepmtAmountInvBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.UpdatePrepmtSalesLineWithRounding

- Depth: 0
- Call path: Codeunit 80.UpdatePrepmtSalesLineWithRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.UpdateQtyToBeInvoiced

- Depth: 0
- Call path: Codeunit 80.UpdateQtyToBeInvoiced
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.UpdateRemainingQtyToBeInvoiced

- Depth: 0
- Call path: Codeunit 80.UpdateRemainingQtyToBeInvoiced
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.UpdateSalesChargeAssgntLines

- Depth: 0
- Call path: Codeunit 80.UpdateSalesChargeAssgntLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5809 | READ | 17 |
| Table 5809 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769436` — `ItemChargeAssgntSales.SETRANGE("Document Type",SalesOrderLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769437` — `ItemChargeAssgntSales.SETRANGE("Document No.",SalesOrderLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769438` — `ItemChargeAssgntSales.SETRANGE("Document Line No.",SalesOrderLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769439` — `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. Type",ApplToDocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769440` — `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. No.",ApplToDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769441` — `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. Line No.",ApplToDocLineNo);`
- **record_write** — IF (ItemChargeAssgntSales.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769446` — `ItemChargeAssgntSales.MODIFY;`
- **record_filter** — IF (ItemChargeAssgntSales.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769448` — `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. Type");`
- **record_filter** — IF (ItemChargeAssgntSales.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769449` — `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. No.");`
- **record_filter** — IF (ItemChargeAssgntSales.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769450` — `ItemChargeAssgntSales.SETRANGE("Applies-to Doc. Line No.");`
- **record_calculation** — IF (ItemChargeAssgntSales.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769451` — `ItemChargeAssgntSales.CALCSUMS("Qty. to Assign");`
- **record_filter** — IF (ItemChargeAssgntSales.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769454` — `TempItemChargeAssgntSales2.SETRANGE("Document Type",TempItemChargeAssgntSales."Document Type");`
- **record_filter** — IF (ItemChargeAssgntSales.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769455` — `TempItemChargeAssgntSales2.SETRANGE("Document No.",TempItemChargeAssgntSales."Document No.");`
- **record_filter** — IF (ItemChargeAssgntSales.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769456` — `TempItemChargeAssgntSales2.SETRANGE("Document Line No.",TempItemChargeAssgntSales."Document Line No.");`
- **record_calculation** — IF (ItemChargeAssgntSales.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769457` — `TempItemChargeAssgntSales2.CALCSUMS("Qty. to Assign");`
- **record_write** — IF (ItemChargeAssgntSales.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769470` — `ItemChargeAssgntSales.MODIFY;`

---

### Codeunit 80.UpdateSalesHeader

- Depth: 0
- Call path: Codeunit 80.UpdateSalesHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | WRITE | 1 |
| Table 114 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — CASE (GenJnlLineDocType) = GenJnlLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771212` — `SalesInvHeader.MODIFY;`
- **record_write** — CASE (GenJnlLineDocType) = GenJnlLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771218` — `SalesCrMemoHeader.MODIFY;`

---

### Codeunit 80.UpdateSalesInvoiceCreditMemo

- Depth: 0
- Call path: Codeunit 80.UpdateSalesInvoiceCreditMemo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 1 |
| Table 113 | READ | 5 |
| Table 114 | READ | 1 |
| Table 115 | READ | 5 |
| Table 5802 | READ | 10 |

**Source-level effects by branch**

- **record_filter** — CASE (PType) = PType::Invoice → IF (LSalesInvHeader.GET(PDocNo)) THEN → IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772617` — `LValEntry.RESET;`
- **record_filter** — CASE (PType) = PType::Invoice → IF (LSalesInvHeader.GET(PDocNo)) THEN → IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772618` — `LValEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — CASE (PType) = PType::Invoice → IF (LSalesInvHeader.GET(PDocNo)) THEN → IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772619` — `LValEntry.SETFILTER("Document No.",LSalesInvHeader."No.");`
- **record_filter** — CASE (PType) = PType::Invoice → IF (LSalesInvHeader.GET(PDocNo)) THEN → IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772621` — `LValEntry.SETRANGE("Document Line No.",PLineNo);`
- **record_filter** — CASE (PType) = PType::Invoice → IF (LSalesInvHeader.GET(PDocNo)) THEN → IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772631` — `LSalesInvLine.RESET;`
- **record_filter** — CASE (PType) = PType::Invoice → IF (LSalesInvHeader.GET(PDocNo)) THEN → IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772632` — `LSalesInvLine.SETCURRENTKEY("Document No.",Type,"No.");`
- **record_filter** — CASE (PType) = PType::Invoice → IF (LSalesInvHeader.GET(PDocNo)) THEN → IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772633` — `LSalesInvLine.SETFILTER("Document No.",LSalesInvHeader."No.");`
- **record_filter** — CASE (PType) = PType::Invoice → IF (LSalesInvHeader.GET(PDocNo)) THEN → IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772634` — `LSalesInvLine.SETRANGE("Line No.",PLineNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772663-2772667` — `PType::"Credit Memo" :
         BEGIN
            IF LSalesCrMemoHeader.GET(PDocNo) THEN
            BEGIN
               LCurrRate := 1;`
- **record_filter** — IF (LSalesCrMemoHeader."Pre-Assigned No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772673` — `LSalesCrMemoLine.RESET;`
- **record_filter** — IF (LSalesCrMemoHeader."Pre-Assigned No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772674` — `LSalesCrMemoLine.SETCURRENTKEY("Document No.",Type,"No.");`
- **record_filter** — IF (LSalesCrMemoHeader."Pre-Assigned No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772675` — `LSalesCrMemoLine.SETFILTER("Document No.",LSalesCrMemoHeader."No.");`
- **record_filter** — IF (LSalesCrMemoHeader."Pre-Assigned No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772676` — `LSalesCrMemoLine.SETRANGE("Line No.",PLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772706` — `LValEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772707` — `LValEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772708` — `LValEntry.SETFILTER("Document No.",PDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772710` — `LValEntry.SETRANGE("Document Line No.",PLineNo);`

---

### Codeunit 80.UpdateSalesOrderChargeAssgnt

- Depth: 0
- Call path: Codeunit 80.UpdateSalesOrderChargeAssgnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 1 |
| Table 37 | READ | 3 |
| Table 6661 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769378` — `TempItemChargeAssgntSales.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769379` — `TempItemChargeAssgntSales.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769380` — `TempItemChargeAssgntSales.SETRANGE("Document Line No.","Line No.");`
- **record_lookup** — IF (TempItemChargeAssgntSales.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769383-2769388` — `REPEAT
            IF TempItemChargeAssgntSales."Applies-to Doc. Type" = "Document Type" THEN BEGIN
              SalesOrderInvLine2.GET(
                TempItemChargeAssgntSales."Applies-to Doc. Type",
                TempItemChargeAssgntSales."Applies-to Doc. No.",
                TempItemChargeAssgntSales."Applies-to Doc. Line No.");`
- **error** — IF (((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND
                  (SalesOrderInvLine2."Shipment No." = "Shipment No.")) OR
                 ((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::"Return Order") AND
                  (SalesOrderInvLine2."Return Receipt No." = "Return Receipt No."))) THEN → IF (SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) THEN → IF (NOT
                     SalesShptLine.GET(SalesOrderInvLine2."Shipment No.",SalesOrderInvLine2."Shipment Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769398` — `ERROR(Text013);`
- **record_lookup** — IF (((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND
                  (SalesOrderInvLine2."Shipment No." = "Shipment No.")) OR
                 ((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::"Return Order") AND
                  (SalesOrderInvLine2."Return Receipt No." = "Return Receipt No."))) THEN → IF (SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769399-2769401` — `SalesOrderLine2.GET(
                    SalesOrderLine2."Document Type"::Order,
                    SalesShptLine."Order No.",SalesShptLine."Order Line No.");`
- **error** — IF (((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND
                  (SalesOrderInvLine2."Shipment No." = "Shipment No.")) OR
                 ((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::"Return Order") AND
                  (SalesOrderInvLine2."Return Receipt No." = "Return Receipt No."))) THEN → IF (SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) ELSE → IF (NOT
                     ReturnRcptLine.GET(SalesOrderInvLine2."Return Receipt No.",SalesOrderInvLine2."Return Receipt Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769406` — `ERROR(Text037);`
- **record_lookup** — IF (((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND
                  (SalesOrderInvLine2."Shipment No." = "Shipment No.")) OR
                 ((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::"Return Order") AND
                  (SalesOrderInvLine2."Return Receipt No." = "Return Receipt No."))) THEN → IF (SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769407-2769409` — `SalesOrderLine2.GET(
                    SalesOrderLine2."Document Type"::"Return Order",
                    ReturnRcptLine."Return Order No.",ReturnRcptLine."Return Order Line No.");`

---

### Codeunit 80.UpdateSlsChrgInvAmt

- Depth: 0
- Call path: Codeunit 80.UpdateSlsChrgInvAmt
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 37 | READ | 4 |
| Table 36 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772162` — `SalesHeader.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772163` — `SalesHeader.GET(SlsHeader."Document Type", SlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772165` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772166` — `SalesLine.SETRANGE(SalesLine."Document Type", SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772167` — `SalesLine.SETFILTER(SalesLine."Document No.", SalesHeader."No.");`
- **record_calculation** — IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772170` — `SalesLine.CALCSUMS(SalesLine."Sales Charge Invcd. Line Amt.");`
- **record_write** — IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772172` — `SalesHeader.MODIFY;`

---

### Codeunit 80.UpdateSlsChrgRemLineAmt

- Depth: 0
- Call path: Codeunit 80.UpdateSlsChrgRemLineAmt
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772221` — `SlsLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772222` — `SlsLine.SETRANGE(SlsLine."Document Type", RecSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772223` — `SlsLine.SETFILTER(SlsLine."Document No.", RecSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772224` — `SlsLine.SETFILTER(SlsLine."Quantity Invoiced", '<>%1', 0);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2772229` — `SlsLine.MODIFY;`

---

### Codeunit 80.UpdateWonOpportunities

- Depth: 0
- Call path: Codeunit 80.UpdateWonOpportunities
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5092 | READ | 5 |
| Table 5093 | READ | 4 |
| Table 5092 | WRITE | 1 |
| Table 5093 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771423-2771425` — `WITH SalesHeader DO
        IF "Document Type" = "Document Type"::Order THEN BEGIN
          Opp.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771426` — `Opp.SETCURRENTKEY("Sales Document Type","Sales Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771427` — `Opp.SETRANGE("Sales Document Type",Opp."Sales Document Type"::Order);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771428` — `Opp.SETRANGE("Sales Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771429` — `Opp.SETRANGE(Status,Opp.Status::Won);`
- **record_write** — IF (Opp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771433` — `Opp.MODIFY;`
- **record_filter** — IF (Opp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771434` — `OpportunityEntry.RESET;`
- **record_filter** — IF (Opp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771435` — `OpportunityEntry.SETCURRENTKEY(Active,"Opportunity No.");`
- **record_filter** — IF (Opp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771436` — `OpportunityEntry.SETRANGE(Active,TRUE);`
- **record_filter** — IF (Opp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771437` — `OpportunityEntry.SETRANGE("Opportunity No.",Opp."No.");`
- **record_write** — IF (Opp.FINDFIRST) THEN → IF (OpportunityEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771440` — `OpportunityEntry.MODIFY;`

---

### Codeunit 80.UpdInvPostingBuffer

- Depth: 0
- Call path: Codeunit 80.UpdInvPostingBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.ValidateQuantity

- Depth: 0
- Call path: Codeunit 80.ValidateQuantity
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771963` — `LItemLedgerEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771964` — `LItemLedgerEntry.SETCURRENTKEY("Item No.","Location Code","Posting Date");`
- **record_filter** — IF (STRPOS(PItemNo,'&') > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771966` — `LItemLedgerEntry.SETFILTER("Item No.",'''+PItemNo+''')`
- **record_filter** — IF (STRPOS(PItemNo,'&') > 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771968` — `LItemLedgerEntry.SETFILTER("Item No.",PItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771969` — `LItemLedgerEntry.SETFILTER("Location Code",PLocationCode);`
- **message** — IF ((USERID = 'AD') AND (PItemNo = 'ER 012000')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2771978` — `MESSAGE('TQtyItemLedgerEntry : ' + FORMAT(TQtyItemLedgerEntry));`

---

### Codeunit 80.WhseHandlingRequired

- Depth: 0
- Call path: Codeunit 80.WhseHandlingRequired
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((SalesLine.Type = SalesLine.Type::Item) AND
         (NOT SalesLine."Drop Shipment")) THEN → IF (SalesLine."Location Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769859` — `WhseSetup.GET;`
- **exit** — IF ((SalesLine.Type = SalesLine.Type::Item) AND
         (NOT SalesLine."Drop Shipment")) THEN → IF (SalesLine."Location Code" = '') THEN → IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769861` — `EXIT(WhseSetup."Require Receive");`
- **exit** — IF ((SalesLine.Type = SalesLine.Type::Item) AND
         (NOT SalesLine."Drop Shipment")) THEN → IF (SalesLine."Location Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769863` — `EXIT(WhseSetup."Require Shipment");`
- **exit** — IF ((SalesLine.Type = SalesLine.Type::Item) AND
         (NOT SalesLine."Drop Shipment")) THEN → IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769868` — `EXIT(Location."Require Receive");`
- **exit** — IF ((SalesLine.Type = SalesLine.Type::Item) AND
         (NOT SalesLine."Drop Shipment")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769870` — `EXIT(Location."Require Shipment");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2769873` — `EXIT(FALSE);`

---

## 4. Condition-to-data lineage

### Codeunit 80.AdjustFinalInvWith100PctPrepmt

IF condition: FINDSET(TRUE)
- Source: AllObjects.txt:2770771
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2770775
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE)) = True
  - Incoming path 2: IF (FINDSET(TRUE)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DiffToLineDiscAmt <> 0
- Source: AllObjects.txt:2770777
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Order) = True
    - DiffToLineDiscAmt := DiffToLineDiscAmt * Quantity / "Qty. to Invoice" (source line 2770776)
      - Depends on DiffToLineDiscAmt assigned DiffToLineDiscAmt * Quantity / "Qty. to Invoice" at line 2770776
      - Upstream Quantity has no tracked assignment on this path
  - Incoming path 2: IF (FINDSET(TRUE)) = False -> IF ("Document Type" = "Document Type"::Order) = True
    - DiffToLineDiscAmt := DiffToLineDiscAmt * Quantity / "Qty. to Invoice" (source line 2770776)
      - Depends on DiffToLineDiscAmt assigned DiffToLineDiscAmt * Quantity / "Qty. to Invoice" at line 2770776
      - Upstream Quantity has no tracked assignment on this path
  - Incoming path 3: IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Order) = False
    - Unresolved incoming values: DiffToLineDiscAmt
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.AdjustInvLineWith100PctPrepmt

IF condition: SalesInvoiceLine."Prepayment %" = 100
- Source: AllObjects.txt:2771004
- Table field references:
  - SalesInvoiceLine -> Table 37 (Sales Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesInvoiceLine."Prepayment %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTotalSalesLine."Qty. to Invoice" = SalesOrderLine.Quantity - SalesOrderLine."Quantity Invoiced"
- Source: AllObjects.txt:2771007
- Table field references:
  - TempTotalSalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesOrderLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesOrderLine -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesInvoiceLine."Prepayment %" = 100) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesOrderLine.Quantity, SalesOrderLine."Quantity Invoiced"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DiffAmtToDeduct <> 0
- Source: AllObjects.txt:2771010
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesInvoiceLine."Prepayment %" = 100) = True -> IF (TempTotalSalesLine."Qty. to Invoice" = SalesOrderLine.Quantity - SalesOrderLine."Quantity Invoiced") = True
    - DiffAmtToDeduct := SalesOrderLine."Prepmt. Amt. Inv." - SalesOrderLine."Prepmt Amt Deducted" - TempTotalSalesLine."Prepmt Amt to Deduct" (source line 2771008)
      - Upstream SalesOrderLine."Prepmt. Amt. Inv." has no tracked assignment on this path
      - Upstream SalesOrderLine."Prepmt Amt Deducted" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.AdjustPrepmtAmountLCY

IF condition: PrepmtSalesLine."Prepayment Line"
- Source: AllObjects.txt:2770578
- Table field references:
  - PrepmtSalesLine -> Table 37 (Sales Line).Prepayment Line [Field 123, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PrepmtSalesLine."Prepayment Line"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET(TRUE)
- Source: AllObjects.txt:2770585
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtSalesLine."Prepayment Line") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Invoice
- Source: AllObjects.txt:2770590
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Qty. to Invoice" <> "Qty. to Invoice"
- Source: AllObjects.txt:2770595
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True
    - SalesLine."Qty. to Invoice" := SalesInvoiceLine."Qty. to Invoice" (source line 2770593)
      - Upstream SalesInvoiceLine."Qty. to Invoice" has no tracked assignment on this path
  - Incoming path 2: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = False
    - Unresolved incoming values: SalesLine."Qty. to Invoice"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepayment %" <> 100) OR IsFinalInvoice
- Source: AllObjects.txt:2770603
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = True
    - Unresolved incoming values: IsFinalInvoice
  - Incoming path 2: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = False -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = True
    - Unresolved incoming values: IsFinalInvoice
  - Incoming path 3: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = False
    - Unresolved incoming values: IsFinalInvoice
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: AllObjects.txt:2770607
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = False -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = False -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1)
- Source: AllObjects.txt:2770608
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: IsFinalInvoice, DeductionFactor
  - Incoming path 2: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = False -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: IsFinalInvoice, DeductionFactor
  - Incoming path 3: IF (PrepmtSalesLine."Prepayment Line") = True -> IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = False -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: IsFinalInvoice, DeductionFactor
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" <> "VAT Calculation Type"::"Full VAT"
- Source: AllObjects.txt:2770613
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1)) = True
  - Incoming path 2: IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = False -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = True -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1)) = True
  - Incoming path 3: IF (FINDSET(TRUE)) = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (SalesLine."Qty. to Invoice" <> "Qty. to Invoice") = False -> IF (("Prepayment %" <> 100) OR IsFinalInvoice) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((("Prepayment %" <> 100) OR IsFinalInvoice) AND (DeductionFactor = 1)) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.ArchiveUnpostedOrder

IF condition: NOT SalesSetup."Archive Quotes and Orders"
- Source: AllObjects.txt:2771025
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Archive Quotes and Orders [Field 37, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Archive Quotes and Orders"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order,SalesHeader."Document Type"::"Return Order"])
- Source: AllObjects.txt:2771027
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesSetup."Archive Quotes and Orders") = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (NOT SalesSetup."Archive Quotes and Orders") = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: AllObjects.txt:2771033
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesSetup."Archive Quotes and Orders") = True -> IF (NOT (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order,SalesHeader."Document Type"…) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (NOT SalesSetup."Archive Quotes and Orders") = False -> IF (NOT (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order,SalesHeader."Document Type"…) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF (NOT SalesSetup."Archive Quotes and Orders") = True -> IF (NOT (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order,SalesHeader."Document Type"…) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine.ISEMPTY
- Source: AllObjects.txt:2771037
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesSetup."Archive Quotes and Orders") = True -> IF (NOT (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order,SalesHeader."Document Type"…) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesLine.ISEMPTY
  - Incoming path 2: IF (NOT SalesSetup."Archive Quotes and Orders") = False -> IF (NOT (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order,SalesHeader."Document Type"…) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesLine.ISEMPTY
  - Incoming path 3: IF (NOT SalesSetup."Archive Quotes and Orders") = True -> IF (NOT (SalesHeader."Document Type" IN [SalesHeader."Document Type"::Order,SalesHeader."Document Type"…) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CalcInsentifTambahanLineAmt

IF condition: SalesLine.FIND('-')
- Source: AllObjects.txt:2772256
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.Quantity <> 0
- Source: AllObjects.txt:2772261
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: SalesLine.Quantity
  - Incoming path 2: IF (SalesLine.FIND('-')) = False
    - Unresolved incoming values: SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CalcInsentifTambahanLineAmt2

IF condition: SalesLine.FIND('-')
- Source: AllObjects.txt:2772322
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tipe = 2
- Source: AllObjects.txt:2772339
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: tipe
  - Incoming path 2: IF (SalesLine.FIND('-')) = False
    - Unresolved incoming values: tipe
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CalcQtyToInvoice

IF condition: ABS(QtyToHandle) > ABS(QtyToInvoice)
- Source: AllObjects.txt:2769747
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToHandle, QtyToInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CalcSlsChrgLineAmt

IF condition: SalesLine.FIND('-')
- Source: AllObjects.txt:2772136
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.Quantity <> 0
- Source: AllObjects.txt:2772143
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: SalesLine.Quantity
  - Incoming path 2: IF (SalesLine.FIND('-')) = False
    - Unresolved incoming values: SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CalcSlsChrgLineAmt2

IF condition: SalesLine.FIND('-')
- Source: AllObjects.txt:2772204
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CaptureOrRefundCreditCardPmnt

IF condition: NOT Invoice
- Source: AllObjects.txt:2771231
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Credit Memo"
- Source: AllObjects.txt:2771234
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Invoice) = True
  - Incoming path 2: IF (NOT Invoice) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CheckATOLink

IF condition: SalesLine."Qty. to Asm. to Order (Base)" = 0
- Source: AllObjects.txt:2771672
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Qty. to Asm. to Order (Base) [Field 901, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Qty. to Asm. to Order (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.AsmToOrderExists(AsmHeader)
- Source: AllObjects.txt:2771674
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Asm. to Order (Base)" = 0) = True
    - Unresolved incoming values: AsmHeader
  - Incoming path 2: IF (SalesLine."Qty. to Asm. to Order (Base)" = 0) = False
    - Unresolved incoming values: AsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CheckCertificateOfSupplyStatus

IF condition: SalesShptLine.Quantity <> 0
- Source: AllObjects.txt:2771902
- Table field references:
  - SalesShptLine -> Table 111 (Sales Shipment Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesShptLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATPostingSetup.GET(SalesShptHeader."VAT Bus. Posting Group",SalesShptLine."VAT Prod. Posting Group") AND            VATPostingSetup."Certificate of Supply Required"
- Source: AllObjects.txt:2771903
- Table field references:
  - SalesShptHeader -> Table 110 (Sales Shipment Header).VAT Bus. Posting Group [Field 116, Code10]
  - SalesShptLine -> Table 111 (Sales Shipment Line).VAT Prod. Posting Group [Field 90, Code10]
  - VATPostingSetup -> Table 325 (VAT Posting Setup).Certificate of Supply Required [Field 16, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptLine.Quantity <> 0) = True
    - Unresolved incoming values: SalesShptHeader."VAT Bus. Posting Group", SalesShptLine."VAT Prod. Posting Group", VATPostingSetup."Certificate of Supply Required"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CheckCustBlockage

IF condition: SalesHeader.Receive
- Source: AllObjects.txt:2771390
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Receive [Field 5800, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.Receive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.Ship AND CheckDocumentType(ExecuteDocCheck)
- Source: AllObjects.txt:2771393
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Receive) = False
    - Unresolved incoming values: ExecuteDocCheck
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesLine.ISEMPTY
- Source: AllObjects.txt:2771399
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Receive) = False -> IF (SalesHeader.Ship AND CheckDocumentType(ExecuteDocCheck)) = True
    - Unresolved incoming values: SalesLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CheckDeptMAS

IF condition: sls_header."Document Type" = sls_header."Document Type"::Order
- Source: AllObjects.txt:2772729
- Table field references:
  - sls_header -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: sls_header."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (sls_header."Shortcut Dimension 1 Code" = '')
- Source: AllObjects.txt:2772731
- Table field references:
  - sls_header -> Table 36 (Sales Header).Shortcut Dimension 1 Code [Field 29, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (sls_header."Document Type" = sls_header."Document Type"::Order) = True
    - Unresolved incoming values: sls_header."Shortcut Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (sls_header."No." IN ['371-16-01582'])
- Source: AllObjects.txt:2772734
- Table field references:
  - sls_header -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (sls_header."Document Type" = sls_header."Document Type"::Order) = True -> IF ((sls_header."Shortcut Dimension 1 Code" = '')) = True
    - Unresolved incoming values: sls_header."No."
  - Incoming path 2: IF (sls_header."Document Type" = sls_header."Document Type"::Order) = True -> IF ((sls_header."Shortcut Dimension 1 Code" = '')) = False
    - Unresolved incoming values: sls_header."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: recSalesHeader.COUNT > 0
- Source: AllObjects.txt:2772744
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (sls_header."Document Type" = sls_header."Document Type"::Order) = True -> IF ((sls_header."Shortcut Dimension 1 Code" = '')) = True -> IF (NOT (sls_header."No." IN ['371-16-01582'])) = True
    - Unresolved incoming values: recSalesHeader.COUNT
  - Incoming path 2: IF (sls_header."Document Type" = sls_header."Document Type"::Order) = True -> IF ((sls_header."Shortcut Dimension 1 Code" = '')) = False -> IF (NOT (sls_header."No." IN ['371-16-01582'])) = True
    - Unresolved incoming values: recSalesHeader.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: recSalesHeader.COUNT > 0
- Source: AllObjects.txt:2772753
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (sls_header."Document Type" = sls_header."Document Type"::Order) = True -> IF ((sls_header."Shortcut Dimension 1 Code" = '')) = True -> IF (NOT (sls_header."No." IN ['371-16-01582'])) = True -> IF (recSalesHeader.COUNT > 0) = True
    - Unresolved incoming values: recSalesHeader.COUNT
  - Incoming path 2: IF (sls_header."Document Type" = sls_header."Document Type"::Order) = True -> IF ((sls_header."Shortcut Dimension 1 Code" = '')) = False -> IF (NOT (sls_header."No." IN ['371-16-01582'])) = True -> IF (recSalesHeader.COUNT > 0) = True
    - Unresolved incoming values: recSalesHeader.COUNT
  - Incoming path 3: IF (sls_header."Document Type" = sls_header."Document Type"::Order) = True -> IF ((sls_header."Shortcut Dimension 1 Code" = '')) = True -> IF (NOT (sls_header."No." IN ['371-16-01582'])) = True -> IF (recSalesHeader.COUNT > 0) = False
    - Unresolved incoming values: recSalesHeader.COUNT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CheckDim

IF condition: SalesLine2.FINDSET
- Source: AllObjects.txt:2769267
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Shortcut Dimension 1 Code" <> SalesLine2."Shortcut Dimension 1 Code"
- Source: AllObjects.txt:2769275
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Shortcut Dimension 1 Code [Field 29, Code20]
  - SalesLine2 -> Table 37 (Sales Line).Shortcut Dimension 1 Code [Field 40, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.FINDSET) = True
    - Unresolved incoming values: SalesHeader."Shortcut Dimension 1 Code", SalesLine2."Shortcut Dimension 1 Code"
  - Incoming path 2: IF (SalesLine2.FINDSET) = False
    - Unresolved incoming values: SalesHeader."Shortcut Dimension 1 Code", SalesLine2."Shortcut Dimension 1 Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CheckDimComb

IF condition: SalesLine."Line No." = 0
- Source: AllObjects.txt:2769283
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")
- Source: AllObjects.txt:2769284
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." = 0) = True
    - Unresolved incoming values: SalesHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Line No." <> 0
- Source: AllObjects.txt:2769289
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")) = True
    - Unresolved incoming values: SalesLine."Line No."
  - Incoming path 2: IF (SalesLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")) = False
    - Unresolved incoming values: SalesLine."Line No."
  - Incoming path 3: IF (SalesLine."Line No." = 0) = False
    - Unresolved incoming values: SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb(SalesLine."Dimension Set ID")
- Source: AllObjects.txt:2769290
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")) = True -> IF (SalesLine."Line No." <> 0) = True
    - Unresolved incoming values: SalesLine."Dimension Set ID"
  - Incoming path 2: IF (SalesLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")) = False -> IF (SalesLine."Line No." <> 0) = True
    - Unresolved incoming values: SalesLine."Dimension Set ID"
  - Incoming path 3: IF (SalesLine."Line No." = 0) = False -> IF (SalesLine."Line No." <> 0) = True
    - Unresolved incoming values: SalesLine."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CheckDimValuePosting

IF condition: SalesLine2."Line No." = 0
- Source: AllObjects.txt:2769301
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine2."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesHeader."Dimension Set ID")
- Source: AllObjects.txt:2769310
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2."Line No." = 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, SalesHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesLine2."Dimension Set ID")
- Source: AllObjects.txt:2769319
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2."Line No." = 0) = False
    - Unresolved incoming values: TableIDArr, NumberArr, SalesLine2."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CheckDocumentType

IF condition: ExecuteDocCheck
- Source: AllObjects.txt:2771408
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ExecuteDocCheck
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) OR            ((SalesHeader."Document Type" = SalesHeader."Document Type"::Invoice) AND             SalesSetup."Shipment on Invoice")
- Source: AllObjects.txt:2771409
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Shipment on Invoice [Field 6, Boolean]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ExecuteDocCheck) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesSetup."Shipment on Invoice"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CheckItemReservDisruption

IF condition: ("Job Contract Entry No." <> 0) OR            Nonstock OR            "Special Order" OR            "Drop Shipment" OR            IsServiceItem OR            FullQtyIsForAsmToOrder OR            TempSKU.GET("Location Code","No.","Variant Co…
- Source: AllObjects.txt:2771839
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsServiceItem, FullQtyIsForAsmToOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Reserved Qty. on Inventory" > 0) AND            (AvailableQty < "Qty. to Ship (Base)") AND            (Item."Reserved Qty. on Inventory" > "Reserved Qty. (Base)")
- Source: AllObjects.txt:2771855
- Table field references:
  - Item -> Table 27 (Item).Reserved Qty. on Inventory [Field 101, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Job Contract Entry No." <> 0) OR            Nonstock OR            "Special Order" OR            …) = True
    - AvailableQty := Item."Net Change" - (Item."Reserved Qty. on Inventory" - "Reserved Qty. (Base)") (source line 2771853)
      - Upstream Item."Net Change" has no tracked assignment on this path
      - Upstream Item."Reserved Qty. on Inventory" has no tracked assignment on this path
    - Unresolved incoming values: Item."Reserved Qty. on Inventory"
  - Incoming path 2: IF (("Job Contract Entry No." <> 0) OR            Nonstock OR            "Special Order" OR            …) = False
    - AvailableQty := Item."Net Change" - (Item."Reserved Qty. on Inventory" - "Reserved Qty. (Base)") (source line 2771853)
      - Upstream Item."Net Change" has no tracked assignment on this path
      - Upstream Item."Reserved Qty. on Inventory" has no tracked assignment on this path
    - Unresolved incoming values: Item."Reserved Qty. on Inventory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(                Text062Qst,FALSE,FIELDCAPTION("No."),Item."No.",FIELDCAPTION("Location Code"),                "Location Code",FIELDCAPTION("Variant Code"),"Variant Code")
- Source: AllObjects.txt:2771860
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Job Contract Entry No." <> 0) OR            Nonstock OR            "Special Order" OR            …) = True -> IF ((Item."Reserved Qty. on Inventory" > 0) AND            (AvailableQty < "Qty. to Ship (Base)") AND  …) = True
    - Unresolved incoming values: Text062Qst
  - Incoming path 2: IF (("Job Contract Entry No." <> 0) OR            Nonstock OR            "Special Order" OR            …) = False -> IF ((Item."Reserved Qty. on Inventory" > 0) AND            (AvailableQty < "Qty. to Ship (Base)") AND  …) = True
    - Unresolved incoming values: Text062Qst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CheckTrackingSpecification

IF condition: SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document Type"::"Return Order"] = FALSE
- Source: AllObjects.txt:2769964
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.Ship
- Source: AllObjects.txt:2769973
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Ship [Field 57, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = True
    - Unresolved incoming values: SalesHeader.Ship
  - Incoming path 2: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = False
    - Unresolved incoming values: SalesHeader.Ship
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineToCheck.FINDSET
- Source: AllObjects.txt:2769981
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = True -> IF (SalesHeader.Ship) = True
    - Unresolved incoming values: SalesLineToCheck.FINDSET
  - Incoming path 2: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = False -> IF (SalesHeader.Ship) = True
    - Unresolved incoming values: SalesLineToCheck.FINDSET
  - Incoming path 3: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = True -> IF (SalesHeader.Ship) = False
    - Unresolved incoming values: SalesLineToCheck.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2769988
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = True -> IF (SalesHeader.Ship) = True -> IF (SalesLineToCheck.FINDSET) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = False -> IF (SalesHeader.Ship) = True -> IF (SalesLineToCheck.FINDSET) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 3: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = True -> IF (SalesHeader.Ship) = False -> IF (SalesLineToCheck.FINDSET) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckSalesLine
- Source: AllObjects.txt:2769999
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = True -> IF (SalesHeader.Ship) = True -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True
    - CheckSalesLine := (SNRequired = FALSE) AND (LotRequired = FALSE) (source line 2769998)
      - Upstream SNRequired has no tracked assignment on this path
      - Upstream LotRequired has no tracked assignment on this path
  - Incoming path 2: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = False -> IF (SalesHeader.Ship) = True -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True
    - CheckSalesLine := (SNRequired = FALSE) AND (LotRequired = FALSE) (source line 2769998)
      - Upstream SNRequired has no tracked assignment on this path
      - Upstream LotRequired has no tracked assignment on this path
  - Incoming path 3: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = True -> IF (SalesHeader.Ship) = False -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True
    - CheckSalesLine := (SNRequired = FALSE) AND (LotRequired = FALSE) (source line 2769998)
      - Upstream SNRequired has no tracked assignment on this path
      - Upstream LotRequired has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckSalesLine
- Source: AllObjects.txt:2770006
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = True -> IF (SalesHeader.Ship) = True -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckSalesLine) = True
    - CheckSalesLine := GetTrackingQuantities(SalesLineToCheck,0,TrackingQtyToHandle) (source line 2770000)
      - Upstream SalesLineToCheck has no tracked assignment on this path
      - Depends on TrackingQtyToHandle assigned 0 at line 2770004
  - Incoming path 2: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = False -> IF (SalesHeader.Ship) = True -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckSalesLine) = True
    - CheckSalesLine := GetTrackingQuantities(SalesLineToCheck,0,TrackingQtyToHandle) (source line 2770000)
      - Upstream SalesLineToCheck has no tracked assignment on this path
      - Depends on TrackingQtyToHandle assigned 0 at line 2770004
  - Incoming path 3: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = True -> IF (SalesHeader.Ship) = False -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckSalesLine) = True
    - CheckSalesLine := GetTrackingQuantities(SalesLineToCheck,0,TrackingQtyToHandle) (source line 2770000)
      - Upstream SalesLineToCheck has no tracked assignment on this path
      - Depends on TrackingQtyToHandle assigned 0 at line 2770004
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.Ship
- Source: AllObjects.txt:2770009
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Ship [Field 57, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = True -> IF (SalesHeader.Ship) = True -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckSalesLine) = True -> IF (CheckSalesLine) = True
    - Unresolved incoming values: SalesHeader.Ship
  - Incoming path 2: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = False -> IF (SalesHeader.Ship) = True -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckSalesLine) = True -> IF (CheckSalesLine) = True
    - Unresolved incoming values: SalesHeader.Ship
  - Incoming path 3: IF (SalesHeader."Document Type" IN          [SalesHeader."Document Type"::Order,SalesHeader."Document T…) = True -> IF (SalesHeader.Ship) = False -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckSalesLine) = True -> IF (CheckSalesLine) = True
    - Unresolved incoming values: SalesHeader.Ship
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingQtyToHandle <> SalesLineQtyToHandle
- Source: AllObjects.txt:2770013
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Ship) = True -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckSalesLine) = True -> IF (CheckSalesLine) = True -> IF (SalesHeader.Ship) = True
    - SalesLineQtyToHandle := SalesLineToCheck."Qty. to Ship (Base)" (source line 2770010)
      - Upstream SalesLineToCheck."Qty. to Ship (Base)" has no tracked assignment on this path
    - Unresolved incoming values: TrackingQtyToHandle
  - Incoming path 2: IF (SalesHeader.Ship) = True -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckSalesLine) = True -> IF (CheckSalesLine) = True -> IF (SalesHeader.Ship) = True
    - SalesLineQtyToHandle := SalesLineToCheck."Qty. to Ship (Base)" (source line 2770010)
      - Upstream SalesLineToCheck."Qty. to Ship (Base)" has no tracked assignment on this path
    - Unresolved incoming values: TrackingQtyToHandle
  - Incoming path 3: IF (SalesHeader.Ship) = False -> IF (SalesLineToCheck.FINDSET) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (CheckSalesLine) = True -> IF (CheckSalesLine) = True -> IF (SalesHeader.Ship) = True
    - SalesLineQtyToHandle := SalesLineToCheck."Qty. to Ship (Base)" (source line 2770010)
      - Upstream SalesLineToCheck."Qty. to Ship (Base)" has no tracked assignment on this path
    - Unresolved incoming values: TrackingQtyToHandle
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CheckWarehouse

IF condition: SalesLine2.FINDSET
- Source: AllObjects.txt:2769762
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine2."Document Type"
- Source: AllObjects.txt:2769765
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Location."Require Receive" OR Location."Require Put-away") AND                   (SalesLine2.Quantity < 0)) OR                  ((Location."Require Shipment" OR Location."Require Pick") AND                   (SalesLine2.Quantity >= 0))
- Source: AllObjects.txt:2769767
- Table field references:
  - Location -> Table 14 (Location).Require Receive [Field 5730, Boolean]
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
  - SalesLine2 -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - Location -> Table 14 (Location).Require Shipment [Field 5731, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.FINDSET) = False -> CASE SalesLine2."Document Type" IN (SalesLine2."Document Type"::Order)
    - Unresolved incoming values: Location."Require Receive", Location."Require Put-away", SalesLine2.Quantity, Location."Require Shipment", Location."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2769772
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.FINDSET) = False -> CASE SalesLine2."Document Type" IN (SalesLine2."Document Type"::Order) -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (SalesLine2.Quan…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseValidateSourceLine.WhseLinesExist(                        DATABASE::"Sales Line",                        SalesLine2."Document Type",                        SalesLine2."Document No.",                        SalesLine2."Line No.",       …
- Source: AllObjects.txt:2769775
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - SalesLine2 -> Table 37 (Sales Line).Document No. [Field 3, Code20]
  - SalesLine2 -> Table 37 (Sales Line).Line No. [Field 4, Integer]
  - SalesLine2 -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.FINDSET) = False -> CASE SalesLine2."Document Type" IN (SalesLine2."Document Type"::Order) -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (SalesLine2.Quan…) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: DATABASE, SalesLine2."Document Type", SalesLine2."Document No.", SalesLine2."Line No.", SalesLine2.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((Location."Require Receive" OR Location."Require Put-away") AND                   (SalesLine2.Quantity >= 0)) OR                  ((Location."Require Shipment" OR Location."Require Pick") AND                   (SalesLine2.Quantity < 0))
- Source: AllObjects.txt:2769786
- Table field references:
  - Location -> Table 14 (Location).Require Receive [Field 5730, Boolean]
  - Location -> Table 14 (Location).Require Put-away [Field 5726, Boolean]
  - SalesLine2 -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - Location -> Table 14 (Location).Require Shipment [Field 5731, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.FINDSET) = False -> CASE SalesLine2."Document Type" IN (SalesLine2."Document Type"::"Return Order")
    - Unresolved incoming values: Location."Require Receive", Location."Require Put-away", SalesLine2.Quantity, Location."Require Shipment", Location."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2769791
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.FINDSET) = False -> CASE SalesLine2."Document Type" IN (SalesLine2."Document Type"::"Return Order") -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (SalesLine2.Quan…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseValidateSourceLine.WhseLinesExist(                        DATABASE::"Sales Line",                        SalesLine2."Document Type",                        SalesLine2."Document No.",                        SalesLine2."Line No.",       …
- Source: AllObjects.txt:2769794
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - SalesLine2 -> Table 37 (Sales Line).Document No. [Field 3, Code20]
  - SalesLine2 -> Table 37 (Sales Line).Line No. [Field 4, Integer]
  - SalesLine2 -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.FINDSET) = False -> CASE SalesLine2."Document Type" IN (SalesLine2."Document Type"::"Return Order") -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (SalesLine2.Quan…) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: DATABASE, SalesLine2."Document Type", SalesLine2."Document No.", SalesLine2."Line No.", SalesLine2.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2769805
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.FINDSET) = False -> CASE SalesLine2."Document Type" IN (SalesLine2."Document Type"::Invoice,SalesLine2."Document Type"::"Cre…
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2769808
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.FINDSET) = True -> CASE SalesLine2."Document Type" IN (SalesLine2."Document Type"::Order) -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (SalesLine2.Quan…) = True -> IF (Location."Directed Put-away and Pick") = True
    - ShowError := TRUE (source line 2769773)
  - Incoming path 2: IF (SalesLine2.FINDSET) = True -> CASE SalesLine2."Document Type" IN (SalesLine2."Document Type"::Order) -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (SalesLine2.Quan…) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (WhseValidateSourceLine.WhseLinesExist(                        DATABASE::"Sales Line",              …) = True
    - ShowError := TRUE (source line 2769783)
  - Incoming path 3: IF (SalesLine2.FINDSET) = True -> CASE SalesLine2."Document Type" IN (SalesLine2."Document Type"::Order) -> IF (((Location."Require Receive" OR Location."Require Put-away") AND                   (SalesLine2.Quan…) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (WhseValidateSourceLine.WhseLinesExist(                        DATABASE::"Sales Line",              …) = False
    - Unresolved incoming values: ShowError
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CopyAndCheckItemCharge

IF condition: SalesLine2.ISEMPTY
- Source: AllObjects.txt:2769525
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntSales.FINDSET
- Source: AllObjects.txt:2769535
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True
    - Unresolved incoming values: ItemChargeAssgntSales.FINDSET
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False
    - Unresolved incoming values: ItemChargeAssgntSales.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2."Qty. to Invoice" <> 0
- Source: AllObjects.txt:2769542
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True
    - Unresolved incoming values: SalesLine2."Qty. to Invoice"
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True
    - Unresolved incoming values: SalesLine2."Qty. to Invoice"
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = False
    - Unresolved incoming values: SalesLine2."Qty. to Invoice"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHeader.Ship OR SalesHeader.Receive) OR               (ABS(SalesLine2."Qty. to Invoice") >                ABS(SalesLine2."Qty. Shipped Not Invoic…
- Source: AllObjects.txt:2769545
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Ship [Field 18, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Return Qty. to Receive [Field 5803, Decimal]
  - SalesHeader.Ship OR SalesHeader: unresolved (field_not_found)
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Qty. Shipped Not Invoiced [Field 58, Decimal]
  - SalesLine2.Ret. Qty. Rcd. Not Invd.(Base) Return Qty. to Receive: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesLine2."Qty. to Invoice" <> 0) = True
    - Unresolved incoming values: SalesLine2."Qty. to Ship", SalesLine2."Return Qty. to Receive", SalesHeader.Ship OR SalesHeader, SalesLine2."Qty. to Invoice", SalesLine2."Qty. Shipped Not Invoiced", SalesLine2."Ret. Qty. Rcd. Not Invd.(Base)"
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesLine2."Qty. to Invoice" <> 0) = True
    - Unresolved incoming values: SalesLine2."Qty. to Ship", SalesLine2."Return Qty. to Receive", SalesHeader.Ship OR SalesHeader, SalesLine2."Qty. to Invoice", SalesLine2."Qty. Shipped Not Invoiced", SalesLine2."Ret. Qty. Rcd. Not Invd.(Base)"
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = False -> IF (SalesLine2."Qty. to Invoice" <> 0) = True
    - Unresolved incoming values: SalesLine2."Qty. to Ship", SalesLine2."Return Qty. to Receive", SalesHeader.Ship OR SalesHeader, SalesLine2."Qty. to Invoice", SalesLine2."Qty. Shipped Not Invoiced", SalesLine2."Ret. Qty. Rcd. Not Invd.(Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesHeader.Ship
- Source: AllObjects.txt:2769553
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Ship [Field 57, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True
    - Unresolved incoming values: SalesHeader.Ship
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True
    - Unresolved incoming values: SalesHeader.Ship
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = False -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True
    - Unresolved incoming values: SalesHeader.Ship
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesHeader.Receive
- Source: AllObjects.txt:2769555
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Receive [Field 5800, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True
    - Unresolved incoming values: SalesHeader.Receive
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True
    - Unresolved incoming values: SalesHeader.Receive
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = False -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True
    - Unresolved incoming values: SalesHeader.Receive
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qty. to Ship" +                SalesLine2."Return Qty. Received" + SalesLine2."Return Qty. to Receive" -                SalesLine2."Quantity I…
- Source: AllObjects.txt:2769557
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity Shipped [Field 60, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Ship [Field 18, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Return Qty. Received [Field 5809, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Return Qty. to Receive [Field 5803, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True
    - SalesLine2."Qty. to Ship" := 0 (source line 2769554)
    - SalesLine2."Return Qty. to Receive" := 0 (source line 2769556)
    - Unresolved incoming values: SalesLine2."Qty. to Invoice", SalesLine2."Quantity Shipped", SalesLine2."Return Qty. Received", SalesLine2."Quantity Invoiced"
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True
    - SalesLine2."Qty. to Ship" := 0 (source line 2769554)
    - SalesLine2."Return Qty. to Receive" := 0 (source line 2769556)
    - Unresolved incoming values: SalesLine2."Qty. to Invoice", SalesLine2."Quantity Shipped", SalesLine2."Return Qty. Received", SalesLine2."Quantity Invoiced"
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = False -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True
    - SalesLine2."Qty. to Ship" := 0 (source line 2769554)
    - SalesLine2."Return Qty. to Receive" := 0 (source line 2769556)
    - Unresolved incoming values: SalesLine2."Qty. to Invoice", SalesLine2."Quantity Shipped", SalesLine2."Return Qty. Received", SalesLine2."Quantity Invoiced"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced")
- Source: AllObjects.txt:2769568
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Assign [Field 5801, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Qty. Assigned [Field 5802, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True
    - SalesLine2."Qty. to Invoice" := SalesLine2."Quantity Shipped" + SalesLine2."Qty. to Ship" +               SalesLine2."Return Qty. Received" + SalesLine2."Return Qty. to Receive" -               SalesLine2."Quantity Invoiced" (source line 2769562)
      - Upstream SalesLine2."Quantity Shipped" has no tracked assignment on this path
      - Depends on SalesLine2."Qty. to Ship" assigned 0 at line 2769554
    - Unresolved incoming values: SalesLine2."Qty. to Assign", SalesLine2."Qty. Assigned", SalesLine2."Quantity Invoiced"
  - Incoming path 2: IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True
    - SalesLine2."Qty. to Invoice" := SalesLine2."Quantity Shipped" + SalesLine2."Qty. to Ship" +               SalesLine2."Return Qty. Received" + SalesLine2."Return Qty. to Receive" -               SalesLine2."Quantity Invoiced" (source line 2769562)
      - Upstream SalesLine2."Quantity Shipped" has no tracked assignment on this path
      - Depends on SalesLine2."Qty. to Ship" assigned 0 at line 2769554
    - Unresolved incoming values: SalesLine2."Qty. to Assign", SalesLine2."Qty. Assigned", SalesLine2."Quantity Invoiced"
  - Incoming path 3: IF (ItemChargeAssgntSales.FINDSET) = False -> IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True
    - SalesLine2."Qty. to Invoice" := SalesLine2."Quantity Shipped" + SalesLine2."Qty. to Ship" +               SalesLine2."Return Qty. Received" + SalesLine2."Return Qty. to Receive" -               SalesLine2."Quantity Invoiced" (source line 2769562)
      - Upstream SalesLine2."Quantity Shipped" has no tracked assignment on this path
      - Depends on SalesLine2."Qty. to Ship" assigned 0 at line 2769554
    - Unresolved incoming values: SalesLine2."Qty. to Assign", SalesLine2."Qty. Assigned", SalesLine2."Quantity Invoiced"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.Quantity =              SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced"
- Source: AllObjects.txt:2769577
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True
    - Unresolved incoming values: SalesLine2.Quantity, SalesLine2."Qty. to Invoice", SalesLine2."Quantity Invoiced"
  - Incoming path 2: IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True
    - Unresolved incoming values: SalesLine2.Quantity, SalesLine2."Qty. to Invoice", SalesLine2."Quantity Invoiced"
  - Incoming path 3: IF (SalesLine2."Qty. to Invoice" <> 0) = True -> IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True
    - Unresolved incoming values: SalesLine2.Quantity, SalesLine2."Qty. to Invoice", SalesLine2."Quantity Invoiced"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2."Qty. to Assign" <> 0
- Source: AllObjects.txt:2769580
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Assign [Field 5801, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True -> IF (SalesLine2.Quantity =              SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") = True
    - Unresolved incoming values: SalesLine2."Qty. to Assign"
  - Incoming path 2: IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True -> IF (SalesLine2.Quantity =              SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") = True
    - Unresolved incoming values: SalesLine2."Qty. to Assign"
  - Incoming path 3: IF ((SalesLine2."Qty. to Ship" + SalesLine2."Return Qty. to Receive" <> 0) AND              ((SalesHead…) = True -> IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True -> IF (SalesLine2.Quantity =              SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") = True
    - Unresolved incoming values: SalesLine2."Qty. to Assign"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.Quantity = SalesLine2."Quantity Invoiced"
- Source: AllObjects.txt:2769581
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True -> IF (SalesLine2.Quantity =              SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") = True -> IF (SalesLine2."Qty. to Assign" <> 0) = True
    - Unresolved incoming values: SalesLine2.Quantity, SalesLine2."Quantity Invoiced"
  - Incoming path 2: IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True -> IF (SalesLine2.Quantity =              SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") = True -> IF (SalesLine2."Qty. to Assign" <> 0) = True
    - Unresolved incoming values: SalesLine2.Quantity, SalesLine2."Quantity Invoiced"
  - Incoming path 3: IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True -> IF (SalesLine2.Quantity =              SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") = True -> IF (SalesLine2."Qty. to Assign" <> 0) = True
    - Unresolved incoming values: SalesLine2.Quantity, SalesLine2."Quantity Invoiced"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemChargeAssgntSales.FINDSET
- Source: AllObjects.txt:2769584
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True -> IF (SalesLine2.Quantity =              SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") = True -> IF (SalesLine2."Qty. to Assign" <> 0) = True -> IF (SalesLine2.Quantity = SalesLine2."Quantity Invoiced") = True
    - Unresolved incoming values: TempItemChargeAssgntSales.FINDSET
  - Incoming path 2: IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True -> IF (SalesLine2.Quantity =              SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") = True -> IF (SalesLine2."Qty. to Assign" <> 0) = True -> IF (SalesLine2.Quantity = SalesLine2."Quantity Invoiced") = True
    - Unresolved incoming values: TempItemChargeAssgntSales.FINDSET
  - Incoming path 3: IF (NOT SalesHeader.Receive) = True -> IF (ABS(SalesLine2."Qty. to Invoice") >              ABS(SalesLine2."Quantity Shipped" + SalesLine2."Qt…) = True -> IF (ABS(SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") >              ABS(SalesLine2."Qty. t…) = True -> IF (SalesLine2.Quantity =              SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced") = True -> IF (SalesLine2."Qty. to Assign" <> 0) = True -> IF (SalesLine2.Quantity = SalesLine2."Quantity Invoiced") = True
    - Unresolved incoming values: TempItemChargeAssgntSales.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine3.Quantity = SalesLine3."Quantity Invoiced"
- Source: AllObjects.txt:2769590
- Table field references:
  - SalesLine3 -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesLine3 -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: SalesLine3.Quantity, SalesLine3."Quantity Invoiced"
  - Incoming path 2: CASE 
    - Unresolved incoming values: SalesLine3.Quantity, SalesLine3."Quantity Invoiced"
  - Incoming path 3: CASE 
    - Unresolved incoming values: SalesLine3.Quantity, SalesLine3."Quantity Invoiced"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned"
- Source: AllObjects.txt:2769598
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Assign [Field 5801, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Qty. Assigned [Field 5802, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (SalesLine3.Quantity = SalesLine3."Quantity Invoiced") = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: SalesLine2.Quantity, SalesLine2."Qty. to Assign", SalesLine2."Qty. Assigned"
  - Incoming path 2: CASE  -> IF (SalesLine3.Quantity = SalesLine3."Quantity Invoiced") = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: SalesLine2.Quantity, SalesLine2."Qty. to Assign", SalesLine2."Qty. Assigned"
  - Incoming path 3: CASE  -> IF (SalesLine3.Quantity = SalesLine3."Quantity Invoiced") = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: SalesLine2.Quantity, SalesLine2."Qty. to Assign", SalesLine2."Qty. Assigned"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <              (SalesLine2."Qty. to Invoice" + SalesLine2."Quantity Invoiced")
- Source: AllObjects.txt:2769602
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Assign [Field 5801, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Qty. Assigned [Field 5802, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") = True -> CASE  -> CASE 
    - Unresolved incoming values: SalesLine2."Qty. to Assign", SalesLine2."Qty. Assigned", SalesLine2."Qty. to Invoice", SalesLine2."Quantity Invoiced"
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") = True -> CASE  -> CASE 
    - Unresolved incoming values: SalesLine2."Qty. to Assign", SalesLine2."Qty. Assigned", SalesLine2."Qty. to Invoice", SalesLine2."Quantity Invoiced"
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") = True -> CASE  -> CASE 
    - Unresolved incoming values: SalesLine2."Qty. to Assign", SalesLine2."Qty. Assigned", SalesLine2."Qty. to Invoice", SalesLine2."Quantity Invoiced"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemChargeAssgntSales.FINDSET
- Source: AllObjects.txt:2769610
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <              (SalesLine2."Qty. to Invo…) = True -> CASE 
    - Unresolved incoming values: TempItemChargeAssgntSales.FINDSET
  - Incoming path 2: CASE  -> IF (SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <              (SalesLine2."Qty. to Invo…) = True -> CASE 
    - Unresolved incoming values: TempItemChargeAssgntSales.FINDSET
  - Incoming path 3: CASE  -> IF (SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <              (SalesLine2."Qty. to Invo…) = True -> CASE 
    - Unresolved incoming values: TempItemChargeAssgntSales.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgerEntryExist(SalesLine3)
- Source: AllObjects.txt:2769621
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <              (SalesLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntSales.FINDSET) = False
    - Unresolved incoming values: SalesLine3
  - Incoming path 2: IF (SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <              (SalesLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntSales.FINDSET) = False
    - Unresolved incoming values: SalesLine3
  - Incoming path 3: IF (SalesLine2.Quantity <> SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") = True -> CASE  -> CASE  -> IF ((SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <              (SalesLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntSales.FINDSET) = False
    - Unresolved incoming values: SalesLine3
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyNeeded > 0
- Source: AllObjects.txt:2769626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <              (SalesLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntSales.FINDSET) = True -> CASE 
    - Unresolved incoming values: QtyNeeded
  - Incoming path 2: CASE  -> CASE  -> IF ((SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <              (SalesLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntSales.FINDSET) = True -> CASE 
    - Unresolved incoming values: QtyNeeded
  - Incoming path 3: CASE  -> CASE  -> IF ((SalesLine2."Qty. to Assign" + SalesLine2."Qty. Assigned") <              (SalesLine2."Qty. to Invo…) = True -> CASE  -> IF (TempItemChargeAssgntSales.FINDSET) = True -> CASE 
    - Unresolved incoming values: QtyNeeded
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssignError
- Source: AllObjects.txt:2769632
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: AssignError
  - Incoming path 2: CASE  -> IF (TempItemChargeAssgntSales.FINDSET) = True -> CASE  -> IF (QtyNeeded > 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: AssignError
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: AssignError
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" IN            [SalesHeader."Document Type"::Invoice,SalesHeader."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2769633
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (AssignError) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (TempItemChargeAssgntSales.FINDSET) = True -> CASE  -> IF (QtyNeeded > 0) = True -> CASE  -> CASE  -> IF (AssignError) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: CASE  -> CASE  -> IF (AssignError) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.FINDSET
- Source: AllObjects.txt:2769642
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (AssignError) = True -> IF (SalesHeader."Document Type" IN            [SalesHeader."Document Type"::Invoice,SalesHeader."Docume…) = False
    - Unresolved incoming values: SalesLine2.FINDSET
  - Incoming path 2: CASE  -> IF (QtyNeeded > 0) = True -> CASE  -> CASE  -> IF (AssignError) = True -> IF (SalesHeader."Document Type" IN            [SalesHeader."Document Type"::Invoice,SalesHeader."Docume…) = False
    - Unresolved incoming values: SalesLine2.FINDSET
  - Incoming path 3: CASE  -> CASE  -> IF (AssignError) = True -> IF (SalesHeader."Document Type" IN            [SalesHeader."Document Type"::Invoice,SalesHeader."Docume…) = False
    - Unresolved incoming values: SalesLine2.FINDSET
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoiceEverything AND AssignError
- Source: AllObjects.txt:2769655
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
    - InvoiceEverything := TRUE (source line 2769636)
    - Unresolved incoming values: AssignError
  - Incoming path 2: CASE  -> CASE  -> IF (AssignError) = True -> IF (SalesHeader."Document Type" IN            [SalesHeader."Document Type"::Invoice,SalesHeader."Docume…) = True -> CASE  -> CASE 
    - InvoiceEverything := TRUE (source line 2769636)
    - Unresolved incoming values: AssignError
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - InvoiceEverything := TRUE (source line 2769636)
    - Unresolved incoming values: AssignError
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CopyAprvlToTempApprvl

IF condition: ApprovalEntry.FINDSET
- Source: AllObjects.txt:2769333
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ApprovalEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CopyCommentLines

IF condition: SalesCommentLine.FINDSET
- Source: AllObjects.txt:2769242
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesCommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CopyExternalDocumentLine

IF condition: WMS
- Source: AllObjects.txt:2772100
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WMS
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExternalDocumentLine.FIND('-')
- Source: AllObjects.txt:2772107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WMS) = True
  - Incoming path 2: IF (WMS) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CopyPurchCommentLines

IF condition: PurchCommentLine.FINDSET
- Source: AllObjects.txt:2770326
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchCommentLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CreatePrepaymentLines

IF condition: NOT FIND('+')
- Source: AllObjects.txt:2770376
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2770382
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: AllObjects.txt:2770391
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2770392
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: AllObjects.txt:2770414
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched
    - Unresolved incoming values: PrePmtTestRun
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt Amt to Deduct" <> 0
- Source: AllObjects.txt:2770419
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: AllObjects.txt:2770420
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Compress Prepayment"
- Source: AllObjects.txt:2770428
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Compress Prepayment [Field 132, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - Incoming path 2: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempLineFound
- Source: AllObjects.txt:2770433
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 2770431)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 2770431)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 2770431)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtSalesLine."Prepayment %"
- Source: AllObjects.txt:2770442
- Table field references:
  - TempPrepmtSalesLine -> Table 37 (Sales Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtSalesLine."Prepayment %"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompleteFunctionality
- Source: AllObjects.txt:2770451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempExtTextLine.FIND('-')
- Source: AllObjects.txt:2770476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CreateWhseJnlLine

CASE condition: "Document Type"
- Source: AllObjects.txt:2769833
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DecrementPrepmtAmtInvLCY

IF condition: TempPrepmtDeductLCYSalesLine.FIND
- Source: AllObjects.txt:2770758
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempPrepmtDeductLCYSalesLine.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DeleteATOLinks

IF condition: NOT ISEMPTY
- Source: AllObjects.txt:2771687
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DeleteHeader

IF condition: SalesShptHeader."No." <> ''
- Source: AllObjects.txt:2769050
- Table field references:
  - SalesShptHeader -> Table 110 (Sales Shipment Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesShptHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnRcptHeader."No." <> ''
- Source: AllObjects.txt:2769059
- Table field references:
  - ReturnRcptHeader -> Table 6660 (Return Receipt Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptHeader."No." <> '') = True
    - Unresolved incoming values: ReturnRcptHeader."No."
  - Incoming path 2: IF (SalesShptHeader."No." <> '') = False
    - Unresolved incoming values: ReturnRcptHeader."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvHeader."No." <> ''
- Source: AllObjects.txt:2769068
- Table field references:
  - SalesInvHeader -> Table 112 (Sales Invoice Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptHeader."No." <> '') = True -> IF (ReturnRcptHeader."No." <> '') = True
    - Unresolved incoming values: SalesInvHeader."No."
  - Incoming path 2: IF (SalesShptHeader."No." <> '') = False -> IF (ReturnRcptHeader."No." <> '') = True
    - Unresolved incoming values: SalesInvHeader."No."
  - Incoming path 3: IF (SalesShptHeader."No." <> '') = True -> IF (ReturnRcptHeader."No." <> '') = False
    - Unresolved incoming values: SalesInvHeader."No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesCrMemoHeader."No." <> ''
- Source: AllObjects.txt:2769077
- Table field references:
  - SalesCrMemoHeader -> Table 114 (Sales Cr.Memo Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptHeader."No." <> '') = True -> IF (ReturnRcptHeader."No." <> '') = True -> IF (SalesInvHeader."No." <> '') = True
    - Unresolved incoming values: SalesCrMemoHeader."No."
  - Incoming path 2: IF (SalesShptHeader."No." <> '') = False -> IF (ReturnRcptHeader."No." <> '') = True -> IF (SalesInvHeader."No." <> '') = True
    - Unresolved incoming values: SalesCrMemoHeader."No."
  - Incoming path 3: IF (SalesShptHeader."No." <> '') = True -> IF (ReturnRcptHeader."No." <> '') = False -> IF (SalesInvHeader."No." <> '') = True
    - Unresolved incoming values: SalesCrMemoHeader."No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvHeaderPrePmt."No." <> ''
- Source: AllObjects.txt:2769086
- Table field references:
  - SalesInvHeaderPrePmt -> Table 112 (Sales Invoice Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptHeader."No." <> '') = True -> IF (ReturnRcptHeader."No." <> '') = True -> IF (SalesInvHeader."No." <> '') = True -> IF (SalesCrMemoHeader."No." <> '') = True
    - Unresolved incoming values: SalesInvHeaderPrePmt."No."
  - Incoming path 2: IF (SalesShptHeader."No." <> '') = False -> IF (ReturnRcptHeader."No." <> '') = True -> IF (SalesInvHeader."No." <> '') = True -> IF (SalesCrMemoHeader."No." <> '') = True
    - Unresolved incoming values: SalesInvHeaderPrePmt."No."
  - Incoming path 3: IF (SalesShptHeader."No." <> '') = True -> IF (ReturnRcptHeader."No." <> '') = False -> IF (SalesInvHeader."No." <> '') = True -> IF (SalesCrMemoHeader."No." <> '') = True
    - Unresolved incoming values: SalesInvHeaderPrePmt."No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesCrMemoHeaderPrePmt."No." <> ''
- Source: AllObjects.txt:2769094
- Table field references:
  - SalesCrMemoHeaderPrePmt -> Table 114 (Sales Cr.Memo Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptHeader."No." <> '') = True -> IF (ReturnRcptHeader."No." <> '') = True -> IF (SalesInvHeader."No." <> '') = True -> IF (SalesCrMemoHeader."No." <> '') = True -> IF (SalesInvHeaderPrePmt."No." <> '') = True
    - Unresolved incoming values: SalesCrMemoHeaderPrePmt."No."
  - Incoming path 2: IF (SalesShptHeader."No." <> '') = False -> IF (ReturnRcptHeader."No." <> '') = True -> IF (SalesInvHeader."No." <> '') = True -> IF (SalesCrMemoHeader."No." <> '') = True -> IF (SalesInvHeaderPrePmt."No." <> '') = True
    - Unresolved incoming values: SalesCrMemoHeaderPrePmt."No."
  - Incoming path 3: IF (SalesShptHeader."No." <> '') = True -> IF (ReturnRcptHeader."No." <> '') = False -> IF (SalesInvHeader."No." <> '') = True -> IF (SalesCrMemoHeader."No." <> '') = True -> IF (SalesInvHeaderPrePmt."No." <> '') = True
    - Unresolved incoming values: SalesCrMemoHeaderPrePmt."No."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DeleteItemChargeAssgnt

IF condition: NOT ItemChargeAssgntSales.ISEMPTY
- Source: AllObjects.txt:2769347
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemChargeAssgntSales.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DivideAmount

IF condition: RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")
- Source: AllObjects.txt:2768498
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RoundingLineInserted, RoundingLineNo, SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: AllObjects.txt:2768510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.FIND
- Source: AllObjects.txt:2768513
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineQty <> Quantity
- Source: AllObjects.txt:2768518
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: SalesLineQty, Quantity
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: SalesLineQty, Quantity
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: SalesLineQty, Quantity
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)
- Source: AllObjects.txt:2768522
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Inv. Disc. Base Amount [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: AllObjects.txt:2768523
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: AllObjects.txt:2768537
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR                ("Line Amount" = 0)
- Source: AllObjects.txt:2768538
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: AllObjects.txt:2768555
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: AllObjects.txt:2768571
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: AllObjects.txt:2768572
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine."VAT Base" = 0
- Source: AllObjects.txt:2768583
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: AllObjects.txt:2768591
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 2: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 3: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DividePrepmtAmountLCY

IF condition: FINDSET
- Source: AllObjects.txt:2770531
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.FillInvPostingBuffer

IF condition: (SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (SalesLine."Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: AllObjects.txt:2768283
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Gen. Bus. Posting Group [Field 74, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - SalesLine -> Table 37 (Sales Line).Gen. Prod. Posting Group [Field 75, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Gen. Bus. Posting Group", GenPostingSetup."Gen. Bus. Posting Group", SalesLine."Gen. Prod. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",SalesSetup."Discount Posting"::"All Discounts"]
- Source: AllObjects.txt:2768295
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Discount Posting [Field 2, Option]
- Option member: Discount Posting::Invoice Discounts - resolved; allowed values: No Discounts, Invoice Discounts, Line Discounts, All Discounts
- Option member: Discount Posting::All Discounts - resolved; allowed values: No Discounts, Invoice Discounts, Line Discounts, All Discounts
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = True
    - Unresolved incoming values: SalesSetup."Discount Posting"
  - Incoming path 2: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = False
    - Unresolved incoming values: SalesSetup."Discount Posting"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT"
- Source: AllObjects.txt:2768298
- Table field references:
  - SalesLine -> Table 37 (Sales Line).VAT Calculation Type [Field 77, Option]
- Option member: VAT Calculation Type::Reverse Charge VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True
    - Unresolved incoming values: SalesLine."VAT Calculation Type"
  - Incoming path 2: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = False -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True
    - Unresolved incoming values: SalesLine."VAT Calculation Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)
- Source: AllObjects.txt:2768307
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = False -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 3: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = False
    - Unresolved incoming values: InvPostingBuffer
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSetup."Discount Posting"::"All Discounts"]
- Source: AllObjects.txt:2768321
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Discount Posting [Field 2, Option]
- Option member: Discount Posting::Line Discounts - resolved; allowed values: No Discounts, Invoice Discounts, Line Discounts, All Discounts
- Option member: Discount Posting::All Discounts - resolved; allowed values: No Discounts, Invoice Discounts, Line Discounts, All Discounts
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: SalesSetup."Discount Posting"
  - Incoming path 2: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = False -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: SalesSetup."Discount Posting"
  - Incoming path 3: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = False -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: SalesSetup."Discount Posting"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT"
- Source: AllObjects.txt:2768324
- Table field references:
  - SalesLine -> Table 37 (Sales Line).VAT Calculation Type [Field 77, Option]
- Option member: VAT Calculation Type::Reverse Charge VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True
    - Unresolved incoming values: SalesLine."VAT Calculation Type"
  - Incoming path 2: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = False -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True
    - Unresolved incoming values: SalesLine."VAT Calculation Type"
  - Incoming path 3: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = False -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True
    - Unresolved incoming values: SalesLine."VAT Calculation Type"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)
- Source: AllObjects.txt:2768333
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = False -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 3: IF ((SalesLine."Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR          (Sal…) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = False -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True
    - Unresolved incoming values: InvPostingBuffer
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine.Type = SalesLine.Type::"G/L Account") OR (SalesLine.Type = SalesLine.Type::"Fixed Asset")
- Source: AllObjects.txt:2768354
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::G/L Account - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Type::Fixed Asset - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: SalesLine.Type
  - Incoming path 2: IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: SalesLine.Type
  - Incoming path 3: IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Invoice Discounts",Sales…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = False -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True
    - Unresolved incoming values: SalesLine.Type
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2768362
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF ((SalesLine.Type = SalesLine.Type::"G/L Account") OR (SalesLine.Type = SalesLine.Type::"Fixed Asset")) = False
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 2: IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF ((SalesLine.Type = SalesLine.Type::"G/L Account") OR (SalesLine.Type = SalesLine.Type::"Fixed Asset")) = False
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 3: IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = False -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF (SalesSetup."Discount Posting" IN          [SalesSetup."Discount Posting"::"Line Discounts",SalesSet…) = True -> IF (SalesLine."VAT Calculation Type" = SalesLine."VAT Calculation Type"::"Reverse Charge VAT") = True -> IF ((InvPostingBuffer[1].Amount <> 0) OR            (InvPostingBuffer[1]."Amount (ACY)" <> 0)) = True -> IF ((SalesLine.Type = SalesLine.Type::"G/L Account") OR (SalesLine.Type = SalesLine.Type::"Fixed Asset")) = False
    - Unresolved incoming values: SalesLine."Document Type"
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.FillPrepmtAdjInvPostingBuffer

IF condition: RoundingEntry
- Source: AllObjects.txt:2768464
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RoundingEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvPostingBuffer[2].FIND
- Source: AllObjects.txt:2768475
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingEntry) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF (RoundingEntry) = False
    - Unresolved incoming values: InvPostingBuffer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.FinalizePostATO

IF condition: SalesLine.AsmToOrderExists(AsmHeader)
- Source: AllObjects.txt:2771651
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetATOItemLedgEntriesNotInvoiced

IF condition: PostedATOLink.FindLinksFromSalesLine(SalesLine)
- Source: AllObjects.txt:2771710
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDSET
- Source: AllObjects.txt:2771718
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedATOLink.FindLinksFromSalesLine(SalesLine)) = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 2: IF (PostedATOLink.FindLinksFromSalesLine(SalesLine)) = False
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetCountryCode

IF condition: SalesLine."Shipment No." <> ''
- Source: AllObjects.txt:2771765
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Shipment No. [Field 63, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Shipment No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetCountryRegionCode

IF condition: ShipToCode <> ''
- Source: AllObjects.txt:2771784
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShipToCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetGLSetup

IF condition: NOT GLSetupRead
- Source: AllObjects.txt:2771131
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetItem

IF condition: "No." <> Item."No."
- Source: AllObjects.txt:2770340
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetItemChargeLine

IF condition: NOT SalesHeader.Ship
- Source: AllObjects.txt:2769681
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Ship [Field 57, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.Ship
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesHeader.Receive
- Source: AllObjects.txt:2769683
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Receive [Field 5800, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.Ship) = True
    - Unresolved incoming values: SalesHeader.Receive
  - Incoming path 2: IF (NOT SalesHeader.Ship) = False
    - Unresolved incoming values: SalesHeader.Receive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeSalesLine."Shipment No." <> ''
- Source: AllObjects.txt:2769685
- Table field references:
  - ItemChargeSalesLine -> Table 37 (Sales Line).Shipment No. [Field 63, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True
    - Unresolved incoming values: ItemChargeSalesLine."Shipment No."
  - Incoming path 2: IF (NOT SalesHeader.Ship) = False -> IF (NOT SalesHeader.Receive) = True
    - Unresolved incoming values: ItemChargeSalesLine."Shipment No."
  - Incoming path 3: IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = False
    - Unresolved incoming values: ItemChargeSalesLine."Shipment No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeSalesLine."Return Receipt No." <> ''
- Source: AllObjects.txt:2769690
- Table field references:
  - ItemChargeSalesLine -> Table 37 (Sales Line).Return Receipt No. [Field 6600, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ItemChargeSalesLine."Shipment No." <> '') = True
    - Unresolved incoming values: ItemChargeSalesLine."Return Receipt No."
  - Incoming path 2: IF (NOT SalesHeader.Ship) = False -> IF (NOT SalesHeader.Receive) = True -> IF (ItemChargeSalesLine."Shipment No." <> '') = True
    - Unresolved incoming values: ItemChargeSalesLine."Return Receipt No."
  - Incoming path 3: IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = False -> IF (ItemChargeSalesLine."Shipment No." <> '') = True
    - Unresolved incoming values: ItemChargeSalesLine."Return Receipt No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ItemChargeSalesLine."Qty. to Invoice") >              ABS(QtyShippedNotInvd + ItemChargeSalesLine."Qty. to Ship" +                QtyReceivedNotInvd + ItemChargeSalesLine."Return Qty. to Receive" -                ItemChargeSalesLine."Q…
- Source: AllObjects.txt:2769695
- Table field references:
  - ItemChargeSalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - ItemChargeSalesLine -> Table 37 (Sales Line).Qty. to Ship [Field 18, Decimal]
  - ItemChargeSalesLine -> Table 37 (Sales Line).Return Qty. to Receive [Field 5803, Decimal]
  - ItemChargeSalesLine -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = True -> IF (ItemChargeSalesLine."Shipment No." <> '') = True -> IF (ItemChargeSalesLine."Return Receipt No." <> '') = True
    - QtyShippedNotInvd := "Qty. to Assign" - "Qty. Assigned" (source line 2769687)
    - ItemChargeSalesLine."Qty. to Ship" := 0 (source line 2769682)
    - QtyReceivedNotInvd := "Qty. to Assign" - "Qty. Assigned" (source line 2769692)
    - ItemChargeSalesLine."Return Qty. to Receive" := 0 (source line 2769684)
    - Unresolved incoming values: ItemChargeSalesLine."Qty. to Invoice", ItemChargeSalesLine."Quantity Invoiced"
  - Incoming path 2: IF (NOT SalesHeader.Ship) = False -> IF (NOT SalesHeader.Receive) = True -> IF (ItemChargeSalesLine."Shipment No." <> '') = True -> IF (ItemChargeSalesLine."Return Receipt No." <> '') = True
    - QtyShippedNotInvd := "Qty. to Assign" - "Qty. Assigned" (source line 2769687)
    - QtyReceivedNotInvd := "Qty. to Assign" - "Qty. Assigned" (source line 2769692)
    - ItemChargeSalesLine."Return Qty. to Receive" := 0 (source line 2769684)
    - Unresolved incoming values: ItemChargeSalesLine."Qty. to Invoice", ItemChargeSalesLine."Qty. to Ship", ItemChargeSalesLine."Quantity Invoiced"
  - Incoming path 3: IF (NOT SalesHeader.Ship) = True -> IF (NOT SalesHeader.Receive) = False -> IF (ItemChargeSalesLine."Shipment No." <> '') = True -> IF (ItemChargeSalesLine."Return Receipt No." <> '') = True
    - QtyShippedNotInvd := "Qty. to Assign" - "Qty. Assigned" (source line 2769687)
    - ItemChargeSalesLine."Qty. to Ship" := 0 (source line 2769682)
    - QtyReceivedNotInvd := "Qty. to Assign" - "Qty. Assigned" (source line 2769692)
    - Unresolved incoming values: ItemChargeSalesLine."Qty. to Invoice", ItemChargeSalesLine."Return Qty. to Receive", ItemChargeSalesLine."Quantity Invoiced"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:2769878
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:2769881
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetNextSalesline

IF condition: NOT SalesLinesProcessed
- Source: AllObjects.txt:2770347
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLinesProcessed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.NEXT = 1
- Source: AllObjects.txt:2770348
- Table field references:
  - SalesLine.NEXT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesLinesProcessed) = True
    - Unresolved incoming values: SalesLine.NEXT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPrepaymentSalesLine.FIND('-')
- Source: AllObjects.txt:2770351
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesLinesProcessed) = True -> IF (SalesLine.NEXT = 1) = True
  - Incoming path 2: IF (NOT SalesLinesProcessed) = True -> IF (SalesLine.NEXT = 1) = False
  - Incoming path 3: IF (NOT SalesLinesProcessed) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetOpenLinkedATOs

IF condition: SalesLine2.FIND('-')
- Source: AllObjects.txt:2771557
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetQtyToInvoice

IF condition: SalesHeader.Ship
- Source: AllObjects.txt:2770642
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Ship [Field 57, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.Ship
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > AllowedQtyToInvoice
- Source: AllObjects.txt:2770644
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Ship) = True
    - AllowedQtyToInvoice := AllowedQtyToInvoice + "Qty. to Ship" (source line 2770643)
      - Depends on AllowedQtyToInvoice assigned AllowedQtyToInvoice + "Qty. to Ship" at line 2770643
  - Incoming path 2: IF (SalesHeader.Ship) = False
    - Unresolved incoming values: AllowedQtyToInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLineAdjCostLCY

CASE condition: TRUE
- Source: AllObjects.txt:2768924
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > "Qty. to Ship"
- Source: AllObjects.txt:2768931
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice])
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > "Return Qty. to Receive"
- Source: AllObjects.txt:2768937
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLines

IF condition: QtyType = QtyType::Invoicing
- Source: AllObjects.txt:2768801
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetTrackingQuantities

CASE condition: FunctionType
- Source: AllObjects.txt:2770047
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TrackingSpecification.ISEMPTY
- Source: AllObjects.txt:2770051
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FunctionType IN (FunctionType::CheckTrackingExists)
    - Unresolved incoming values: TrackingSpecification.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.ISEMPTY
- Source: AllObjects.txt:2770054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FunctionType IN (FunctionType::CheckTrackingExists) -> IF (NOT TrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 2: CASE FunctionType IN (FunctionType::CheckTrackingExists) -> IF (NOT TrackingSpecification.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.ISEMPTY
- Source: AllObjects.txt:2770058
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FunctionType IN (FunctionType::CheckTrackingExists) -> IF (NOT TrackingSpecification.ISEMPTY) = True -> IF (NOT ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 2: CASE FunctionType IN (FunctionType::CheckTrackingExists) -> IF (NOT TrackingSpecification.ISEMPTY) = False -> IF (NOT ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 3: CASE FunctionType IN (FunctionType::CheckTrackingExists) -> IF (NOT TrackingSpecification.ISEMPTY) = True -> IF (NOT ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET
- Source: AllObjects.txt:2770063
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FunctionType IN (FunctionType::GetQty)
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.HasQtyToAsm

IF condition: SalesLine."Qty. to Asm. to Order (Base)" = 0
- Source: AllObjects.txt:2771694
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Qty. to Asm. to Order (Base) [Field 901, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Qty. to Asm. to Order (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Qty. to Ship (Base)" = 0
- Source: AllObjects.txt:2771696
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Qty. to Ship (Base) [Field 5418, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Asm. to Order (Base)" = 0) = True
    - Unresolved incoming values: SalesLine."Qty. to Ship (Base)"
  - Incoming path 2: IF (SalesLine."Qty. to Asm. to Order (Base)" = 0) = False
    - Unresolved incoming values: SalesLine."Qty. to Ship (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHeader."Quantity to Assemble (Base)" = 0
- Source: AllObjects.txt:2771698
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Quantity to Assemble (Base) [Field 47, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Asm. to Order (Base)" = 0) = True -> IF (SalesLine."Qty. to Ship (Base)" = 0) = True
    - Unresolved incoming values: AsmHeader."Quantity to Assemble (Base)"
  - Incoming path 2: IF (SalesLine."Qty. to Asm. to Order (Base)" = 0) = False -> IF (SalesLine."Qty. to Ship (Base)" = 0) = True
    - Unresolved incoming values: AsmHeader."Quantity to Assemble (Base)"
  - Incoming path 3: IF (SalesLine."Qty. to Asm. to Order (Base)" = 0) = True -> IF (SalesLine."Qty. to Ship (Base)" = 0) = False
    - Unresolved incoming values: AsmHeader."Quantity to Assemble (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.HasSpecificTracking

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2771917
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InitPostATO

IF condition: SalesLine.AsmToOrderExists(AsmHeader)
- Source: AllObjects.txt:2771584
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HasQtyToAsm(SalesLine,AsmHeader)
- Source: AllObjects.txt:2771592
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - Unresolved incoming values: SalesLine, AsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InitProgressWindow

IF condition: SalesHeader.Invoice
- Source: AllObjects.txt:2771882
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Invoice [Field 58, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.Invoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InsertedPrepmtVATBaseToDeduct

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2770511
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InsertICGenJnlLine

IF condition: Vend.FINDFIRST
- Source: AllObjects.txt:2770879
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Vend.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ICPartner."Cost Distribution in LCY" AND (SalesLine."Currency Code" <> '')
- Source: AllObjects.txt:2770888
- Table field references:
  - ICPartner -> Table 413 (IC Partner).Cost Distribution in LCY [Field 16, Boolean]
  - SalesLine -> Table 37 (Sales Line).Currency Code [Field 91, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Vend.FINDFIRST) = True
    - Unresolved incoming values: ICPartner."Cost Distribution in LCY", SalesLine."Currency Code"
  - Incoming path 2: IF (Vend.FINDFIRST) = False
    - Unresolved incoming values: ICPartner."Cost Distribution in LCY", SalesLine."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" IN            [SalesHeader."Document Type"::"Return Order",SalesHeader."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2770892
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Vend.FINDFIRST) = True -> IF (ICPartner."Cost Distribution in LCY" AND (SalesLine."Currency Code" <> '')) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (Vend.FINDFIRST) = False -> IF (ICPartner."Cost Distribution in LCY" AND (SalesLine."Currency Code" <> '')) = True
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" IN [SalesHeader."Document Type"::"Return Order",SalesHeader."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2770910
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Vend.FINDFIRST) = True -> IF (ICPartner."Cost Distribution in LCY" AND (SalesLine."Currency Code" <> '')) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (Vend.FINDFIRST) = False -> IF (ICPartner."Cost Distribution in LCY" AND (SalesLine."Currency Code" <> '')) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempICGenJnlLine."Bal. VAT %" <> 0
- Source: AllObjects.txt:2770915
- Table field references:
  - TempICGenJnlLine -> Table 81 (Gen. Journal Line).Bal. VAT % [Field 68, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Vend.FINDFIRST) = True -> IF (ICPartner."Cost Distribution in LCY" AND (SalesLine."Currency Code" <> '')) = True -> IF (SalesHeader."Document Type" IN            [SalesHeader."Document Type"::"Return Order",SalesHeader.…) = True
    - Unresolved incoming values: TempICGenJnlLine."Bal. VAT %"
  - Incoming path 2: IF (Vend.FINDFIRST) = False -> IF (ICPartner."Cost Distribution in LCY" AND (SalesLine."Currency Code" <> '')) = True -> IF (SalesHeader."Document Type" IN            [SalesHeader."Document Type"::"Return Order",SalesHeader.…) = True
    - Unresolved incoming values: TempICGenJnlLine."Bal. VAT %"
  - Incoming path 3: IF (Vend.FINDFIRST) = True -> IF (ICPartner."Cost Distribution in LCY" AND (SalesLine."Currency Code" <> '')) = True -> IF (SalesHeader."Document Type" IN            [SalesHeader."Document Type"::"Return Order",SalesHeader.…) = False
    - Unresolved incoming values: TempICGenJnlLine."Bal. VAT %"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InsertPrepmtAdjInvPostingBuf

IF condition: ("Prepayment %" = 100) AND ("Prepmt. VAT Amount Inv. (LCY)" <> 0)
- Source: AllObjects.txt:2768449
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InsertReturnEntryRelation

IF condition: TempTrackingSpecificationInv.FINDSET
- Source: AllObjects.txt:2769919
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecificationInv.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.INSERT
- Source: AllObjects.txt:2769922
- Table field references:
  - TempHandlingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecificationInv.FINDSET) = True
    - Unresolved incoming values: TempHandlingSpecification.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.FINDSET
- Source: AllObjects.txt:2769928
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecificationInv.FINDSET) = True -> IF (TempHandlingSpecification.INSERT) = True
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 2: IF (TempTrackingSpecificationInv.FINDSET) = True -> IF (TempHandlingSpecification.INSERT) = False
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 3: IF (TempTrackingSpecificationInv.FINDSET) = False
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InsertShptEntryRelation

IF condition: TempTrackingSpecificationInv.FINDSET
- Source: AllObjects.txt:2769890
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecificationInv.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.INSERT
- Source: AllObjects.txt:2769893
- Table field references:
  - TempHandlingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecificationInv.FINDSET) = True
    - Unresolved incoming values: TempHandlingSpecification.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.FINDSET
- Source: AllObjects.txt:2769899
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecificationInv.FINDSET) = True -> IF (TempHandlingSpecification.INSERT) = True
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 2: IF (TempTrackingSpecificationInv.FINDSET) = True -> IF (TempHandlingSpecification.INSERT) = False
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 3: IF (TempTrackingSpecificationInv.FINDSET) = False
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InsertTrackingSpecification

IF condition: TempTrackingSpecification.FINDSET
- Source: AllObjects.txt:2770100
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."Buffer Status" = TempTrackingSpecification."Buffer Status"::MODIFY
- Source: AllObjects.txt:2770107
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Buffer Status [Field 70, Option]
- Option member: Buffer Status::MODIFY - resolved; allowed values: [, MODIFY, INSERT]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TempTrackingSpecification."Buffer Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InsertValueEntryRelation

IF condition: TempValueEntryRelation.FINDSET
- Source: AllObjects.txt:2770123
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempValueEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InsUpdSalesItemCustRegister

IF condition: PItemNo = ''
- Source: AllObjects.txt:2772498
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)
- Source: AllObjects.txt:2772500
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PItemNo = '') = True
    - Unresolved incoming values: PType, PItemNo, PCustNo, PPostingDate
  - Incoming path 2: IF (PItemNo = '') = False
    - Unresolved incoming values: PType, PItemNo, PCustNo, PPostingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LModeInsert
- Source: AllObjects.txt:2772505
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PItemNo = '') = True -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = True
    - LModeInsert := FALSE (source line 2772501)
  - Incoming path 2: IF (PItemNo = '') = False -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = True
    - LModeInsert := FALSE (source line 2772501)
  - Incoming path 3: IF (PItemNo = '') = True -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = False
    - LModeInsert := TRUE (source line 2772503)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItem.GET(PItemNo)
- Source: AllObjects.txt:2772512
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PItemNo = '') = True -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = True -> IF (LModeInsert) = True
    - Unresolved incoming values: PItemNo
  - Incoming path 2: IF (PItemNo = '') = False -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = True -> IF (LModeInsert) = True
    - Unresolved incoming values: PItemNo
  - Incoming path 3: IF (PItemNo = '') = True -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = False -> IF (LModeInsert) = True
    - Unresolved incoming values: PItemNo
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource.GET(PItemNo)
- Source: AllObjects.txt:2772518
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PItemNo = '') = True -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = True -> IF (LModeInsert) = True -> IF (LItem.GET(PItemNo)) = False
    - Unresolved incoming values: PItemNo
  - Incoming path 2: IF (PItemNo = '') = False -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = True -> IF (LModeInsert) = True -> IF (LItem.GET(PItemNo)) = False
    - Unresolved incoming values: PItemNo
  - Incoming path 3: IF (PItemNo = '') = True -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = False -> IF (LModeInsert) = True -> IF (LItem.GET(PItemNo)) = False
    - Unresolved incoming values: PItemNo
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PTransaction
- Source: AllObjects.txt:2772524
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PLCY
- Source: AllObjects.txt:2772528
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PItemNo = '') = False -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = False -> IF (LModeInsert) = False -> IF (LItem.GET(PItemNo)) = False -> IF (LResource.GET(PItemNo)) = False -> CASE PTransaction IN (PTransaction::Invoice)
    - Unresolved incoming values: PLCY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PLCY
- Source: AllObjects.txt:2772546
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PItemNo = '') = False -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = False -> IF (LModeInsert) = False -> IF (LItem.GET(PItemNo)) = False -> IF (LResource.GET(PItemNo)) = False -> CASE PTransaction IN (PTransaction::"Credit Memo")
    - Unresolved incoming values: PLCY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PLCY
- Source: AllObjects.txt:2772564
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PItemNo = '') = False -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = False -> IF (LModeInsert) = False -> IF (LItem.GET(PItemNo)) = False -> IF (LResource.GET(PItemNo)) = False -> CASE PTransaction IN (PTransaction::"Nota Kredit")
    - Unresolved incoming values: PLCY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LModeInsert
- Source: AllObjects.txt:2772571
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PItemNo = '') = True -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = True -> IF (LModeInsert) = True -> IF (LItem.GET(PItemNo)) = True -> CASE PTransaction IN (PTransaction::Invoice) -> CASE 
    - Unresolved incoming values: LModeInsert
  - Incoming path 2: IF (PItemNo = '') = True -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = True -> IF (LModeInsert) = True -> IF (LItem.GET(PItemNo)) = True -> CASE PTransaction IN (PTransaction::"Credit Memo") -> CASE 
    - Unresolved incoming values: LModeInsert
  - Incoming path 3: IF (PItemNo = '') = True -> IF (LSalesItem.GET(PType,PItemNo,PCustNo,PPostingDate)) = True -> IF (LModeInsert) = True -> IF (LItem.GET(PItemNo)) = True -> CASE PTransaction IN (PTransaction::"Nota Kredit") -> CASE 
    - Unresolved incoming values: LModeInsert
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InvoiceRounding

IF condition: InvoiceRoundingAmount <> 0
- Source: AllObjects.txt:2768725
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvoiceRoundingAmount := -ROUND(           TotalSalesLine."Amount Including VAT" -           ROUND(             TotalSalesLine."Amount Including VAT",             Currency."Invoice Rounding Precision",             Currency.InvoiceRoundingDirection),           Curr… (source line 2768717)
      - Upstream TotalSalesLine."Amount Including VAT" has no tracked assignment on this path
      - Upstream Currency."Invoice Rounding Precision" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseTempData
- Source: AllObjects.txt:2768732
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True
    - Unresolved incoming values: UseTempData
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2768741
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: AllObjects.txt:2768745
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseTempData
- Source: AllObjects.txt:2768756
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - Incoming path 3: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.IsEndLoopForShippedNotInvoiced

IF condition: TrackingSpecificationExists
- Source: AllObjects.txt:2771480
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasATOShippedNotInvoiced
- Source: AllObjects.txt:2771483
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecificationExists) = True
    - Unresolved incoming values: HasATOShippedNotInvoiced
  - Incoming path 2: IF (TrackingSpecificationExists) = False
    - Unresolved incoming values: HasATOShippedNotInvoiced
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HasATOShippedNotInvoiced
- Source: AllObjects.txt:2771485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecificationExists) = True -> IF (HasATOShippedNotInvoiced) = True
    - HasATOShippedNotInvoiced := ItemLedgEntryNotInvoiced.NEXT <> 0 (source line 2771484)
      - Upstream ItemLedgEntryNotInvoiced.NEXT has no tracked assignment on this path
  - Incoming path 2: IF (TrackingSpecificationExists) = False -> IF (HasATOShippedNotInvoiced) = True
    - HasATOShippedNotInvoiced := ItemLedgEntryNotInvoiced.NEXT <> 0 (source line 2771484)
      - Upstream ItemLedgEntryNotInvoiced.NEXT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.IsOnlinePayment

IF condition: DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code")
- Source: AllObjects.txt:2771347
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Payment Method Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.ItemLedgerEntryExist

IF condition: SalesHeader.Ship OR SalesHeader.Receive
- Source: AllObjects.txt:2771370
- Table field references:
  - SalesHeader.Ship OR SalesHeader: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.Ship OR SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.LockTables

IF condition: NOT GLSetup.OptimGLEntLockForMultiuserEnv
- Source: AllObjects.txt:2771143
- Table field references:
  - GLSetup.OptimGLEntLockForMultiuserEnv: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup.OptimGLEntLockForMultiuserEnv
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLEntry.FINDLAST
- Source: AllObjects.txt:2771145
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLSetup.OptimGLEntLockForMultiuserEnv) = True
    - Unresolved incoming values: GLEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.MAX

IF condition: number1 > number2
- Source: AllObjects.txt:2771260
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: number1, number2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.MergeSaleslines

IF condition: FIND('-')
- Source: AllObjects.txt:2770805
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2770814
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.OnlyAssgntPosting

IF condition: SalesLine.FINDSET
- Source: AllObjects.txt:2769719
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Quantity Invoiced" > SalesLine."Qty. Assigned"
- Source: AllObjects.txt:2769722
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
  - SalesLine -> Table 37 (Sales Line).Qty. Assigned [Field 5802, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: SalesLine."Quantity Invoiced", SalesLine."Qty. Assigned"
  - Incoming path 2: IF (SalesLine.FINDSET) = False
    - Unresolved incoming values: SalesLine."Quantity Invoiced", SalesLine."Qty. Assigned"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyLeftToAssign
- Source: AllObjects.txt:2769726
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (SalesLine."Quantity Invoiced" > SalesLine."Qty. Assigned") = True
    - QtyLeftToAssign := TRUE (source line 2769723)
  - Incoming path 2: IF (SalesLine.FINDSET) = False -> IF (SalesLine."Quantity Invoiced" > SalesLine."Qty. Assigned") = True
    - QtyLeftToAssign := TRUE (source line 2769723)
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (SalesLine."Quantity Invoiced" > SalesLine."Qty. Assigned") = False
    - QtyLeftToAssign := FALSE (source line 2769715)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET
- Source: AllObjects.txt:2769734
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FINDSET) = True -> IF (SalesLine."Quantity Invoiced" > SalesLine."Qty. Assigned") = True -> IF (QtyLeftToAssign) = True
    - Unresolved incoming values: SalesLine.FINDSET
  - Incoming path 2: IF (SalesLine.FINDSET) = False -> IF (SalesLine."Quantity Invoiced" > SalesLine."Qty. Assigned") = True -> IF (QtyLeftToAssign) = True
    - Unresolved incoming values: SalesLine.FINDSET
  - Incoming path 3: IF (SalesLine.FINDSET) = True -> IF (SalesLine."Quantity Invoiced" > SalesLine."Qty. Assigned") = False -> IF (QtyLeftToAssign) = True
    - Unresolved incoming values: SalesLine.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostAssocItemJnlLine

IF condition: PurchOrderLine."Prod. Order No." <> ''
- Source: AllObjects.txt:2768190
- Table field references:
  - PurchOrderLine -> Table 39 (Purchase Line).Prod. Order No. [Field 5401, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchOrderLine."Prod. Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchOrderLine."Job No." = ''
- Source: AllObjects.txt:2768199
- Table field references:
  - PurchOrderLine -> Table 39 (Purchase Line).Job No. [Field 45, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchOrderLine."Prod. Order No." <> '') = True
    - Unresolved incoming values: PurchOrderLine."Job No."
  - Incoming path 2: IF (PurchOrderLine."Prod. Order No." <> '') = False
    - Unresolved incoming values: PurchOrderLine."Job No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)
- Source: AllObjects.txt:2768204
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchOrderLine."Prod. Order No." <> '') = True -> IF (PurchOrderLine."Job No." = '') = True
    - Unresolved incoming values: TempHandlingSpecification2
  - Incoming path 2: IF (PurchOrderLine."Prod. Order No." <> '') = False -> IF (PurchOrderLine."Job No." = '') = True
    - Unresolved incoming values: TempHandlingSpecification2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification2.FINDSET
- Source: AllObjects.txt:2768205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchOrderLine."Prod. Order No." <> '') = True -> IF (PurchOrderLine."Job No." = '') = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) = True
    - Unresolved incoming values: TempHandlingSpecification2.FINDSET
  - Incoming path 2: IF (PurchOrderLine."Prod. Order No." <> '') = False -> IF (PurchOrderLine."Job No." = '') = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) = True
    - Unresolved incoming values: TempHandlingSpecification2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.INSERT
- Source: AllObjects.txt:2768214
- Table field references:
  - TempTrackingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchOrderLine."Prod. Order No." <> '') = True -> IF (PurchOrderLine."Job No." = '') = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) = True -> IF (TempHandlingSpecification2.FINDSET) = True
    - Unresolved incoming values: TempTrackingSpecification.INSERT
  - Incoming path 2: IF (PurchOrderLine."Prod. Order No." <> '') = False -> IF (PurchOrderLine."Job No." = '') = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) = True -> IF (TempHandlingSpecification2.FINDSET) = True
    - Unresolved incoming values: TempTrackingSpecification.INSERT
  - Incoming path 3: IF (PurchOrderLine."Prod. Order No." <> '') = True -> IF (PurchOrderLine."Job No." = '') = True -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification2)) = True -> IF (TempHandlingSpecification2.FINDSET) = False
    - Unresolved incoming values: TempTrackingSpecification.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostATO

IF condition: SalesLine.AsmToOrderExists(AsmHeader)
- Source: AllObjects.txt:2771608
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HasQtyToAsm(SalesLine,AsmHeader)
- Source: AllObjects.txt:2771616
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - Unresolved incoming values: SalesLine, AsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmHeader."Remaining Quantity (Base)" = 0
- Source: AllObjects.txt:2771618
- Table field references:
  - AsmHeader -> Table 900 (Assembly Header).Remaining Quantity (Base) [Field 43, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.AsmToOrderExists(AsmHeader)) = True -> IF (NOT HasQtyToAsm(SalesLine,AsmHeader)) = True
    - Unresolved incoming values: AsmHeader."Remaining Quantity (Base)"
  - Incoming path 2: IF (SalesLine.AsmToOrderExists(AsmHeader)) = True -> IF (NOT HasQtyToAsm(SalesLine,AsmHeader)) = False
    - Unresolved incoming values: AsmHeader."Remaining Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostATOAssocItemJnlLine

IF condition: SalesLine."Document Type" = SalesLine."Document Type"::Order
- Source: AllObjects.txt:2771512
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(RemQtyToBeInvoiced) >= ABS("Assembled Quantity")
- Source: AllObjects.txt:2771515
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True
    - Unresolved incoming values: RemQtyToBeInvoiced
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToBeInvoiced <> 0
- Source: AllObjects.txt:2771525
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" = SalesLine."Document Type"::Order) = True -> IF (ABS(RemQtyToBeInvoiced) >= ABS("Assembled Quantity")) = False
    - Unresolved incoming values: RemQtyToBeInvoiced
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostBalanceEntry

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2771284
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account Type" = "Bal. Account Type"::"Bank Account"
- Source: AllObjects.txt:2771290
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.Amount = 0
- Source: AllObjects.txt:2771300
- Table field references:
  - CustLedgEntry -> Table 21 (Cust. Ledger Entry).Amount [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF ("Bal. Account Type" = "Bal. Account Type"::"Bank Account") = True
    - Unresolved incoming values: CustLedgEntry.Amount
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF ("Bal. Account Type" = "Bal. Account Type"::"Bank Account") = True
    - Unresolved incoming values: CustLedgEntry.Amount
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF ("Bal. Account Type" = "Bal. Account Type"::"Bank Account") = False
    - Unresolved incoming values: CustLedgEntry.Amount
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: AllObjects.txt:2771308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF ("Bal. Account Type" = "Bal. Account Type"::"Bank Account") = True -> IF (CustLedgEntry.Amount = 0) = True
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF ("Bal. Account Type" = "Bal. Account Type"::"Bank Account") = True -> IF (CustLedgEntry.Amount = 0) = True
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF ("Bal. Account Type" = "Bal. Account Type"::"Bank Account") = False -> IF (CustLedgEntry.Amount = 0) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransactionLogEntryNo <> 0
- Source: AllObjects.txt:2771324
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF ("Bal. Account Type" = "Bal. Account Type"::"Bank Account") = True -> IF (CustLedgEntry.Amount = 0) = True -> IF ("Currency Code" = '') = True
    - Unresolved incoming values: TransactionLogEntryNo
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF ("Bal. Account Type" = "Bal. Account Type"::"Bank Account") = True -> IF (CustLedgEntry.Amount = 0) = True -> IF ("Currency Code" = '') = True
    - Unresolved incoming values: TransactionLogEntryNo
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF ("Bal. Account Type" = "Bal. Account Type"::"Bank Account") = False -> IF (CustLedgEntry.Amount = 0) = True -> IF ("Currency Code" = '') = True
    - Unresolved incoming values: TransactionLogEntryNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Document Type"
- Source: AllObjects.txt:2771325
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostCustomerEntry

IF condition: "Currency Code" = ''
- Source: AllObjects.txt:2771172
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostICGenJnl

IF condition: TempICGenJnlLine.FIND('-')
- Source: AllObjects.txt:2770929
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempICGenJnlLine.Amount <> 0
- Source: AllObjects.txt:2770933
- Table field references:
  - TempICGenJnlLine -> Table 81 (Gen. Journal Line).Amount [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempICGenJnlLine.FIND('-')) = True
    - Unresolved incoming values: TempICGenJnlLine.Amount
  - Incoming path 2: IF (TempICGenJnlLine.FIND('-')) = False
    - Unresolved incoming values: TempICGenJnlLine.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostInsentifTambahanEntry

IF condition: "Currency Code" = ''
- Source: AllObjects.txt:2772397
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Order
- Source: AllObjects.txt:2772409
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Currency Code" = '') = True
  - Incoming path 2: IF ("Currency Code" = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostItemCharge

IF condition: NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])
- Source: AllObjects.txt:2770141
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineToPost."Currency Code" <> ''
- Source: AllObjects.txt:2770146
- Table field references:
  - SalesLineToPost -> Table 37 (Sales Line).Currency Code [Field 91, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) = True
    - Unresolved incoming values: SalesLineToPost."Currency Code"
  - Incoming path 2: IF (NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) = False
    - Unresolved incoming values: SalesLineToPost."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" <> ''
- Source: AllObjects.txt:2770154
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) = True -> IF (SalesLineToPost."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF (NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) = False -> IF (SalesLineToPost."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 3: IF (NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) = True -> IF (SalesLineToPost."Currency Code" <> '') = False
    - Unresolved incoming values: SalesHeader."Currency Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" <> ''
- Source: AllObjects.txt:2770172
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) = True -> IF (SalesLineToPost."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF (NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) = False -> IF (SalesLineToPost."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 3: IF (NOT ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])) = True -> IF (SalesLineToPost."Currency Code" <> '') = False -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostItemChargePerOrder

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2767900
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine2."Invoiced Quantity" = 0
- Source: AllObjects.txt:2767906
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Invoiced Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: ItemJnlLine2."Invoiced Quantity"
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False
    - Unresolved incoming values: ItemJnlLine2."Invoiced Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2767913
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" <> ''
- Source: AllObjects.txt:2767920
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" <> ''
- Source: AllObjects.txt:2767934
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2767947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: AllObjects.txt:2767960
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ItemJnlLine2."Invoiced Quantity" = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: ISEMPTY
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Quantity (Base)" / OriginalQty) > 0
- Source: AllObjects.txt:2767968
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ISEMPTY) = False
    - OriginalQty := NonDistrItemJnlLine."Quantity (Base)" (source line 2767967)
      - Upstream NonDistrItemJnlLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (ItemJnlLine2."Invoiced Quantity" = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ISEMPTY) = False
    - OriginalQty := NonDistrItemJnlLine."Quantity (Base)" (source line 2767967)
      - Upstream NonDistrItemJnlLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (ItemJnlLine2."Invoiced Quantity" = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ISEMPTY) = False
    - OriginalQty := NonDistrItemJnlLine."Quantity (Base)" (source line 2767967)
      - Upstream NonDistrItemJnlLine."Quantity (Base)" has no tracked assignment on this path
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS("Quantity (Base)") < ABS(NonDistrItemJnlLine."Quantity (Base)")
- Source: AllObjects.txt:2767974
- Table field references:
  - NonDistrItemJnlLine -> Table 83 (Item Journal Line).Quantity (Base) [Field 5413, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ISEMPTY) = False -> IF (("Quantity (Base)" / OriginalQty) > 0) = True
    - Unresolved incoming values: NonDistrItemJnlLine."Quantity (Base)"
  - Incoming path 2: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ISEMPTY) = False -> IF (("Quantity (Base)" / OriginalQty) > 0) = True
    - Unresolved incoming values: NonDistrItemJnlLine."Quantity (Base)"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (ISEMPTY) = False -> IF (("Quantity (Base)" / OriginalQty) > 0) = True
    - Unresolved incoming values: NonDistrItemJnlLine."Quantity (Base)"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostItemChargePerRetRcpt

IF condition: NOT ReturnRcptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAssgntSales."Applies-to Doc. Line No.")
- Source: AllObjects.txt:2768084
- Table field references:
  - TempItemChargeAssgntSales -> Table 5809 (Item Charge Assignment (Sales)).Applies-to Doc. No. [Field 13, Code20]
  - TempItemChargeAssgntSales -> Table 5809 (Item Charge Assignment (Sales)).Applies-to Doc. Line No. [Field 14, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemChargeAssgntSales."Applies-to Doc. No.", TempItemChargeAssgntSales."Applies-to Doc. Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnRcptLine."Item Rcpt. Entry No." <> 0
- Source: AllObjects.txt:2768090
- Table field references:
  - ReturnRcptLine -> Table 6661 (Return Receipt Line).Item Rcpt. Entry No. [Field 39, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAs…) = True
    - Unresolved incoming values: ReturnRcptLine."Item Rcpt. Entry No."
  - Incoming path 2: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAs…) = False
    - Unresolved incoming values: ReturnRcptLine."Item Rcpt. Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTrackingMgt.CollectItemEntryRelation(TempItemLedgEntry,              DATABASE::"Return Receipt Line",0,ReturnRcptLine."Document No.",              '',0,ReturnRcptLine."Line No.",ReturnRcptLine."Quantity (Base)")
- Source: AllObjects.txt:2768096
- Table field references:
  - ReturnRcptLine -> Table 6661 (Return Receipt Line).Document No. [Field 3, Code20]
  - ReturnRcptLine -> Table 6661 (Return Receipt Line).Line No. [Field 4, Integer]
  - ReturnRcptLine -> Table 6661 (Return Receipt Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAs…) = True -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = False
    - Unresolved incoming values: TempItemLedgEntry, DATABASE, ReturnRcptLine."Document No.", ReturnRcptLine."Line No.", ReturnRcptLine."Quantity (Base)"
  - Incoming path 2: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAs…) = False -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = False
    - Unresolved incoming values: TempItemLedgEntry, DATABASE, ReturnRcptLine."Document No.", ReturnRcptLine."Line No.", ReturnRcptLine."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DistributeCharge
- Source: AllObjects.txt:2768103
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAs…) = True -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = True
    - DistributeCharge := CostCalcMgt.SplitItemLedgerEntriesExist(             TempItemLedgEntry,ReturnRcptLine."Quantity (Base)",ReturnRcptLine."Item Rcpt. Entry No.") (source line 2768091)
      - Upstream TempItemLedgEntry has no tracked assignment on this path
      - Upstream ReturnRcptLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAs…) = False -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = True
    - DistributeCharge := CostCalcMgt.SplitItemLedgerEntriesExist(             TempItemLedgEntry,ReturnRcptLine."Quantity (Base)",ReturnRcptLine."Item Rcpt. Entry No.") (source line 2768091)
      - Upstream TempItemLedgEntry has no tracked assignment on this path
      - Upstream ReturnRcptLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAs…) = True -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = False -> IF (NOT ItemTrackingMgt.CollectItemEntryRelation(TempItemLedgEntry,              DATABASE::"Return Rece…) = True
    - Unresolved incoming values: DistributeCharge
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Factor < 1
- Source: AllObjects.txt:2768112
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAs…) = True -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: Factor
  - Incoming path 2: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAs…) = False -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: Factor
  - Incoming path 3: IF (NOT ReturnRcptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAs…) = True -> IF (ReturnRcptLine."Item Rcpt. Entry No." <> 0) = False -> IF (NOT ItemTrackingMgt.CollectItemEntryRelation(TempItemLedgEntry,              DATABASE::"Return Rece…) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: Factor
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostItemChargePerShpt

IF condition: NOT SalesShptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAssgntSales."Applies-to Doc. Line No.")
- Source: AllObjects.txt:2768024
- Table field references:
  - TempItemChargeAssgntSales -> Table 5809 (Item Charge Assignment (Sales)).Applies-to Doc. No. [Field 13, Code20]
  - TempItemChargeAssgntSales -> Table 5809 (Item Charge Assignment (Sales)).Applies-to Doc. Line No. [Field 14, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemChargeAssgntSales."Applies-to Doc. No.", TempItemChargeAssgntSales."Applies-to Doc. Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesShptLine."Item Shpt. Entry No." <> 0
- Source: AllObjects.txt:2768030
- Table field references:
  - SalesShptLine -> Table 111 (Sales Shipment Line).Item Shpt. Entry No. [Field 39, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAss…) = True
    - Unresolved incoming values: SalesShptLine."Item Shpt. Entry No."
  - Incoming path 2: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAss…) = False
    - Unresolved incoming values: SalesShptLine."Item Shpt. Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTrackingMgt.CollectItemEntryRelation(TempItemLedgEntry,              DATABASE::"Sales Shipment Line",0,SalesShptLine."Document No.",              '',0,SalesShptLine."Line No.",-SalesShptLine."Quantity (Base)")
- Source: AllObjects.txt:2768036
- Table field references:
  - SalesShptLine -> Table 111 (Sales Shipment Line).Document No. [Field 3, Code20]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Line No. [Field 4, Integer]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Quantity (Base) [Field 5415, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = False
    - Unresolved incoming values: TempItemLedgEntry, DATABASE, SalesShptLine."Document No.", SalesShptLine."Line No.", SalesShptLine."Quantity (Base)"
  - Incoming path 2: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAss…) = False -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = False
    - Unresolved incoming values: TempItemLedgEntry, DATABASE, SalesShptLine."Document No.", SalesShptLine."Line No.", SalesShptLine."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DistributeCharge
- Source: AllObjects.txt:2768043
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = True
    - DistributeCharge := CostCalcMgt.SplitItemLedgerEntriesExist(             TempItemLedgEntry,-SalesShptLine."Quantity (Base)",SalesShptLine."Item Shpt. Entry No.") (source line 2768031)
      - Upstream TempItemLedgEntry has no tracked assignment on this path
      - Upstream SalesShptLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAss…) = False -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = True
    - DistributeCharge := CostCalcMgt.SplitItemLedgerEntriesExist(             TempItemLedgEntry,-SalesShptLine."Quantity (Base)",SalesShptLine."Item Shpt. Entry No.") (source line 2768031)
      - Upstream TempItemLedgEntry has no tracked assignment on this path
      - Upstream SalesShptLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = False -> IF (NOT ItemTrackingMgt.CollectItemEntryRelation(TempItemLedgEntry,              DATABASE::"Sales Shipm…) = True
    - Unresolved incoming values: DistributeCharge
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Factor < 1
- Source: AllObjects.txt:2768052
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: Factor
  - Incoming path 2: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAss…) = False -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: Factor
  - Incoming path 3: IF (NOT SalesShptLine.GET(            TempItemChargeAssgntSales."Applies-to Doc. No.",TempItemChargeAss…) = True -> IF (SalesShptLine."Item Shpt. Entry No." <> 0) = False -> IF (NOT ItemTrackingMgt.CollectItemEntryRelation(TempItemLedgEntry,              DATABASE::"Sales Shipm…) = True -> IF (DistributeCharge) = True
    - Unresolved incoming values: Factor
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostItemJnlLine

IF condition: NOT ItemJnlRollRndg
- Source: AllObjects.txt:2767639
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlRollRndg
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsATO
- Source: AllObjects.txt:2767663
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True
    - Unresolved incoming values: IsATO
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False
    - Unresolved incoming values: IsATO
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeShipped = 0
- Source: AllObjects.txt:2767695
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = True
    - Unresolved incoming values: QtyToBeShipped
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (IsATO) = True
    - Unresolved incoming values: QtyToBeShipped
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = False
    - Unresolved incoming values: QtyToBeShipped
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2767696
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = False -> IF (QtyToBeShipped = 0) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeInvoiced <> 0
- Source: AllObjects.txt:2767703
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = False -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2767706
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = False
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = False
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = False -> IF (QtyToBeShipped = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeInvoiced <> 0
- Source: AllObjects.txt:2767717
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = False -> IF (QtyToBeShipped = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: QtyToBeInvoiced
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Document No." = ''
- Source: AllObjects.txt:2767720
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Document No. [Field 7, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - ItemJnlLine."Document No." := ReturnRcptHeader."No." (source line 2767708)
      - Upstream ReturnRcptHeader."No." has no tracked assignment on this path
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - ItemJnlLine."Document No." := ReturnRcptHeader."No." (source line 2767708)
      - Upstream ReturnRcptHeader."No." has no tracked assignment on this path
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = False -> IF (QtyToBeShipped = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - ItemJnlLine."Document No." := ReturnRcptHeader."No." (source line 2767708)
      - Upstream ReturnRcptHeader."No." has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Credit Memo"
- Source: AllObjects.txt:2767721
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemJnlLine."Document No." = '') = True
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemJnlLine."Document No." = '') = True
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = False -> IF (QtyToBeShipped = 0) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemJnlLine."Document No." = '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeNo <> ''
- Source: AllObjects.txt:2767741
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: ItemChargeNo
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: ItemChargeNo
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = False -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: ItemChargeNo
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeInvoiced <> 0
- Source: AllObjects.txt:2767747
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemChargeNo <> '') = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 2: IF (NOT ItemJnlRollRndg) = False -> IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemChargeNo <> '') = True
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 3: IF (NOT ItemJnlRollRndg) = True -> IF (IsATO) = False -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemChargeNo <> '') = True
    - Unresolved incoming values: QtyToBeInvoiced
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: AllObjects.txt:2767749
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemChargeNo <> '') = True -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemChargeNo <> '') = True -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (IsATO) = False -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemChargeNo <> '') = True -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: AllObjects.txt:2767761
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemChargeNo <> '') = True -> IF (QtyToBeInvoiced <> 0) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (IsATO) = True -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemChargeNo <> '') = True -> IF (QtyToBeInvoiced <> 0) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (IsATO) = False -> IF (QtyToBeShipped = 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (QtyToBeInvoiced <> 0) = True -> IF (ItemChargeNo <> '') = True -> IF (QtyToBeInvoiced <> 0) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" <> ''
- Source: AllObjects.txt:2767768
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 3: CASE 
    - Unresolved incoming values: SalesHeader."Currency Code"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT JobContractLine
- Source: AllObjects.txt:2767784
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: JobContractLine
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: JobContractLine
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: JobContractLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item)
- Source: AllObjects.txt:2767785
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Exact Cost Reversing Mandatory [Field 6602, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT JobContractLine) = True
    - Unresolved incoming values: SalesSetup."Exact Cost Reversing Mandatory", Type
  - Incoming path 2: CASE  -> CASE  -> IF (NOT JobContractLine) = True
    - Unresolved incoming values: SalesSetup."Exact Cost Reversing Mandatory", Type
  - Incoming path 3: CASE  -> CASE  -> IF (NOT JobContractLine) = True
    - Unresolved incoming values: SalesSetup."Exact Cost Reversing Mandatory", Type
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2767786
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT JobContractLine) = True -> IF (SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item)) = True
  - Incoming path 2: CASE  -> CASE  -> IF (NOT JobContractLine) = True -> IF (SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item)) = True
  - Incoming path 3: CASE  -> CASE  -> IF (NOT JobContractLine) = True -> IF (SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item)) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0)
- Source: AllObjects.txt:2767791
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT JobContractLine) = True -> IF (SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item)) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> CASE  -> CASE 
    - Unresolved incoming values: Type, ItemJnlLine.Quantity
  - Incoming path 2: CASE  -> IF (NOT JobContractLine) = True -> IF (SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item)) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> CASE  -> CASE 
    - Unresolved incoming values: Type, ItemJnlLine.Quantity
  - Incoming path 3: CASE  -> IF (NOT JobContractLine) = True -> IF (SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item)) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> CASE  -> CASE 
    - Unresolved incoming values: Type, ItemJnlLine.Quantity
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShouldPostWhseJnlLine(SalesLine)
- Source: AllObjects.txt:2767792
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT JobContractLine) = True -> IF (SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item)) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> CASE  -> CASE  -> IF (("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0)) = True
    - Unresolved incoming values: SalesLine
  - Incoming path 2: IF (NOT JobContractLine) = True -> IF (SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item)) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> CASE  -> CASE  -> IF (("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0)) = True
    - Unresolved incoming values: SalesLine
  - Incoming path 3: IF (NOT JobContractLine) = True -> IF (SalesSetup."Exact Cost Reversing Mandatory" AND (Type = Type::Item)) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> CASE  -> CASE  -> IF (("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0)) = True
    - Unresolved incoming values: SalesLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeShippedBase <> 0
- Source: AllObjects.txt:2767797
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0)) = True -> IF (ShouldPostWhseJnlLine(SalesLine)) = True -> CASE  -> CASE 
    - Unresolved incoming values: QtyToBeShippedBase
  - Incoming path 2: CASE  -> CASE  -> IF (("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0)) = True -> IF (ShouldPostWhseJnlLine(SalesLine)) = True -> CASE  -> CASE 
    - Unresolved incoming values: QtyToBeShippedBase
  - Incoming path 3: CASE  -> CASE  -> IF (("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0)) = True -> IF (ShouldPostWhseJnlLine(SalesLine)) = True -> CASE  -> CASE 
    - Unresolved incoming values: QtyToBeShippedBase
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2767798
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0)) = True -> IF (ShouldPostWhseJnlLine(SalesLine)) = True -> CASE  -> CASE  -> IF (QtyToBeShippedBase <> 0) = True
  - Incoming path 2: CASE  -> IF (("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0)) = True -> IF (ShouldPostWhseJnlLine(SalesLine)) = True -> CASE  -> CASE  -> IF (QtyToBeShippedBase <> 0) = True
  - Incoming path 3: CASE  -> IF (("Location Code" <> '') AND (Type = Type::Item) AND (ItemJnlLine.Quantity <> 0)) = True -> IF (ShouldPostWhseJnlLine(SalesLine)) = True -> CASE  -> CASE  -> IF (QtyToBeShippedBase <> 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckApplFromItemEntry AND (NOT IsServiceItem)
- Source: AllObjects.txt:2767805
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ShouldPostWhseJnlLine(SalesLine)) = True -> CASE  -> CASE  -> IF (QtyToBeShippedBase <> 0) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> CASE 
    - Unresolved incoming values: CheckApplFromItemEntry, IsServiceItem
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: CheckApplFromItemEntry, IsServiceItem
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: CheckApplFromItemEntry, IsServiceItem
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification)
- Source: AllObjects.txt:2767811
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TempHandlingSpecification
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TempHandlingSpecification
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TempHandlingSpecification
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.FINDSET
- Source: AllObjects.txt:2767812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification)) = True
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 2: CASE  -> CASE  -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification)) = True
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - Incoming path 3: CASE  -> CASE  -> IF (ItemJnlPostLine.CollectTrackingSpecification(TempHandlingSpecification)) = True
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.INSERT
- Source: AllObjects.txt:2767821
- Table field references:
  - TempTrackingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TempTrackingSpecification.INSERT
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TempTrackingSpecification.INSERT
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TempTrackingSpecification.INSERT
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToBeInvoiced <> 0
- Source: AllObjects.txt:2767822
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: QtyToBeInvoiced
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: QtyToBeInvoiced
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecificationInv.INSERT
- Source: AllObjects.txt:2767824
- Table field references:
  - TempTrackingSpecificationInv.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: TempTrackingSpecificationInv.INSERT
  - Incoming path 2: CASE  -> CASE  -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: TempTrackingSpecificationInv.INSERT
  - Incoming path 3: CASE  -> CASE  -> IF (QtyToBeInvoiced <> 0) = True
    - Unresolved incoming values: TempTrackingSpecificationInv.INSERT
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostWhseJnlLine
- Source: AllObjects.txt:2767826
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseTrackingSpecification.INSERT
- Source: AllObjects.txt:2767828
- Table field references:
  - TempWhseTrackingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
    - Unresolved incoming values: TempWhseTrackingSpecification.INSERT
  - Incoming path 2: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
    - Unresolved incoming values: TempWhseTrackingSpecification.INSERT
  - Incoming path 3: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
    - Unresolved incoming values: TempWhseTrackingSpecification.INSERT
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostWhseJnlLine
- Source: AllObjects.txt:2767831
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: PostWhseJnlLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine2.FINDSET
- Source: AllObjects.txt:2767833
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
    - Unresolved incoming values: TempWhseJnlLine2.FINDSET
  - Incoming path 2: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
    - Unresolved incoming values: TempWhseJnlLine2.FINDSET
  - Incoming path 3: CASE  -> CASE  -> IF (PostWhseJnlLine) = True
    - Unresolved incoming values: TempWhseJnlLine2.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND SalesHeader.Invoice
- Source: AllObjects.txt:2767840
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Invoice [Field 58, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Type, SalesHeader.Invoice
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Type, SalesHeader.Invoice
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Type, SalesHeader.Invoice
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemChargeAssgntSales.FINDSET
- Source: AllObjects.txt:2767847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((Type = Type::Item) AND SalesHeader.Invoice) = True
    - Unresolved incoming values: TempItemChargeAssgntSales.FINDSET
  - Incoming path 2: CASE  -> CASE  -> IF ((Type = Type::Item) AND SalesHeader.Invoice) = True
    - Unresolved incoming values: TempItemChargeAssgntSales.FINDSET
  - Incoming path 3: CASE  -> CASE  -> IF ((Type = Type::Item) AND SalesHeader.Invoice) = True
    - Unresolved incoming values: TempItemChargeAssgntSales.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemChargeSalesLine."Qty. to Invoice" <> 0) OR                    (ABS(ItemChargeSalesLine."Qty. Assigned") < ABS(ItemChargeSalesLine."Quantity Invoiced"))
- Source: AllObjects.txt:2767852
- Table field references:
  - ItemChargeSalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - ItemChargeSalesLine -> Table 37 (Sales Line).Qty. Assigned [Field 5802, Decimal]
  - ItemChargeSalesLine -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ItemChargeSalesLine."Qty. to Invoice", ItemChargeSalesLine."Qty. Assigned", ItemChargeSalesLine."Quantity Invoiced"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: ItemChargeSalesLine."Qty. to Invoice", ItemChargeSalesLine."Qty. Assigned", ItemChargeSalesLine."Quantity Invoiced"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ItemChargeSalesLine."Qty. to Invoice", ItemChargeSalesLine."Qty. Assigned", ItemChargeSalesLine."Quantity Invoiced"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostJobContractLine

IF condition: SalesLine."Job Contract Entry No." = 0
- Source: AllObjects.txt:2770824
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Job Contract Entry No. [Field 1002, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Job Contract Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesHeader."Document Type" <> SalesHeader."Document Type"::Invoice) AND          (SalesHeader."Document Type" <> SalesHeader."Document Type"::"Credit Memo")
- Source: AllObjects.txt:2770826
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Job Contract Entry No." = 0) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (SalesLine."Job Contract Entry No." = 0) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Invoice
- Source: AllObjects.txt:2770834
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Job Contract Entry No." = 0) = True -> IF ((SalesHeader."Document Type" <> SalesHeader."Document Type"::Invoice) AND          (SalesHeader."Do…) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (SalesLine."Job Contract Entry No." = 0) = False -> IF ((SalesHeader."Document Type" <> SalesHeader."Document Type"::Invoice) AND          (SalesHeader."Do…) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF (SalesLine."Job Contract Entry No." = 0) = True -> IF ((SalesHeader."Document Type" <> SalesHeader."Document Type"::Invoice) AND          (SalesHeader."Do…) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::"Credit Memo"
- Source: AllObjects.txt:2770836
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Job Contract Entry No." = 0) = True -> IF ((SalesHeader."Document Type" <> SalesHeader."Document Type"::Invoice) AND          (SalesHeader."Do…) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Invoice) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: IF (SalesLine."Job Contract Entry No." = 0) = False -> IF ((SalesHeader."Document Type" <> SalesHeader."Document Type"::Invoice) AND          (SalesHeader."Do…) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Invoice) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: IF (SalesLine."Job Contract Entry No." = 0) = True -> IF ((SalesHeader."Document Type" <> SalesHeader."Document Type"::Invoice) AND          (SalesHeader."Do…) = False -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Invoice) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostStampDutyEntry

IF condition: "Currency Code" = ''
- Source: AllObjects.txt:2772462
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.PostWhseShptLines

IF condition: ATOLineFound
- Source: AllObjects.txt:2771744
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ATOLineFound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NonATOLineFound
- Source: AllObjects.txt:2771746
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ATOLineFound) = True
    - Unresolved incoming values: NonATOLineFound
  - Incoming path 2: IF (ATOLineFound) = False
    - Unresolved incoming values: NonATOLineFound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLineFound AND (ATOWhseShptLine."Qty. to Ship (Base)" > 0)
- Source: AllObjects.txt:2771753
- Table field references:
  - ATOWhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. to Ship (Base) [Field 22, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ATOLineFound) = True -> IF (NonATOLineFound) = True
    - Unresolved incoming values: ATOLineFound, ATOWhseShptLine."Qty. to Ship (Base)"
  - Incoming path 2: IF (ATOLineFound) = False -> IF (NonATOLineFound) = True
    - Unresolved incoming values: ATOLineFound, ATOWhseShptLine."Qty. to Ship (Base)"
  - Incoming path 3: IF (ATOLineFound) = True -> IF (NonATOLineFound) = False
    - Unresolved incoming values: ATOLineFound, ATOWhseShptLine."Qty. to Ship (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NonATOLineFound AND (NonATOWhseShptLine."Qty. to Ship (Base)" > 0)
- Source: AllObjects.txt:2771756
- Table field references:
  - NonATOWhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. to Ship (Base) [Field 22, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ATOLineFound) = True -> IF (NonATOLineFound) = True -> IF (ATOLineFound AND (ATOWhseShptLine."Qty. to Ship (Base)" > 0)) = True
    - Unresolved incoming values: NonATOLineFound, NonATOWhseShptLine."Qty. to Ship (Base)"
  - Incoming path 2: IF (ATOLineFound) = False -> IF (NonATOLineFound) = True -> IF (ATOLineFound AND (ATOWhseShptLine."Qty. to Ship (Base)" > 0)) = True
    - Unresolved incoming values: NonATOLineFound, NonATOWhseShptLine."Qty. to Ship (Base)"
  - Incoming path 3: IF (ATOLineFound) = True -> IF (NonATOLineFound) = False -> IF (ATOLineFound AND (ATOWhseShptLine."Qty. to Ship (Base)" > 0)) = True
    - Unresolved incoming values: NonATOLineFound, NonATOWhseShptLine."Qty. to Ship (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.ReopenAsmOrders

IF condition: TempAsmHeader.FIND('-')
- Source: AllObjects.txt:2771571
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.RoundAmount

IF condition: "Units per Parcel" > 0
- Source: AllObjects.txt:2768615
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" <> ''
- Source: AllObjects.txt:2768623
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Posting Date" = 0D
- Source: AllObjects.txt:2768624
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Posting Date"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::" "
- Source: AllObjects.txt:2768639
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: AllObjects.txt:2768640
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoVAT
- Source: AllObjects.txt:2768653
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SaveInvoiceSpecification

IF condition: TempInvoicingSpecification.FINDSET
- Source: AllObjects.txt:2770075
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempInvoicingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrackingSpecification.INSERT
- Source: AllObjects.txt:2770080
- Table field references:
  - TempTrackingSpecification.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempInvoicingSpecification.FINDSET) = True
    - Unresolved incoming values: TempTrackingSpecification.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempInvoicingSpecification."Qty. to Invoice (Base)" = TempInvoicingSpecification."Quantity Invoiced (Base)"
- Source: AllObjects.txt:2770083
- Table field references:
  - TempInvoicingSpecification.Qty. to Invoice (Base) Quantity Invoiced (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempInvoicingSpecification.FINDSET) = True -> IF (NOT TempTrackingSpecification.INSERT) = True
    - Unresolved incoming values: TempInvoicingSpecification."Qty. to Invoice (Base)", TempInvoicingSpecification."Quantity Invoiced (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SaveTempWhseSplitSpec

IF condition: TempHandlingSpecification.FINDSET
- Source: AllObjects.txt:2770189
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempHandlingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SendEmailFP

IF condition: StartDate > D
- Source: AllObjects.txt:2772010
- Assignment provenance: path_specific; symbolic only, not evaluated
    - D := DMY2DATE(day, month, year) (source line 2772009)
      - Upstream day has no tracked assignment on this path
      - Upstream month has no tracked assignment on this path
    - Unresolved incoming values: StartDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StartDate = 0D
- Source: AllObjects.txt:2772016
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate > D) = True
    - Unresolved incoming values: StartDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine.FINDLAST
- Source: AllObjects.txt:2772022
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate > D) = True -> IF (StartDate = 0D) = True
    - Unresolved incoming values: NoSeriesLine.FINDLAST
  - Incoming path 2: IF (StartDate > D) = True -> IF (StartDate = 0D) = False
    - Unresolved incoming values: NoSeriesLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine.FINDLAST
- Source: AllObjects.txt:2772029
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate > D) = True -> IF (StartDate = 0D) = True -> IF (NoSeriesLine.FINDLAST) = True
    - Unresolved incoming values: NoSeriesLine.FINDLAST
  - Incoming path 2: IF (StartDate > D) = True -> IF (StartDate = 0D) = False -> IF (NoSeriesLine.FINDLAST) = True
    - Unresolved incoming values: NoSeriesLine.FINDLAST
  - Incoming path 3: IF (StartDate > D) = True -> IF (StartDate = 0D) = True -> IF (NoSeriesLine.FINDLAST) = False
    - Unresolved incoming values: NoSeriesLine.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MaxNoSeries <> ''
- Source: AllObjects.txt:2772034
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate > D) = True -> IF (StartDate = 0D) = True -> IF (NoSeriesLine.FINDLAST) = True -> IF (NoSeriesLine.FINDLAST) = True
    - MaxNoSeries := NoSeriesLine."Ending No." (source line 2772030)
      - Upstream NoSeriesLine."Ending No." has no tracked assignment on this path
  - Incoming path 2: IF (StartDate > D) = True -> IF (StartDate = 0D) = False -> IF (NoSeriesLine.FINDLAST) = True -> IF (NoSeriesLine.FINDLAST) = True
    - MaxNoSeries := NoSeriesLine."Ending No." (source line 2772030)
      - Upstream NoSeriesLine."Ending No." has no tracked assignment on this path
  - Incoming path 3: IF (StartDate > D) = True -> IF (StartDate = 0D) = True -> IF (NoSeriesLine.FINDLAST) = False -> IF (NoSeriesLine.FINDLAST) = True
    - MaxNoSeries := NoSeriesLine."Ending No." (source line 2772030)
      - Upstream NoSeriesLine."Ending No." has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (int_maxseries - int_taxseries) = 5000
- Source: AllObjects.txt:2772056
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate > D) = True -> IF (StartDate = 0D) = True -> IF (NoSeriesLine.FINDLAST) = True -> IF (NoSeriesLine.FINDLAST) = True -> IF (MaxNoSeries <> '') = True
    - Unresolved incoming values: int_maxseries, int_taxseries
  - Incoming path 2: IF (StartDate > D) = True -> IF (StartDate = 0D) = False -> IF (NoSeriesLine.FINDLAST) = True -> IF (NoSeriesLine.FINDLAST) = True -> IF (MaxNoSeries <> '') = True
    - Unresolved incoming values: int_maxseries, int_taxseries
  - Incoming path 3: IF (StartDate > D) = True -> IF (StartDate = 0D) = True -> IF (NoSeriesLine.FINDLAST) = False -> IF (NoSeriesLine.FINDLAST) = True -> IF (MaxNoSeries <> '') = True
    - Unresolved incoming values: int_maxseries, int_taxseries
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries.FINDFIRST
- Source: AllObjects.txt:2772066
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate > D) = True -> IF (StartDate = 0D) = True -> IF (NoSeriesLine.FINDLAST) = True -> IF (NoSeriesLine.FINDLAST) = True -> IF (MaxNoSeries <> '') = True -> IF ((int_maxseries - int_taxseries) = 5000) = True
    - Unresolved incoming values: NoSeries.FINDFIRST
  - Incoming path 2: IF (StartDate > D) = True -> IF (StartDate = 0D) = False -> IF (NoSeriesLine.FINDLAST) = True -> IF (NoSeriesLine.FINDLAST) = True -> IF (MaxNoSeries <> '') = True -> IF ((int_maxseries - int_taxseries) = 5000) = True
    - Unresolved incoming values: NoSeries.FINDFIRST
  - Incoming path 3: IF (StartDate > D) = True -> IF (StartDate = 0D) = True -> IF (NoSeriesLine.FINDLAST) = False -> IF (NoSeriesLine.FINDLAST) = True -> IF (MaxNoSeries <> '') = True -> IF ((int_maxseries - int_taxseries) = 5000) = True
    - Unresolved incoming values: NoSeries.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.FINDFIRST
- Source: AllObjects.txt:2772070
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate = 0D) = True -> IF (NoSeriesLine.FINDLAST) = True -> IF (NoSeriesLine.FINDLAST) = True -> IF (MaxNoSeries <> '') = True -> IF ((int_maxseries - int_taxseries) = 5000) = True -> IF (NoSeries.FINDFIRST) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 2: IF (StartDate = 0D) = False -> IF (NoSeriesLine.FINDLAST) = True -> IF (NoSeriesLine.FINDLAST) = True -> IF (MaxNoSeries <> '') = True -> IF ((int_maxseries - int_taxseries) = 5000) = True -> IF (NoSeries.FINDFIRST) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - Incoming path 3: IF (StartDate = 0D) = True -> IF (NoSeriesLine.FINDLAST) = False -> IF (NoSeriesLine.FINDLAST) = True -> IF (MaxNoSeries <> '') = True -> IF ((int_maxseries - int_taxseries) = 5000) = True -> IF (NoSeries.FINDFIRST) = True
    - Unresolved incoming values: UserSetup.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SetItemEntryRelation

IF condition: TrackingSpecificationExists
- Source: AllObjects.txt:2771495
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasATOShippedNotInvoiced
- Source: AllObjects.txt:2771499
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecificationExists) = False
    - Unresolved incoming values: HasATOShippedNotInvoiced
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.ShouldPostWhseJnlLine

IF condition: (("Document Type" IN ["Document Type"::Invoice,"Document Type"::"Credit Memo"]) AND             Location."Directed Put-away and Pick") OR            (Location."Bin Mandatory" AND NOT (WhseShip OR WhseReceive OR InvtPickPutaway OR "Drop Shi…
- Source: AllObjects.txt:2767871
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick", Location."Bin Mandatory", WhseShip, WhseReceive, InvtPickPutaway
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SortLines

IF condition: GLSetup.OptimGLEntLockForMultiuserEnv
- Source: AllObjects.txt:2771355
- Table field references:
  - GLSetup.OptimGLEntLockForMultiuserEnv: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup.OptimGLEntLockForMultiuserEnv
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLines2

IF condition: OldSalesLine.FINDSET
- Source: AllObjects.txt:2768865
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldSalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: AllObjects.txt:2768869
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2768876
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineQty <> 0
- Source: AllObjects.txt:2768884
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General)
    - Unresolved incoming values: SalesLineQty
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing)
    - Unresolved incoming values: SalesLineQty
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: SalesLineQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine.Amount <> 0) AND NOT RoundingLineInserted
- Source: AllObjects.txt:2768885
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True
    - Unresolved incoming values: SalesLine.Amount, RoundingLineInserted
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine.Amount = 0
- Source: AllObjects.txt:2768886
- Table field references:
  - TotalSalesLine -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalSalesLine.Amount
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine."VAT %" <> SalesLine."VAT %"
- Source: AllObjects.txt:2768889
- Table field references:
  - TotalSalesLine.VAT % VAT %: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %", SalesLine."VAT %"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND CalcAdCostLCY
- Source: AllObjects.txt:2768893
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - Incoming path 3: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True
    - Unresolved incoming values: QtyType, InsertSalesLine, CalcAdCostLCY
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertSalesLine
- Source: AllObjects.txt:2768902
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - Incoming path 3: CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesLineQty <> 0) = True -> IF ((SalesLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalSalesLine.Amount = 0) = True -> IF ((QtyType IN [QtyType::General,QtyType::Invoicing]) AND                  NOT InsertSalesLine AND Cal…) = True
    - Unresolved incoming values: InsertSalesLine
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: AllObjects.txt:2768906
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: CASE 
    - Unresolved incoming values: RoundingLineInserted
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLineRetrieved AND SalesSetup."Invoice Rounding"
- Source: AllObjects.txt:2768911
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 2768910)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 2768910)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 2768910)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLinesTemp

IF condition: TotalSalesLineLCY.Amount = 0
- Source: AllObjects.txt:2768835
- Table field references:
  - TotalSalesLineLCY -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalSalesLineLCY.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine."VAT %" = 0
- Source: AllObjects.txt:2768840
- Table field references:
  - TotalSalesLine -> Table 37 (Sales Line).VAT % [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalSalesLineLCY.Amount = 0) = True
    - Unresolved incoming values: TotalSalesLine."VAT %"
  - Incoming path 2: IF (TotalSalesLineLCY.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SynchBOMSerialNo

IF condition: NOT ServItemTmpCmp3.FIND('-')
- Source: AllObjects.txt:2771054
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ServItemTmp3.FIND('-')
- Source: AllObjects.txt:2771057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServItemTmpCmp3.FIND('-')) = True
  - Incoming path 2: IF (NOT ServItemTmpCmp3.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSalesShipMntLine.INSERT
- Source: AllObjects.txt:2771065
- Table field references:
  - TempSalesShipMntLine.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServItemTmpCmp3.FIND('-')) = True -> IF (NOT ServItemTmp3.FIND('-')) = True
    - Unresolved incoming values: TempSalesShipMntLine.INSERT
  - Incoming path 2: IF (NOT ServItemTmpCmp3.FIND('-')) = False -> IF (NOT ServItemTmp3.FIND('-')) = True
    - Unresolved incoming values: TempSalesShipMntLine.INSERT
  - Incoming path 3: IF (NOT ServItemTmpCmp3.FIND('-')) = True -> IF (NOT ServItemTmp3.FIND('-')) = False
    - Unresolved incoming values: TempSalesShipMntLine.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSalesShipMntLine.FIND('-')
- Source: AllObjects.txt:2771068
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServItemTmpCmp3.FIND('-')) = True -> IF (NOT ServItemTmp3.FIND('-')) = True -> IF (TempSalesShipMntLine.INSERT) = True
  - Incoming path 2: IF (NOT ServItemTmpCmp3.FIND('-')) = False -> IF (NOT ServItemTmp3.FIND('-')) = True -> IF (TempSalesShipMntLine.INSERT) = True
  - Incoming path 3: IF (NOT ServItemTmpCmp3.FIND('-')) = True -> IF (NOT ServItemTmp3.FIND('-')) = False -> IF (TempSalesShipMntLine.INSERT) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServItemTmp3.FIND('-')
- Source: AllObjects.txt:2771080
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServItemTmpCmp3.FIND('-')) = True -> IF (NOT ServItemTmp3.FIND('-')) = True -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True
  - Incoming path 2: IF (NOT ServItemTmpCmp3.FIND('-')) = False -> IF (NOT ServItemTmp3.FIND('-')) = True -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True
  - Incoming path 3: IF (NOT ServItemTmpCmp3.FIND('-')) = True -> IF (NOT ServItemTmp3.FIND('-')) = False -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ServItemTmpCmp3.FIND('-')
- Source: AllObjects.txt:2771084
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServItemTmpCmp3.FIND('-')) = True -> IF (NOT ServItemTmp3.FIND('-')) = True -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True
  - Incoming path 2: IF (NOT ServItemTmpCmp3.FIND('-')) = False -> IF (NOT ServItemTmp3.FIND('-')) = True -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True
  - Incoming path 3: IF (NOT ServItemTmpCmp3.FIND('-')) = True -> IF (NOT ServItemTmp3.FIND('-')) = False -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')
- Source: AllObjects.txt:2771094
- Table field references:
  - ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServItemTmpCmp3.FIND('-')) = True -> IF (NOT ServItemTmp3.FIND('-')) = True -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True -> IF (ServItemTmpCmp3.FIND('-')) = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4
  - Incoming path 2: IF (NOT ServItemTmpCmp3.FIND('-')) = False -> IF (NOT ServItemTmp3.FIND('-')) = True -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True -> IF (ServItemTmpCmp3.FIND('-')) = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4
  - Incoming path 3: IF (NOT ServItemTmpCmp3.FIND('-')) = True -> IF (NOT ServItemTmp3.FIND('-')) = False -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True -> IF (ServItemTmpCmp3.FIND('-')) = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry2.NEXT = 0
- Source: AllObjects.txt:2771102
- Table field references:
  - ItemLedgEntry2.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ServItemTmp3.FIND('-')) = True -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True -> IF (ServItemTmpCmp3.FIND('-')) = True -> IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) = True
    - Unresolved incoming values: ItemLedgEntry2.NEXT
  - Incoming path 2: IF (NOT ServItemTmp3.FIND('-')) = True -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True -> IF (ServItemTmpCmp3.FIND('-')) = True -> IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) = True
    - Unresolved incoming values: ItemLedgEntry2.NEXT
  - Incoming path 3: IF (NOT ServItemTmp3.FIND('-')) = False -> IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True -> IF (ServItemTmpCmp3.FIND('-')) = True -> IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) = True
    - Unresolved incoming values: ItemLedgEntry2.NEXT
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry2.FINDSET
- Source: AllObjects.txt:2771106
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True -> IF (ServItemTmpCmp3.FIND('-')) = True -> IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) = True -> IF (ItemLedgEntry2.NEXT = 0) = True
    - Unresolved incoming values: ItemLedgEntry2.FINDSET
  - Incoming path 2: IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True -> IF (ServItemTmpCmp3.FIND('-')) = True -> IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) = True -> IF (ItemLedgEntry2.NEXT = 0) = True
    - Unresolved incoming values: ItemLedgEntry2.FINDSET
  - Incoming path 3: IF (TempSalesShipMntLine.INSERT) = True -> IF (NOT TempSalesShipMntLine.FIND('-')) = True -> IF (ServItemTmp3.FIND('-')) = True -> IF (ServItemTmpCmp3.FIND('-')) = True -> IF (ItemLedgEntry.FINDFIRST AND ServItemTmpCmp4.FIND('-')) = True -> IF (ItemLedgEntry2.NEXT = 0) = True
    - Unresolved incoming values: ItemLedgEntry2.FINDSET
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry2.FINDFIRST
- Source: AllObjects.txt:2771118
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TempItemLedgEntry2.FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempItemLedgEntry2.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempItemLedgEntry2.FINDFIRST
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.TestDeleteHeader

IF condition: ("Shipping No. Series" <> '') AND ("Shipping No." <> '')
- Source: AllObjects.txt:2768958
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')
- Source: AllObjects.txt:2768966
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = True
  - Incoming path 2: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND             ("Posting No." <> '') OR             ("Document Type" = "Document Type"::Invoice) AND             ("No. Ser…
- Source: AllObjects.txt:2768974
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = True -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True
  - Incoming path 2: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = False -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True
  - Incoming path 3: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = True -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting No." <> ''
- Source: AllObjects.txt:2768981
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = True -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True
  - Incoming path 2: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = False -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True
  - Incoming path 3: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = True -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = False -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::Invoice
- Source: AllObjects.txt:2768986
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = True -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True
  - Incoming path 2: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = False -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True
  - Incoming path 3: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = True -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = False -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND             ("Posting No." <> '') OR             ("Document Type" = "Document Type"::"Credit Memo") AND …
- Source: AllObjects.txt:2769000
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = True -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True
  - Incoming path 2: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = False -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True
  - Incoming path 3: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = True -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = False -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting No." <> ''
- Source: AllObjects.txt:2769007
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = True -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True
  - Incoming path 2: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = False -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True
  - Incoming path 3: IF (("Shipping No. Series" <> '') AND ("Shipping No." <> '')) = True -> IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = False -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepayment No. Series" <> '') AND ("Prepayment No." <> '')
- Source: AllObjects.txt:2769015
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True
  - Incoming path 2: IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True
  - Incoming path 3: IF (("Return Receipt No. Series" <> '') AND ("Return Receipt No." <> '')) = False -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True
  - 57 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepmt. Cr. Memo No. Series" <> '') AND ("Prepmt. Cr. Memo No." <> '')
- Source: AllObjects.txt:2769029
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True -> IF (("Prepayment No. Series" <> '') AND ("Prepayment No." <> '')) = True
  - Incoming path 2: IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True -> IF (("Prepayment No. Series" <> '') AND ("Prepayment No." <> '')) = True
  - Incoming path 3: IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::Order,"Document …) = True -> IF ("Posting No." <> '') = True -> IF ("Document Type" = "Document Type"::Invoice) = True -> IF (("Posting No. Series" <> '') AND            (("Document Type" IN ["Document Type"::"Return Order","…) = True -> IF ("Posting No." <> '') = True -> IF (("Prepayment No. Series" <> '') AND ("Prepayment No." <> '')) = True
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.TestGetShipmentPPmtAmtToDeduct

IF condition: SalesLine2.ISEMPTY
- Source: AllObjects.txt:2770952
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.FINDSET
- Source: AllObjects.txt:2770956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True
    - Unresolved incoming values: SalesLine2.FINDSET
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False
    - Unresolved incoming values: SalesLine2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSalesShptLine.INSERT
- Source: AllObjects.txt:2770962
- Table field references:
  - TempSalesShptLine.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True
    - Unresolved incoming values: TempSalesShptLine.INSERT
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True
    - Unresolved incoming values: TempSalesShptLine.INSERT
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False
    - Unresolved incoming values: TempSalesShptLine.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.")
- Source: AllObjects.txt:2770964
- Table field references:
  - SalesLine2 -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Order No. [Field 65, Code20]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Order Line No. [Field 66, Integer]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True
    - Unresolved incoming values: SalesLine2."Document Type", SalesShptLine."Order No.", SalesShptLine."Order Line No."
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True
    - Unresolved incoming values: SalesLine2."Document Type", SalesShptLine."Order No.", SalesShptLine."Order Line No."
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True
    - Unresolved incoming values: SalesLine2."Document Type", SalesShptLine."Order No.", SalesShptLine."Order Line No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSalesLine3.FINDSET
- Source: AllObjects.txt:2770978
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True
    - Unresolved incoming values: TempSalesLine3.FINDSET
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True
    - Unresolved incoming values: TempSalesLine3.FINDSET
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True
    - Unresolved incoming values: TempSalesLine3.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct
- Source: AllObjects.txt:2770987
- Table field references:
  - TempTotalSalesLine -> Table 37 (Sales Line).Prepmt Amt to Deduct [Field 121, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempTotalSalesLine."Qty. to Invoice" = SalesLine2.Quantity - SalesLine2."Quantity Invoiced") AND                    (TempTotalSalesLine."Prepmt Amt to Deduct" <> MaxAmtToDeduct)
- Source: AllObjects.txt:2770990
- Table field references:
  - TempTotalSalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesLine2 -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
  - TempTotalSalesLine -> Table 37 (Sales Line).Prepmt Amt to Deduct [Field 121, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True -> IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesLine2.Quantity, SalesLine2."Quantity Invoiced", TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False -> IF (SalesLine2.FINDSET) = True -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True -> IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesLine2.Quantity, SalesLine2."Quantity Invoiced", TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 3: IF (SalesLine2.ISEMPTY) = True -> IF (SalesLine2.FINDSET) = False -> IF (TempSalesShptLine.INSERT) = True -> IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLin…) = True -> IF (TempSalesLine3.FINDSET) = True -> IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesLine2.Quantity, SalesLine2."Quantity Invoiced", TempTotalSalesLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.TransferReservFromPurchLine

IF condition: QtyToBeShippedBase = 0
- Source: AllObjects.txt:2770264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToBeShippedBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.ISEMPTY
- Source: AllObjects.txt:2770277
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification2.ISEMPTY
- Source: AllObjects.txt:2770280
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True -> IF (NOT ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: TempTrackingSpecification2.ISEMPTY
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False -> IF (NOT ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: TempTrackingSpecification2.ISEMPTY
  - Incoming path 3: IF (QtyToBeShippedBase = 0) = True -> IF (NOT ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: TempTrackingSpecification2.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: -TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0
- Source: AllObjects.txt:2770287
- Table field references:
  - TempTrackingSpecification2 -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True -> IF (NOT ReservEntry.ISEMPTY) = True -> IF (TempTrackingSpecification2.ISEMPTY) = False
    - Unresolved incoming values: TempTrackingSpecification2."Quantity (Base)", QtyToBeShippedBase
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False -> IF (NOT ReservEntry.ISEMPTY) = True -> IF (TempTrackingSpecification2.ISEMPTY) = False
    - Unresolved incoming values: TempTrackingSpecification2."Quantity (Base)", QtyToBeShippedBase
  - Incoming path 3: IF (QtyToBeShippedBase = 0) = True -> IF (NOT ReservEntry.ISEMPTY) = False -> IF (TempTrackingSpecification2.ISEMPTY) = False
    - Unresolved incoming values: TempTrackingSpecification2."Quantity (Base)", QtyToBeShippedBase
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainingQuantity <> 0
- Source: AllObjects.txt:2770296
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True -> IF (NOT ReservEntry.ISEMPTY) = True -> IF (TempTrackingSpecification2.ISEMPTY) = False -> IF (-TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0) = True
    - RemainingQuantity := ReservePurchLine.TransferPurchLineToItemJnlLine(               PurchOrderLine,ItemJnlLine,               -TempTrackingSpecification2."Qty. to Handle (Base)",CheckApplToItemEntry) (source line 2770292)
      - Upstream PurchOrderLine has no tracked assignment on this path
      - Upstream ItemJnlLine has no tracked assignment on this path
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False -> IF (NOT ReservEntry.ISEMPTY) = True -> IF (TempTrackingSpecification2.ISEMPTY) = False -> IF (-TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0) = True
    - RemainingQuantity := ReservePurchLine.TransferPurchLineToItemJnlLine(               PurchOrderLine,ItemJnlLine,               -TempTrackingSpecification2."Qty. to Handle (Base)",CheckApplToItemEntry) (source line 2770292)
      - Upstream PurchOrderLine has no tracked assignment on this path
      - Upstream ItemJnlLine has no tracked assignment on this path
  - Incoming path 3: IF (QtyToBeShippedBase = 0) = True -> IF (NOT ReservEntry.ISEMPTY) = False -> IF (TempTrackingSpecification2.ISEMPTY) = False -> IF (-TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0) = True
    - RemainingQuantity := ReservePurchLine.TransferPurchLineToItemJnlLine(               PurchOrderLine,ItemJnlLine,               -TempTrackingSpecification2."Qty. to Handle (Base)",CheckApplToItemEntry) (source line 2770292)
      - Upstream PurchOrderLine has no tracked assignment on this path
      - Upstream ItemJnlLine has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.TransferReservToItemJnlLine

IF condition: QtyToBeShippedBase = 0
- Source: AllObjects.txt:2770203
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToBeShippedBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesOrderLine."Drop Shipment"
- Source: AllObjects.txt:2770207
- Table field references:
  - SalesOrderLine -> Table 37 (Sales Line).Drop Shipment [Field 73, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True
    - Unresolved incoming values: SalesOrderLine."Drop Shipment"
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False
    - Unresolved incoming values: SalesOrderLine."Drop Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HasSpecificTracking(SalesOrderLine."No.") AND HasInvtPickLine(SalesOrderLine)
- Source: AllObjects.txt:2770208
- Table field references:
  - SalesOrderLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True -> IF (NOT SalesOrderLine."Drop Shipment") = True
    - Unresolved incoming values: SalesOrderLine."No.", SalesOrderLine
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False -> IF (NOT SalesOrderLine."Drop Shipment") = True
    - Unresolved incoming values: SalesOrderLine."No.", SalesOrderLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification2.ISEMPTY
- Source: AllObjects.txt:2770226
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True -> IF (NOT SalesOrderLine."Drop Shipment") = False
    - Unresolved incoming values: TempTrackingSpecification2.ISEMPTY
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False -> IF (NOT SalesOrderLine."Drop Shipment") = False
    - Unresolved incoming values: TempTrackingSpecification2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification2."Quantity (Base)" / QtyToBeShippedBase < 0
- Source: AllObjects.txt:2770238
- Table field references:
  - TempTrackingSpecification2 -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToBeShippedBase = 0) = True -> IF (NOT SalesOrderLine."Drop Shipment") = False -> IF (TempTrackingSpecification2.ISEMPTY) = False
    - Unresolved incoming values: TempTrackingSpecification2."Quantity (Base)", QtyToBeShippedBase
  - Incoming path 2: IF (QtyToBeShippedBase = 0) = False -> IF (NOT SalesOrderLine."Drop Shipment") = False -> IF (TempTrackingSpecification2.ISEMPTY) = False
    - Unresolved incoming values: TempTrackingSpecification2."Quantity (Base)", QtyToBeShippedBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateAssocOrder

IF condition: DropShipPostBuffer.ISEMPTY
- Source: AllObjects.txt:2768238
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DropShipPostBuffer.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateBlanketOrderLine

IF condition: SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2769112
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((Ship AND (SalesLine."Qty. to Ship" <> 0)) OR           (Receive AND (SalesLine."Return Qty. to Receive" <> 0)) OR           (Invoice AND (Sa…
- Source: AllObjects.txt:2769114
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Blanket Order No. [Field 97, Code20]
  - SalesLine -> Table 37 (Sales Line).Blanket Order Line No. [Field 98, Integer]
  - SalesLine -> Table 37 (Sales Line).Qty. to Ship [Field 18, Decimal]
  - SalesLine -> Table 37 (Sales Line).Return Qty. to Receive [Field 5803, Decimal]
  - SalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True
    - Unresolved incoming values: SalesLine."Blanket Order No.", SalesLine."Blanket Order Line No.", Ship, SalesLine."Qty. to Ship", Receive, SalesLine."Return Qty. to Receive", Invoice, SalesLine."Qty. to Invoice"
  - Incoming path 2: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = False
    - Unresolved incoming values: SalesLine."Blanket Order No.", SalesLine."Blanket Order Line No.", Ship, SalesLine."Qty. to Ship", Receive, SalesLine."Return Qty. to Receive", Invoice, SalesLine."Qty. to Invoice"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",SalesLine."Blanket Order No.",              SalesLine."Blanket Order Line No.")
- Source: AllObjects.txt:2769119
- Table field references:
  - BlanketOrderSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - SalesLine -> Table 37 (Sales Line).Blanket Order No. [Field 97, Code20]
  - SalesLine -> Table 37 (Sales Line).Blanket Order Line No. [Field 98, Integer]
- Option member: Document Type::Blanket Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True
    - Unresolved incoming values: BlanketOrderSalesLine."Document Type", SalesLine."Blanket Order No.", SalesLine."Blanket Order Line No."
  - Incoming path 2: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = False -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True
    - Unresolved incoming values: BlanketOrderSalesLine."Document Type", SalesLine."Blanket Order No.", SalesLine."Blanket Order Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine."Document Type"
- Source: AllObjects.txt:2769128
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Ship AND (SalesLine."Shipment No." = '')
- Source: AllObjects.txt:2769136
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Shipment No. [Field 63, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order,             SalesLine."Document Typ…
    - Unresolved incoming values: Ship, SalesLine."Shipment No."
  - Incoming path 2: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order",             SalesLine."Doc…
    - Unresolved incoming values: Ship, SalesLine."Shipment No."
  - Incoming path 3: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" unmatched
    - Unresolved incoming values: Ship, SalesLine."Shipment No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2769139
- Table field references:
  - BlanketOrderSalesLine -> Table 37 (Sales Line).Qty. per Unit of Measure [Field 5404, Decimal]
  - SalesLine -> Table 37 (Sales Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order,             SalesLine."Document Typ… -> IF (Ship AND (SalesLine."Shipment No." = '')) = True
    - Unresolved incoming values: BlanketOrderSalesLine."Qty. per Unit of Measure", SalesLine."Qty. per Unit of Measure"
  - Incoming path 2: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order",             SalesLine."Doc… -> IF (Ship AND (SalesLine."Shipment No." = '')) = True
    - Unresolved incoming values: BlanketOrderSalesLine."Qty. per Unit of Measure", SalesLine."Qty. per Unit of Measure"
  - Incoming path 3: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" unmatched -> IF (Ship AND (SalesLine."Shipment No." = '')) = True
    - Unresolved incoming values: BlanketOrderSalesLine."Qty. per Unit of Measure", SalesLine."Qty. per Unit of Measure"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Receive AND (SalesLine."Return Receipt No." = '')
- Source: AllObjects.txt:2769158
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Return Receipt No. [Field 6600, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order,             SalesLine."Document Typ… -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Receive, SalesLine."Return Receipt No."
  - Incoming path 2: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order",             SalesLine."Doc… -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Receive, SalesLine."Return Receipt No."
  - Incoming path 3: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" unmatched -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Receive, SalesLine."Return Receipt No."
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2769159
- Table field references:
  - BlanketOrderSalesLine -> Table 37 (Sales Line).Qty. per Unit of Measure [Field 5404, Decimal]
  - SalesLine -> Table 37 (Sales Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order,             SalesLine."Document Typ… -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Receive AND (SalesLine."Return Receipt No." = '')) = True
    - Unresolved incoming values: BlanketOrderSalesLine."Qty. per Unit of Measure", SalesLine."Qty. per Unit of Measure"
  - Incoming path 2: IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order",             SalesLine."Doc… -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Receive AND (SalesLine."Return Receipt No." = '')) = True
    - Unresolved incoming values: BlanketOrderSalesLine."Qty. per Unit of Measure", SalesLine."Qty. per Unit of Measure"
  - Incoming path 3: IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" unmatched -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Receive AND (SalesLine."Return Receipt No." = '')) = True
    - Unresolved incoming values: BlanketOrderSalesLine."Qty. per Unit of Measure", SalesLine."Qty. per Unit of Measure"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: AllObjects.txt:2769176
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order,             SalesLine."Document Typ… -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Receive AND (SalesLine."Return Receipt No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Invoice
  - Incoming path 2: IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order",             SalesLine."Doc… -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Receive AND (SalesLine."Return Receipt No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Invoice
  - Incoming path 3: IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE SalesLine."Document Type" unmatched -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Receive AND (SalesLine."Return Receipt No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True
    - Unresolved incoming values: Invoice
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2769177
- Table field references:
  - BlanketOrderSalesLine -> Table 37 (Sales Line).Qty. per Unit of Measure [Field 5404, Decimal]
  - SalesLine -> Table 37 (Sales Line).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order,             SalesLine."Document Typ… -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Receive AND (SalesLine."Return Receipt No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Invoice) = True
    - Unresolved incoming values: BlanketOrderSalesLine."Qty. per Unit of Measure", SalesLine."Qty. per Unit of Measure"
  - Incoming path 2: CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order",             SalesLine."Doc… -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Receive AND (SalesLine."Return Receipt No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Invoice) = True
    - Unresolved incoming values: BlanketOrderSalesLine."Qty. per Unit of Measure", SalesLine."Qty. per Unit of Measure"
  - Incoming path 3: CASE SalesLine."Document Type" unmatched -> IF (Ship AND (SalesLine."Shipment No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Receive AND (SalesLine."Return Receipt No." = '')) = True -> IF (BlanketOrderSalesLine."Qty. per Unit of Measure" =                SalesLine."Qty. per Unit of Measu…) = True -> IF (Invoice) = True
    - Unresolved incoming values: BlanketOrderSalesLine."Qty. per Unit of Measure", SalesLine."Qty. per Unit of Measure"
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifyLine
- Source: AllObjects.txt:2769195
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE 
    - ModifyLine := TRUE (source line 2769192)
  - Incoming path 2: CASE 
    - ModifyLine := TRUE (source line 2769192)
  - Incoming path 3: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = False -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE 
    - ModifyLine := TRUE (source line 2769192)
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BlanketOrderSalesLine.Quantity * BlanketOrderSalesLine."Quantity Shipped" < 0) OR                (ABS(BlanketOrderSalesLine.Quantity) < ABS(BlanketOrderSalesLine."Quantity Shipped"))
- Source: AllObjects.txt:2769197
- Table field references:
  - BlanketOrderSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - BlanketOrderSalesLine -> Table 37 (Sales Line).Quantity Shipped [Field 60, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = True -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE  -> IF (ModifyLine) = True
    - Unresolved incoming values: BlanketOrderSalesLine.Quantity, BlanketOrderSalesLine."Quantity Shipped"
  - Incoming path 2: CASE  -> IF (ModifyLine) = True
    - Unresolved incoming values: BlanketOrderSalesLine.Quantity, BlanketOrderSalesLine."Quantity Shipped"
  - Incoming path 3: IF (SalesLine."Document Type" IN [SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…) = False -> IF ((SalesLine."Blanket Order No." <> '') AND (SalesLine."Blanket Order Line No." <> 0) AND          ((…) = True -> IF (BlanketOrderSalesLine.GET(              BlanketOrderSalesLine."Document Type"::"Blanket Order",Sale…) = True -> CASE  -> IF (ModifyLine) = True
    - Unresolved incoming values: BlanketOrderSalesLine.Quantity, BlanketOrderSalesLine."Quantity Shipped"
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BlanketOrderSalesLine."Quantity (Base)" *                 BlanketOrderSalesLine."Qty. Shipped (Base)" < 0) OR                (ABS(BlanketOrderSalesLine."Quantity (Base)") <                 ABS(BlanketOrderSalesLine."Qty. Shipped (Base)"))
- Source: AllObjects.txt:2769205
- Table field references:
  - BlanketOrderSalesLine.Quantity (Base) Qty. Shipped (Base) Quantity (Base) Qty. Shipped (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: BlanketOrderSalesLine."Quantity (Base)", BlanketOrderSalesLine."Qty. Shipped (Base)"
  - Incoming path 2: CASE 
    - Unresolved incoming values: BlanketOrderSalesLine."Quantity (Base)", BlanketOrderSalesLine."Qty. Shipped (Base)"
  - Incoming path 3: CASE 
    - Unresolved incoming values: BlanketOrderSalesLine."Quantity (Base)", BlanketOrderSalesLine."Qty. Shipped (Base)"
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(BlanketOrderSalesLine."Outstanding Qty. (Base)") <                ABS(BlanketOrderSalesLine."Reserved Qty. (Base)")
- Source: AllObjects.txt:2769217
- Table field references:
  - BlanketOrderSalesLine.Outstanding Qty. (Base) Reserved Qty. (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((BlanketOrderSalesLine."Quantity (Base)" *                 BlanketOrderSalesLine."Qty. Shipped (Bas…) = True -> CASE 
    - Unresolved incoming values: BlanketOrderSalesLine."Outstanding Qty. (Base)", BlanketOrderSalesLine."Reserved Qty. (Base)"
  - Incoming path 2: CASE  -> IF ((BlanketOrderSalesLine."Quantity (Base)" *                 BlanketOrderSalesLine."Qty. Shipped (Bas…) = True -> CASE 
    - Unresolved incoming values: BlanketOrderSalesLine."Outstanding Qty. (Base)", BlanketOrderSalesLine."Reserved Qty. (Base)"
  - Incoming path 3: CASE  -> IF ((BlanketOrderSalesLine."Quantity (Base)" *                 BlanketOrderSalesLine."Qty. Shipped (Bas…) = True -> CASE 
    - Unresolved incoming values: BlanketOrderSalesLine."Outstanding Qty. (Base)", BlanketOrderSalesLine."Reserved Qty. (Base)"
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateInsentifTambahanHdr

IF condition: SalesLine.FIND('-')
- Source: AllObjects.txt:2772362
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateItemChargeAssgnt

IF condition: FINDSET
- Source: AllObjects.txt:2769358
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdatePrepmtAmountInvBuf

IF condition: FINDSET(TRUE)
- Source: AllObjects.txt:2770557
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdatePrepmtSalesLineWithRounding

IF condition: (PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)
- Source: AllObjects.txt:2770700
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PricesInclVATRoundingAmount, TotalRoundingAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepayment %" = 100) AND FinalInvoice AND              (Amount + TotalPrepmtAmount[2] = "Amount Including VAT")
- Source: AllObjects.txt:2770701
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True
    - Amount := TotalPrepmtAmount[1] + TotalRoundingAmount[1] (source line 2770698)
      - Upstream TotalPrepmtAmount has no tracked assignment on this path
      - Upstream TotalRoundingAmount has no tracked assignment on this path
    - Unresolved incoming values: FinalInvoice, TotalPrepmtAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) AND (TotalRoundingAmount[1] = 0)
- Source: AllObjects.txt:2770708
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount + TotalPrepmtAmount[2] = "Amount I…) = True
    - Unresolved incoming values: TotalRoundingAmount, GLSetup."Amount Rounding Precision", FinalInvoice
  - Incoming path 2: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount + TotalPrepmtAmount[2] = "Amount I…) = False
    - Unresolved incoming values: TotalRoundingAmount, GLSetup."Amount Rounding Precision", FinalInvoice
  - Incoming path 3: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = False
    - Unresolved incoming values: TotalRoundingAmount, GLSetup."Amount Rounding Precision", FinalInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)
- Source: AllObjects.txt:2770711
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount + TotalPrepmtAmount[2] = "Amount I…) = True -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True
  - Incoming path 2: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount + TotalPrepmtAmount[2] = "Amount I…) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True
  - Incoming path 3: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)
- Source: AllObjects.txt:2770716
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount + TotalPrepmtAmount[2] = "Amount I…) = True -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, TotalRoundingAmount
  - Incoming path 2: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount + TotalPrepmtAmount[2] = "Amount I…) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, TotalRoundingAmount
  - Incoming path 3: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, TotalRoundingAmount
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PricesInclVATRoundingAmount[1] = 0) AND (PricesInclVATRoundingAmount[2] = 0) OR            ("Currency Code" <> '') AND FinalInvoice
- Source: AllObjects.txt:2770723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount + TotalPrepmtAmount[2] = "Amount I…) = True -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, FinalInvoice
  - Incoming path 2: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount + TotalPrepmtAmount[2] = "Amount I…) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, FinalInvoice
  - Incoming path 3: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True
    - Unresolved incoming values: PricesInclVATRoundingAmount, FinalInvoice
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: AllObjects.txt:2770729
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount + TotalPrepmtAmount[2] = "Amount I…) = True -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True -> IF ((PricesInclVATRoundingAmount[1] = 0) AND (PricesInclVATRoundingAmount[2] = 0) OR            ("Curre…) = True
  - Incoming path 2: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = True -> IF (("Prepayment %" = 100) AND FinalInvoice AND              (Amount + TotalPrepmtAmount[2] = "Amount I…) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True -> IF ((PricesInclVATRoundingAmount[1] = 0) AND (PricesInclVATRoundingAmount[2] = 0) OR            ("Curre…) = True
  - Incoming path 3: IF ((PricesInclVATRoundingAmount[1] <> 0) AND (TotalRoundingAmount[1] = 0)) = False -> IF (((ABS(TotalRoundingAmount[2]) <= GLSetup."Amount Rounding Precision") OR             FinalInvoice) …) = True -> IF (("Prepayment %" = 100) AND ("Prepmt. Amount Inv. (LCY)" = 0)) = True -> IF ((PricesInclVATRoundingAmount[2] <> 0) AND (TotalRoundingAmount[2] = 0)) = True -> IF ((PricesInclVATRoundingAmount[1] = 0) AND (PricesInclVATRoundingAmount[2] = 0) OR            ("Curre…) = True
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateQtyToBeInvoiced

IF condition: TrackingSpecificationExists
- Source: AllObjects.txt:2771448
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HasATOShippedNotInvoiced
- Source: AllObjects.txt:2771452
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecificationExists) = False
    - Unresolved incoming values: HasATOShippedNotInvoiced
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToBeInvoicedBase) > ABS(RemQtyToBeInvoicedBase)
- Source: AllObjects.txt:2771454
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecificationExists) = False -> IF (HasATOShippedNotInvoiced) = True
    - QtyToBeInvoicedBase := ItemLedgEntryNotInvoiced.Quantity - ItemLedgEntryNotInvoiced."Invoiced Quantity" (source line 2771453)
      - Upstream ItemLedgEntryNotInvoiced.Quantity has no tracked assignment on this path
      - Upstream ItemLedgEntryNotInvoiced."Invoiced Quantity" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToBeInvoicedBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToBeInvoiced) > ABS(SalesShptLine.Quantity - SalesShptLine."Quantity Invoiced")
- Source: AllObjects.txt:2771462
- Table field references:
  - SalesShptLine -> Table 111 (Sales Shipment Line).Quantity [Field 15, Decimal]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecificationExists) = True
    - Unresolved incoming values: QtyToBeInvoiced, SalesShptLine.Quantity, SalesShptLine."Quantity Invoiced"
  - Incoming path 2: IF (TrackingSpecificationExists) = False -> IF (HasATOShippedNotInvoiced) = True -> IF (ABS(QtyToBeInvoicedBase) > ABS(RemQtyToBeInvoicedBase)) = True
    - QtyToBeInvoiced := ROUND(QtyToBeInvoicedBase / SalesShptLine."Qty. per Unit of Measure",0.00001) (source line 2771456)
      - Upstream QtyToBeInvoicedBase has no tracked assignment on this path
      - Upstream SalesShptLine."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: SalesShptLine.Quantity, SalesShptLine."Quantity Invoiced"
  - Incoming path 3: IF (TrackingSpecificationExists) = False -> IF (HasATOShippedNotInvoiced) = True -> IF (ABS(QtyToBeInvoicedBase) > ABS(RemQtyToBeInvoicedBase)) = False
    - QtyToBeInvoiced := ROUND(QtyToBeInvoicedBase / SalesShptLine."Qty. per Unit of Measure",0.00001) (source line 2771456)
      - Upstream QtyToBeInvoicedBase has no tracked assignment on this path
      - Upstream SalesShptLine."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: SalesShptLine.Quantity, SalesShptLine."Quantity Invoiced"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateRemainingQtyToBeInvoiced

IF condition: RemQtyToInvoiceCurrLine < RemQtyToBeInvoiced
- Source: AllObjects.txt:2771472
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RemQtyToInvoiceCurrLine, RemQtyToBeInvoiced
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateSalesChargeAssgntLines

IF condition: ItemChargeAssgntSales.FINDFIRST
- Source: AllObjects.txt:2769442
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemChargeAssgntSales.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntSales.FINDLAST
- Source: AllObjects.txt:2769462
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemChargeAssgntSales.FINDFIRST) = False
    - Unresolved incoming values: ItemChargeAssgntSales.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesOrderLine.Quantity < TotalToAssign
- Source: AllObjects.txt:2769465
- Table field references:
  - SalesOrderLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemChargeAssgntSales.FINDFIRST) = False -> IF (ItemChargeAssgntSales.FINDLAST) = True
    - TotalToAssign := ItemChargeAssgntSales."Qty. to Assign" +           TempItemChargeAssgntSales2."Qty. to Assign" (source line 2769459)
      - Upstream ItemChargeAssgntSales."Qty. to Assign" has no tracked assignment on this path
      - Upstream TempItemChargeAssgntSales2."Qty. to Assign" has no tracked assignment on this path
    - Unresolved incoming values: SalesOrderLine.Quantity
  - Incoming path 2: IF (ItemChargeAssgntSales.FINDFIRST) = False -> IF (ItemChargeAssgntSales.FINDLAST) = False
    - TotalToAssign := ItemChargeAssgntSales."Qty. to Assign" +           TempItemChargeAssgntSales2."Qty. to Assign" (source line 2769459)
      - Upstream ItemChargeAssgntSales."Qty. to Assign" has no tracked assignment on this path
      - Upstream TempItemChargeAssgntSales2."Qty. to Assign" has no tracked assignment on this path
    - Unresolved incoming values: SalesOrderLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateSalesHeader

CASE condition: GenJnlLineDocType
- Source: AllObjects.txt:2771207
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateSalesInvoiceCreditMemo

CASE condition: PType
- Source: AllObjects.txt:2772605
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesInvHeader.GET(PDocNo)
- Source: AllObjects.txt:2772608
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE PType IN (PType::Invoice)
    - Unresolved incoming values: PDocNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesInvHeader."Currency Code" <> ''
- Source: AllObjects.txt:2772611
- Table field references:
  - LSalesInvHeader -> Table 112 (Sales Invoice Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True
    - Unresolved incoming values: LSalesInvHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesInvHeader."Currency Factor" <> 0
- Source: AllObjects.txt:2772612
- Table field references:
  - LSalesInvHeader -> Table 112 (Sales Invoice Header).Currency Factor [Field 33, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = True
    - Unresolved incoming values: LSalesInvHeader."Currency Factor"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesInvHeader."VAT Bus. Posting Group" = 'TD'
- Source: AllObjects.txt:2772614
- Table field references:
  - LSalesInvHeader -> Table 112 (Sales Invoice Header).VAT Bus. Posting Group [Field 116, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = True
    - Unresolved incoming values: LSalesInvHeader."VAT Bus. Posting Group"
  - Incoming path 2: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = False
    - Unresolved incoming values: LSalesInvHeader."VAT Bus. Posting Group"
  - Incoming path 3: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = False
    - Unresolved incoming values: LSalesInvHeader."VAT Bus. Posting Group"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LValEntry.FIND('-')
- Source: AllObjects.txt:2772622
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = True -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True
  - Incoming path 2: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True
  - Incoming path 3: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesInvLine.FIND('-')
- Source: AllObjects.txt:2772635
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = True -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = False
  - Incoming path 2: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = False
  - Incoming path 3: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LCurrRate = 1
- Source: AllObjects.txt:2772641
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = True -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True
    - Unresolved incoming values: LCurrRate
  - Incoming path 2: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True
    - Unresolved incoming values: LCurrRate
  - Incoming path 3: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True
    - Unresolved incoming values: LCurrRate
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesCrMemoHeader."Currency Code" <> ''
- Source: AllObjects.txt:2772668
- Table field references:
  - LSalesCrMemoHeader -> Table 114 (Sales Cr.Memo Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = True -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True
    - Unresolved incoming values: LSalesCrMemoHeader."Currency Code"
  - Incoming path 2: IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True
    - Unresolved incoming values: LSalesCrMemoHeader."Currency Code"
  - Incoming path 3: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True
    - Unresolved incoming values: LSalesCrMemoHeader."Currency Code"
  - 23 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesCrMemoHeader."Currency Factor" <> 0
- Source: AllObjects.txt:2772669
- Table field references:
  - LSalesCrMemoHeader -> Table 114 (Sales Cr.Memo Header).Currency Factor [Field 33, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = True -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True -> IF (LSalesCrMemoHeader."Currency Code" <> '') = True
    - Unresolved incoming values: LSalesCrMemoHeader."Currency Factor"
  - Incoming path 2: IF (LSalesInvHeader."Currency Code" <> '') = True -> IF (LSalesInvHeader."Currency Factor" <> 0) = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True -> IF (LSalesCrMemoHeader."Currency Code" <> '') = True
    - Unresolved incoming values: LSalesCrMemoHeader."Currency Factor"
  - Incoming path 3: IF (LSalesInvHeader.GET(PDocNo)) = True -> IF (LSalesInvHeader."Currency Code" <> '') = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True -> IF (LSalesCrMemoHeader."Currency Code" <> '') = True
    - Unresolved incoming values: LSalesCrMemoHeader."Currency Factor"
  - 23 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesCrMemoHeader."Pre-Assigned No." = ''
- Source: AllObjects.txt:2772671
- Table field references:
  - LSalesCrMemoHeader -> Table 114 (Sales Cr.Memo Header).Pre-Assigned No. [Field 111, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LSalesInvHeader."Currency Factor" <> 0) = True -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True -> IF (LSalesCrMemoHeader."Currency Code" <> '') = True -> IF (LSalesCrMemoHeader."Currency Factor" <> 0) = True
    - Unresolved incoming values: LSalesCrMemoHeader."Pre-Assigned No."
  - Incoming path 2: IF (LSalesInvHeader."Currency Factor" <> 0) = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True -> IF (LSalesCrMemoHeader."Currency Code" <> '') = True -> IF (LSalesCrMemoHeader."Currency Factor" <> 0) = True
    - Unresolved incoming values: LSalesCrMemoHeader."Pre-Assigned No."
  - Incoming path 3: IF (LSalesInvHeader."Currency Code" <> '') = False -> IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True -> IF (LSalesCrMemoHeader."Currency Code" <> '') = True -> IF (LSalesCrMemoHeader."Currency Factor" <> 0) = True
    - Unresolved incoming values: LSalesCrMemoHeader."Pre-Assigned No."
  - 75 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesCrMemoLine.FIND('-')
- Source: AllObjects.txt:2772677
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True -> IF (LSalesCrMemoHeader."Currency Code" <> '') = True -> IF (LSalesCrMemoHeader."Currency Factor" <> 0) = True -> IF (LSalesCrMemoHeader."Pre-Assigned No." = '') = True
  - Incoming path 2: IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True -> IF (LSalesCrMemoHeader."Currency Code" <> '') = True -> IF (LSalesCrMemoHeader."Currency Factor" <> 0) = True -> IF (LSalesCrMemoHeader."Pre-Assigned No." = '') = True
  - Incoming path 3: IF (LSalesInvHeader."VAT Bus. Posting Group" = 'TD') = True -> IF (LValEntry.FIND('-')) = True -> IF (LCurrRate = 1) = True -> IF (LSalesCrMemoHeader."Currency Code" <> '') = True -> IF (LSalesCrMemoHeader."Currency Factor" <> 0) = True -> IF (LSalesCrMemoHeader."Pre-Assigned No." = '') = True
  - 75 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LCurrRate = 1
- Source: AllObjects.txt:2772683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> CASE 
    - LCurrRate := 1 / LSalesCrMemoHeader."Currency Factor" (source line 2772670)
      - Upstream LSalesCrMemoHeader."Currency Factor" has no tracked assignment on this path
  - Incoming path 2: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> CASE 
    - LCurrRate := 1 / LSalesCrMemoHeader."Currency Factor" (source line 2772670)
      - Upstream LSalesCrMemoHeader."Currency Factor" has no tracked assignment on this path
  - Incoming path 3: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> CASE  -> CASE 
    - LCurrRate := 1 / LSalesCrMemoHeader."Currency Factor" (source line 2772670)
      - Upstream LSalesCrMemoHeader."Currency Factor" has no tracked assignment on this path
  - 75 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LValEntry.FIND('-')
- Source: AllObjects.txt:2772711
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> CASE  -> IF (LCurrRate = 1) = True -> CASE 
  - Incoming path 2: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> CASE 
  - Incoming path 3: CASE PType IN (PType::Invoice) -> IF (LSalesInvHeader.GET(PDocNo)) = True -> CASE 
  - 75 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateSalesOrderChargeAssgnt

IF condition: TempItemChargeAssgntSales.FINDSET
- Source: AllObjects.txt:2769382
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemChargeAssgntSales.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND                   (SalesOrderInvLine2."Shipment No." = "Shipment No.")) OR                  ((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::"R…
- Source: AllObjects.txt:2769389
- Table field references:
  - SalesOrderLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - SalesOrderInvLine2 -> Table 37 (Sales Line).Shipment No. [Field 63, Code20]
  - SalesOrderInvLine2 -> Table 37 (Sales Line).Return Receipt No. [Field 6600, Code20]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemChargeAssgntSales.FINDSET) = True
    - Unresolved incoming values: SalesOrderLine."Document Type", SalesOrderInvLine2."Shipment No.", SalesOrderInvLine2."Return Receipt No."
  - Incoming path 2: IF (TempItemChargeAssgntSales.FINDSET) = False
    - Unresolved incoming values: SalesOrderLine."Document Type", SalesOrderInvLine2."Shipment No.", SalesOrderInvLine2."Return Receipt No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order
- Source: AllObjects.txt:2769394
- Table field references:
  - SalesOrderLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemChargeAssgntSales.FINDSET) = True -> IF (((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND                   (Sa…) = True
    - Unresolved incoming values: SalesOrderLine."Document Type"
  - Incoming path 2: IF (TempItemChargeAssgntSales.FINDSET) = False -> IF (((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND                   (Sa…) = True
    - Unresolved incoming values: SalesOrderLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                      SalesShptLine.GET(SalesOrderInvLine2."Shipment No.",SalesOrderInvLine2."Shipment Line No.")
- Source: AllObjects.txt:2769395
- Table field references:
  - SalesOrderInvLine2 -> Table 37 (Sales Line).Shipment No. [Field 63, Code20]
  - SalesOrderInvLine2 -> Table 37 (Sales Line).Shipment Line No. [Field 64, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemChargeAssgntSales.FINDSET) = True -> IF (((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND                   (Sa…) = True -> IF (SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) = True
    - Unresolved incoming values: SalesOrderInvLine2."Shipment No.", SalesOrderInvLine2."Shipment Line No."
  - Incoming path 2: IF (TempItemChargeAssgntSales.FINDSET) = False -> IF (((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND                   (Sa…) = True -> IF (SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) = True
    - Unresolved incoming values: SalesOrderInvLine2."Shipment No.", SalesOrderInvLine2."Shipment Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                      ReturnRcptLine.GET(SalesOrderInvLine2."Return Receipt No.",SalesOrderInvLine2."Return Receipt Line No.")
- Source: AllObjects.txt:2769403
- Table field references:
  - SalesOrderInvLine2 -> Table 37 (Sales Line).Return Receipt No. [Field 6600, Code20]
  - SalesOrderInvLine2 -> Table 37 (Sales Line).Return Receipt Line No. [Field 6601, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemChargeAssgntSales.FINDSET) = True -> IF (((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND                   (Sa…) = True -> IF (SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) = False
    - Unresolved incoming values: SalesOrderInvLine2."Return Receipt No.", SalesOrderInvLine2."Return Receipt Line No."
  - Incoming path 2: IF (TempItemChargeAssgntSales.FINDSET) = False -> IF (((SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) AND                   (Sa…) = True -> IF (SalesOrderLine."Document Type" = SalesOrderLine."Document Type"::Order) = False
    - Unresolved incoming values: SalesOrderInvLine2."Return Receipt No.", SalesOrderInvLine2."Return Receipt Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateSlsChrgInvAmt

IF condition: SalesLine.FIND('-')
- Source: AllObjects.txt:2772168
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateSlsChrgRemLineAmt

IF condition: SlsLine.FIND('-')
- Source: AllObjects.txt:2772225
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdateWonOpportunities

IF condition: Opp.FINDFIRST
- Source: AllObjects.txt:2771430
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Opp.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OpportunityEntry.FINDFIRST
- Source: AllObjects.txt:2771438
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Opp.FINDFIRST) = True
    - Unresolved incoming values: OpportunityEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdInvPostingBuffer

IF condition: InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset"
- Source: AllObjects.txt:2768391
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvPostingBuffer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ForceGLAccountType
- Source: AllObjects.txt:2768394
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True
    - Unresolved incoming values: ForceGLAccountType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Line Discount %" = 100
- Source: AllObjects.txt:2768400
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line Discount % [Field 27, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (ForceGLAccountType) = True
    - Unresolved incoming values: SalesLine."Line Discount %"
  - Incoming path 2: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (ForceGLAccountType) = False
    - Unresolved incoming values: SalesLine."Line Discount %"
  - Incoming path 3: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = False
    - Unresolved incoming values: SalesLine."Line Discount %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvPostingBuffer[2].FIND
- Source: AllObjects.txt:2768407
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (ForceGLAccountType) = True -> IF (SalesLine."Line Discount %" = 100) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (ForceGLAccountType) = False -> IF (SalesLine."Line Discount %" = 100) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 3: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = False -> IF (SalesLine."Line Discount %" = 100) = True
    - Unresolved incoming values: InvPostingBuffer
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT InvPostingBuffer[1]."System-Created Entry"
- Source: AllObjects.txt:2768424
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (ForceGLAccountType) = True -> IF (SalesLine."Line Discount %" = 100) = True -> IF (InvPostingBuffer[2].FIND) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 2: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (ForceGLAccountType) = False -> IF (SalesLine."Line Discount %" = 100) = True -> IF (InvPostingBuffer[2].FIND) = True
    - Unresolved incoming values: InvPostingBuffer
  - Incoming path 3: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = False -> IF (SalesLine."Line Discount %" = 100) = True -> IF (InvPostingBuffer[2].FIND) = True
    - Unresolved incoming values: InvPostingBuffer
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RestoreFAType
- Source: AllObjects.txt:2768430
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (ForceGLAccountType) = True -> IF (SalesLine."Line Discount %" = 100) = True -> IF (InvPostingBuffer[2].FIND) = True -> IF (NOT InvPostingBuffer[1]."System-Created Entry") = True
    - Unresolved incoming values: RestoreFAType
  - Incoming path 2: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = True -> IF (ForceGLAccountType) = False -> IF (SalesLine."Line Discount %" = 100) = True -> IF (InvPostingBuffer[2].FIND) = True -> IF (NOT InvPostingBuffer[1]."System-Created Entry") = True
    - Unresolved incoming values: RestoreFAType
  - Incoming path 3: IF (InvPostingBuffer[1].Type = InvPostingBuffer[1].Type::"Fixed Asset") = False -> IF (SalesLine."Line Discount %" = 100) = True -> IF (InvPostingBuffer[2].FIND) = True -> IF (NOT InvPostingBuffer[1]."System-Created Entry") = True
    - Unresolved incoming values: RestoreFAType
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.ValidateQuantity

IF condition: STRPOS(PItemNo,'&') > 0
- Source: AllObjects.txt:2771965
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItemLedgerEntry.FIND('-')
- Source: AllObjects.txt:2771972
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRPOS(PItemNo,'&') > 0) = True
  - Incoming path 2: IF (STRPOS(PItemNo,'&') > 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (USERID = 'AD') AND (PItemNo = 'ER 012000')
- Source: AllObjects.txt:2771977
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRPOS(PItemNo,'&') > 0) = True -> IF (LItemLedgerEntry.FIND('-')) = True
    - Unresolved incoming values: USERID, PItemNo
  - Incoming path 2: IF (STRPOS(PItemNo,'&') > 0) = False -> IF (LItemLedgerEntry.FIND('-')) = True
    - Unresolved incoming values: USERID, PItemNo
  - Incoming path 3: IF (STRPOS(PItemNo,'&') > 0) = True -> IF (LItemLedgerEntry.FIND('-')) = False
    - Unresolved incoming values: USERID, PItemNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.WhseHandlingRequired

IF condition: (SalesLine.Type = SalesLine.Type::Item) AND          (NOT SalesLine."Drop Shipment")
- Source: AllObjects.txt:2769855
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - SalesLine -> Table 37 (Sales Line).Drop Shipment [Field 73, Boolean]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.Type, SalesLine."Drop Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Location Code" = ''
- Source: AllObjects.txt:2769858
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesLine.Type = SalesLine.Type::Item) AND          (NOT SalesLine."Drop Shipment")) = True
    - Unresolved incoming values: SalesLine."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Document Type" = SalesLine."Document Type"::"Return Order"
- Source: AllObjects.txt:2769860
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesLine.Type = SalesLine.Type::Item) AND          (NOT SalesLine."Drop Shipment")) = True -> IF (SalesLine."Location Code" = '') = True
    - Unresolved incoming values: SalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Document Type" = SalesLine."Document Type"::"Return Order"
- Source: AllObjects.txt:2769867
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SalesLine.Type = SalesLine.Type::Item) AND          (NOT SalesLine."Drop Shipment")) = True -> IF (SalesLine."Location Code" = '') = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 2: IF ((SalesLine.Type = SalesLine.Type::Item) AND          (NOT SalesLine."Drop Shipment")) = True -> IF (SalesLine."Location Code" = '') = True -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = False
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 3: IF ((SalesLine.Type = SalesLine.Type::Item) AND          (NOT SalesLine."Drop Shipment")) = True -> IF (SalesLine."Location Code" = '') = False
    - Unresolved incoming values: SalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 18 | 0 |
| Table 112 — Sales Invoice Header | READ | 5 | 1 |
| Table 113 — Sales Invoice Line | READ | 10 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 3 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 10 | 1 |
| Table 14 — Location | READ | 1 | 0 |
| Table 15 — G/L Account | READ | 2 | 0 |
| Table 156 — Resource | READ | 1 | 1 |
| Table 17 — G/L Entry | READ | 13 | 1 |
| Table 18 — Customer | READ | 6 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 4 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 252 — General Posting Setup | READ | 2 | 0 |
| Table 27 — Item | READ | 6 | 1 |
| Table 308 — No. Series | READ | 2 | 1 |
| Table 309 — No. Series Line | READ | 8 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 5 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 26 | 1 |
| Table 325 — VAT Posting Setup | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 3 | 0 |
| Table 337 — Reservation Entry | READ | 16 | 0 |
| Table 36 — Sales Header | READ | 25 | 1 |
| Table 37 — Sales Line | READ | 209 | 1 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 4 | 0 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 409 — SMTP Mail Setup | READ | 1 | 1 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 3 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 3 | 0 |
| Table 43 — Purch. Comment Line | READ | 4 | 0 |
| Table 44 — Sales Comment Line | READ | 7 | 0 |
| Table 454 — Approval Entry | READ | 5 | 0 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 5092 — Opportunity | READ | 5 | 0 |
| Table 5093 — Opportunity Entry | READ | 4 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 5 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 1 |
| Table 5802 — Value Entry | READ | 10 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 27 | 0 |
| Table 5941 — Service Item Component | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 6661 — Return Receipt Line | READ | 13 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 14 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 14 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 7 | 1 |
| Table 98 — General Ledger Setup | READ | 3 | 1 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 1 | 0 |
| Table 167 — Job | REF | 1 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 17 | 0 |
| Table 39 — Purchase Line | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 5 | 0 |
| Table 111 — Sales Shipment Line | VAR | 13 | 0 |
| Table 112 — Sales Invoice Header | VAR | 10 | 0 |
| Table 113 — Sales Invoice Line | VAR | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 7 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 2 | 0 |
| Table 156 — Resource | VAR | 1 | 1 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 4 | 0 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 5 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 3 | 0 |
| Table 308 — No. Series | VAR | 1 | 1 |
| Table 309 — No. Series Line | VAR | 2 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 8 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 9 | 0 |
| Table 337 — Reservation Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 35 | 0 |
| Table 37 — Sales Line | VAR | 120 | 0 |
| Table 38 — Purchase Header | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 1 |
| Table 410 — IC G/L Account | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 3 | 0 |
| Table 44 — Sales Comment Line | VAR | 3 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 1 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 5092 — Opportunity | VAR | 1 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 7 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 5 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 3 | 0 |
| Table 6661 — Return Receipt Line | VAR | 4 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 4 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 780 — Certificate of Supply | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 5 | 0 |
| Table 83 — Item Journal Line | VAR | 7 | 0 |
| Table 900 — Assembly Header | VAR | 7 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 3 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 2 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 7 | 0 |
| Table 113 — Sales Invoice Line | WRITE | 7 | 0 |
| Table 114 — Sales Cr.Memo Header | WRITE | 7 | 0 |
| Table 115 — Sales Cr.Memo Line | WRITE | 7 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 1 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 36 — Sales Header | WRITE | 6 | 1 |
| Table 37 — Sales Line | WRITE | 19 | 1 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 1 | 0 |
| Table 44 — Sales Comment Line | WRITE | 3 | 0 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 5092 — Opportunity | WRITE | 1 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 1 | 0 |
| Table 5765 — Warehouse Request | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 4 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 3 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6660 — Return Receipt Header | WRITE | 2 | 0 |
| Table 6661 — Return Receipt Line | WRITE | 3 | 0 |
| Table 900 — Assembly Header | WRITE | 1 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 80.CheckDim | CHANGED | Codeunit 80.CheckDimComb | MODIFIED_STANDARD |
| Codeunit 80.CheckDim | CHANGED | Codeunit 80.CheckDimValuePosting | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.DividePrepmtAmountLCY | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.GetGLSetup | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.InsertedPrepmtVATBaseToDeduct | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.TestGetShipmentPPmtAmtToDeduct | MODIFIED_STANDARD |
| Codeunit 80.DeleteHeader | MODIFIED_STANDARD | Codeunit 80.TestDeleteHeader | CHANGED |
| Codeunit 80.GetSalesLines | MODIFIED_STANDARD | Codeunit 80.CreatePrepaymentLines | CHANGED |
| Codeunit 80.PostATOAssocItemJnlLine | MODIFIED_STANDARD | Codeunit 80.PostItemJnlLine | CHANGED |
| Codeunit 80.PostItemCharge | MODIFIED_STANDARD | Codeunit 80.PostItemJnlLine | CHANGED |
| Codeunit 80.PostItemJnlLine | CHANGED | Codeunit 80.ClearItemChargeAssgntFilter | MODIFIED_STANDARD |
| Codeunit 80.PostItemJnlLine | CHANGED | Codeunit 80.CreateWhseJnlLine | MODIFIED_STANDARD |
| Codeunit 80.PostItemJnlLine | CHANGED | Codeunit 80.GetCountryCode | MODIFIED_STANDARD |
| Codeunit 80.PostItemJnlLine | CHANGED | Codeunit 80.GetItemChargeLine | MODIFIED_STANDARD |
| Codeunit 80.PostItemJnlLine | CHANGED | Codeunit 80.PostItemChargePerOrder | MODIFIED_STANDARD |
| Codeunit 80.PostItemJnlLine | CHANGED | Codeunit 80.ShouldPostWhseJnlLine | MODIFIED_STANDARD |
| Codeunit 80.RoundAmount | CHANGED | Codeunit 80.IncrAmount | MODIFIED_STANDARD |
| Codeunit 80.RoundAmount | CHANGED | Codeunit 80.Increment | MODIFIED_STANDARD |
| Codeunit 80.SumSalesLines2 | MODIFIED_STANDARD | Codeunit 80.RoundAmount | CHANGED |
| Codeunit 80.TransferReservToItemJnlLine | CHANGED | Codeunit 80.HasInvtPickLine | MODIFIED_STANDARD |
| Codeunit 80.TransferReservToItemJnlLine | CHANGED | Codeunit 80.HasSpecificTracking | MODIFIED_STANDARD |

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

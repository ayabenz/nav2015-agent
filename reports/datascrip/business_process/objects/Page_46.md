# NAV Business Process: Page 46

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 46`
- Maximum call depth: 2
- Procedures discovered: 93
- CALL edges: 115
- Procedures with condition analysis: 93
- Table metadata loaded: 0
- Traversal truncated: False

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 93 |
| Call edges | 115 |
| Tables referenced | 181 |
| Unresolved call targets | 2 |
| Table usage READ | 1754 |
| Table usage REF | 241 |
| Table usage RELATION | 97 |
| Table usage SOURCE | 5 |
| Table usage VAR | 1076 |
| Table usage WRITE | 156 |
| Source effect commit | 1 |
| Source effect error | 13 |
| Source effect exit | 58 |
| Source effect object_run | 8 |
| Source effect record_calculation | 7 |
| Source effect record_filter | 82 |
| Source effect record_lookup | 26 |
| Source effect record_validation | 3 |
| Source effect record_write | 24 |

## 3. Procedure call paths

### Page 46.ApproveCalcInvDisc

- Depth: 0
- Call path: Page 46.ApproveCalcInvDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068065` — `CODEUNIT.RUN(CODEUNIT::"Sales-Disc. (Yes/No)",Rec);`

---

### Page 46.CalcInvDisc

- Depth: 0
- Call path: Page 46.CalcInvDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068070` — `CODEUNIT.RUN(CODEUNIT::"Sales-Calc. Discount",Rec);`

---

### Page 46.CrossReferenceNoOnAfterValidat

- Depth: 0
- Call path: Page 46.CrossReferenceNoOnAfterValidat
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.ExplodeBOM

- Depth: 0
- Call path: Page 46.ExplodeBOM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF ("Prepmt. Amt. Inv." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068076` — `ERROR(Text001);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068077` — `CODEUNIT.RUN(CODEUNIT::"Sales-Explode BOM",Rec);`

---

### Page 46.InsertExtendedText

- Depth: 0
- Call path: Page 46.InsertExtendedText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **commit** — IF (TransferExtendedText.SalesCheckIfAnyExtText(Rec,Unconditionally)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068117` — `COMMIT;`

---

### Page 46.ItemChargeAssgnt

- Depth: 0
- Call path: Page 46.ItemChargeAssgnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.LocationCodeOnAfterValidate

- Depth: 0
- Call path: Page 46.LocationCodeOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.NoOnAfterValidate

- Depth: 0
- Call path: Page 46.NoOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.OpenPurchOrderForm

- Depth: 0
- Call path: Page 46.OpenPurchOrderForm
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068086` — `PurchHeader.SETRANGE("No.","Purchase Order No.");`

---

### Page 46.OpenSpecialPurchOrderForm

- Depth: 0
- Call path: Page 46.OpenSpecialPurchOrderForm
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 120 | READ | 2 |
| Table 38 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068099` — `PurchHeader.SETRANGE("No.","Special Order Purchase No.");`
- **record_filter** — IF (NOT PurchHeader.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068105` — `PurchRcptHeader.SETRANGE("Order No.","Special Order Purchase No.");`
- **object_run** — IF (NOT PurchHeader.ISEMPTY) ELSE → IF (PurchRcptHeader.COUNT = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068107` — `PAGE.RUN(PAGE::"Posted Purchase Receipt",PurchRcptHeader)`
- **object_run** — IF (NOT PurchHeader.ISEMPTY) ELSE → IF (PurchRcptHeader.COUNT = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068109` — `PAGE.RUN(PAGE::"Posted Purchase Receipts",PurchRcptHeader);`

---

### Page 46.OrderPromisingLine

- Depth: 0
- Call path: Page 46.OrderPromisingLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068166` — `OrderPromisingLine.SETRANGE("Source Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068167` — `OrderPromisingLine.SETRANGE("Source ID","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068168` — `OrderPromisingLine.SETRANGE("Source Line No.","Line No.");`

---

### Page 46.QtyToAsmToOrderOnAfterValidate

- Depth: 0
- Call path: Page 46.QtyToAsmToOrderOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.QuantityOnAfterValidate

- Depth: 0
- Call path: Page 46.QuantityOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.RedistributeTotalsOnAfterValidate

- Depth: 0
- Call path: Page 46.RedistributeTotalsOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068310` — `SalesHeader.GET("Document Type","Document No.");`

---

### Page 46.ReserveOnAfterValidate

- Depth: 0
- Call path: Page 46.ReserveOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.SaveAndAutoAsmToOrder

- Depth: 0
- Call path: Page 46.SaveAndAutoAsmToOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.SetLocationCodeMandatory

- Depth: 0
- Call path: Page 46.SetLocationCodeMandatory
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
  - Evidence: `AllObjects.txt:3068302` — `InventorySetup.GET;`

---

### Page 46.ShipmentDateOnAfterValidate

- Depth: 0
- Call path: Page 46.ShipmentDateOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.ShowLineDisc

- Depth: 0
- Call path: Page 46.ShowLineDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068156` — `SalesHeader.GET("Document Type","Document No.");`

---

### Page 46.ShowNonstockItems

- Depth: 0
- Call path: Page 46.ShowNonstockItems
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.ShowPrices

- Depth: 0
- Call path: Page 46.ShowPrices
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3068149` — `SalesHeader.GET("Document Type","Document No.");`

---

### Page 46.ShowTracking

- Depth: 0
- Call path: Page 46.ShowTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.TypeOnAfterValidate

- Depth: 0
- Call path: Page 46.TypeOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.UnitofMeasureCodeOnAfterValida

- Depth: 0
- Call path: Page 46.UnitofMeasureCodeOnAfterValida
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.UpdateForm

- Depth: 0
- Call path: Page 46.UpdateForm
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 46.VariantCodeOnAfterValidate

- Depth: 0
- Call path: Page 46.VariantCodeOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 353.ByBOM

- Depth: 1
- Call path: Page 46 → Codeunit 353.ByBOM
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791099` — `EXIT(AvailabilityType::BOM);`

---

### Codeunit 353.ByEvent

- Depth: 1
- Call path: Page 46 → Codeunit 353.ByEvent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791079` — `EXIT(AvailabilityType::"Event");`

---

### Codeunit 353.ByLocation

- Depth: 1
- Call path: Page 46 → Codeunit 353.ByLocation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791084` — `EXIT(AvailabilityType::Location);`

---

### Codeunit 353.ByPeriod

- Depth: 1
- Call path: Page 46 → Codeunit 353.ByPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791094` — `EXIT(AvailabilityType::Date);`

---

### Codeunit 353.ByVariant

- Depth: 1
- Call path: Page 46 → Codeunit 353.ByVariant
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791089` — `EXIT(AvailabilityType::Variant);`

---

### Codeunit 353.ShowItemAvailFromSalesLine

- Depth: 1
- Call path: Page 46 → Codeunit 353.ShowItemAvailFromSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790533` — `Item.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790534` — `Item.GET("No.");`

---

### Codeunit 378.InsertSalesExtText

- Depth: 1
- Call path: Page 46.InsertExtendedText → Codeunit 378.InsertSalesExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794826` — `ToSalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794827` — `ToSalesLine.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794828` — `ToSalesLine.SETRANGE("Document No.",SalesLine."Document No.");`
- **error** — IF (ToSalesLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794835` — `ERROR(Text000);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794841` — `TmpExtTextLine.RESET;`
- **record_write** — IF (TmpExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794851` — `ToSalesLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794855` — `TmpExtTextLine.DELETEALL;`

---

### Codeunit 378.MakeUpdate

- Depth: 1
- Call path: Page 46.InsertExtendedText → Codeunit 378.MakeUpdate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795030` — `EXIT(MakeUpdateRequired);`

---

### Codeunit 378.SalesCheckIfAnyExtText

- Depth: 1
- Call path: Page 46.InsertExtendedText → Codeunit 378.SalesCheckIfAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 156 | READ | 1 |
| Table 27 | READ | 1 |
| Table 279 | READ | 8 |
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794656` — `SalesLine.TESTFIELD("Document No.");`
- **record_lookup** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794657` — `SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.");`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794658` — `ExtTextHeader.SETRANGE("Table Name",SalesLine.Type);`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794659` — `ExtTextHeader.SETRANGE("No.",SalesLine."No.");`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794662` — `ExtTextHeader.SETRANGE("Sales Quote",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794664` — `ExtTextHeader.SETRANGE("Sales Blanket Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794666` — `ExtTextHeader.SETRANGE("Sales Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794668` — `ExtTextHeader.SETRANGE("Sales Invoice",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794670` — `ExtTextHeader.SETRANGE("Sales Return Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794672` — `ExtTextHeader.SETRANGE("Sales Credit Memo",TRUE);`
- **exit** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794674` — `EXIT(ReadLines(ExtTextHeader,SalesHeader."Document Date",SalesHeader."Language Code"));`

---

### Codeunit 56.ApplyInvDiscBasedOnAmt

- Depth: 1
- Call path: Page 46 → Codeunit 56.ApplyInvDiscBasedOnAmt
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
  - Evidence: `AllObjects.txt:2762898-2762900` — `WITH SalesHeader DO BEGIN
        IF NOT InvoiceDiscIsAllowed("Invoice Disc. Code") THEN
          ERROR(STRSUBSTNO(AmountInvDiscErr,FIELDCAPTION("Invoice Discount Amount")));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762902` — `SalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762903` — `SalesLine.SETRANGE("Document Type","Document Type");`
- **error** — IF ((InvDiscBaseAmount = 0) AND (InvoiceDiscountAmount > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762910` — `ERROR(InvDiscBaseAmountIsZeroErr);`

---

### Codeunit 56.GetCustInvoiceDiscountPct

- Depth: 1
- Call path: Page 46 → Codeunit 56.GetCustInvoiceDiscountPct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762944-2762946` — `WITH SalesHeader DO BEGIN
        IF NOT GET(SalesLine."Document Type",SalesLine."Document No.") THEN
          EXIT(0);`
- **exit** — IF ("Invoice Discount Amount" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762950` — `EXIT(0);`
- **exit** — CASE ("Invoice Discount Calculation") = "Invoice Discount Calculation"::"%" → IF (NOT CustInvDiscRecExists("Invoice Disc. Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762957` — `EXIT(0);`
- **exit** — CASE ("Invoice Discount Calculation") = "Invoice Discount Calculation"::"%" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762959` — `EXIT("Invoice Discount Value");`
- **exit** — CASE ("Invoice Discount Calculation") = "Invoice Discount Calculation"::Amount → IF (Amount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762965` — `EXIT(0);`
- **exit** — CASE ("Invoice Discount Calculation") = "Invoice Discount Calculation"::Amount → IF ("Prices Including VAT") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762968` — `EXIT(ROUND("Invoice Discount Value" / ("Amount Including VAT" + "Invoice Discount Value") * 100,0.01));`
- **exit** — CASE ("Invoice Discount Calculation") = "Invoice Discount Calculation"::Amount (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762970` — `EXIT(ROUND("Invoice Discount Value" / (Amount + "Invoice Discount Value") * 100,0.01));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762975` — `EXIT(0);`

---

### Codeunit 57.GetTotalExclVATCaption

- Depth: 1
- Call path: Page 46 → Codeunit 57.GetTotalExclVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763313` — `EXIT(GetCaptionWithCurrencyCode(TotalAmountExclVATLbl,CurrencyCode));`

---

### Codeunit 57.GetTotalInclVATCaption

- Depth: 1
- Call path: Page 46 → Codeunit 57.GetTotalInclVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763308` — `EXIT(GetCaptionWithCurrencyCode(TotalAmountInclVatLbl,CurrencyCode));`

---

### Codeunit 57.GetTotalVATCaption

- Depth: 1
- Call path: Page 46 → Codeunit 57.GetTotalVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763303` — `EXIT(GetCaptionWithCurrencyCode(TotalVATLbl,CurrencyCode));`

---

### Codeunit 57.SalesCheckNumberOfLinesLimit

- Depth: 1
- Call path: Page 46.RedistributeTotalsOnAfterValidate → Codeunit 57.SalesCheckNumberOfLinesLimit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763354` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763355` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763357` — `EXIT(SalesLine.COUNT <= 100);`

---

### Codeunit 57.SalesRedistributeInvoiceDiscountAmounts

- Depth: 1
- Call path: Page 46.RedistributeTotalsOnAfterValidate → Codeunit 57.SalesRedistributeInvoiceDiscountAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **object_run** — IF ("Recalculate Invoice Disc.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763192` — `CODEUNIT.RUN(CODEUNIT::"Sales - Calc Discount By Type",TempSalesLine);`

---

### Codeunit 57.SalesUpdateTotalsControls

- Depth: 1
- Call path: Page 46 → Codeunit 57.SalesUpdateTotalsControls
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (CurrentSalesLine."Document No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763123` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763125` — `TotalSalesHeader.GET(CurrentSalesLine."Document Type",CurrentSalesLine."Document No.");`

---

### Codeunit 7000.GetSalesLineLineDisc

- Depth: 1
- Call path: Page 46.ShowLineDisc → Codeunit 7000.GetSalesLineLineDisc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937477-2937480` — `WITH SalesLine DO
        IF PAGE.RUNMODAL(PAGE::"Get Sales Line Disc.",TempSalesLineDisc) = ACTION::LookupOK THEN
          BEGIN
          SetCurrency(SalesHeader."Currency Code",0,0D);`
- **error** — IF (NOT IsInMinQty(TempSalesLineDisc."Unit of Measure Code",TempSalesLineDisc."Minimum Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937485-2937488` — `ERROR(
              Text000,FIELDCAPTION(Quantity),
              TempSalesLineDisc.FIELDCAPTION("Minimum Quantity"),
              TempSalesLineDisc.TABLECAPTION);`
- **error** — IF (NOT (TempSalesLineDisc."Currency Code" IN ["Currency Code",''])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937490-2937494` — `ERROR(
              Text001,
              FIELDCAPTION("Currency Code"),
              TABLECAPTION,
              TempSalesLineDisc.TABLECAPTION);`
- **error** — IF (NOT (TempSalesLineDisc."Unit of Measure Code" IN ["Unit of Measure Code",''])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937496-2937500` — `ERROR(
              Text001,
              FIELDCAPTION("Unit of Measure Code"),
              TABLECAPTION,
              TempSalesLineDisc.TABLECAPTION);`
- **error** — IF (TempSalesLineDisc."Starting Date" > SalesHeaderStartDate(SalesHeader,DateCaption)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937502-2937506` — `ERROR(
              Text000,
              DateCaption,
              TempSalesLineDisc.FIELDCAPTION("Starting Date"),
              TempSalesLineDisc.TABLECAPTION);`

---

### Codeunit 7000.GetSalesLinePrice

- Depth: 1
- Call path: Page 46.ShowPrices → Codeunit 7000.GetSalesLinePrice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937425-2937428` — `WITH SalesLine DO
        IF PAGE.RUNMODAL(PAGE::"Get Sales Price",TempSalesPrice) = ACTION::LookupOK THEN BEGIN
          SetVAT(
            SalesHeader."Prices Including VAT","VAT %","VAT Calculation Type","VAT Bus. Posting Group");`
- **error** — IF (NOT IsInMinQty(TempSalesPrice."Unit of Measure Code",TempSalesPrice."Minimum Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937434-2937438` — `ERROR(
              Text000,
              FIELDCAPTION(Quantity),
              TempSalesPrice.FIELDCAPTION("Minimum Quantity"),
              TempSalesPrice.TABLECAPTION);`
- **error** — IF (NOT (TempSalesPrice."Currency Code" IN ["Currency Code",''])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937440-2937444` — `ERROR(
              Text001,
              FIELDCAPTION("Currency Code"),
              TABLECAPTION,
              TempSalesPrice.TABLECAPTION);`
- **error** — IF (NOT (TempSalesPrice."Unit of Measure Code" IN ["Unit of Measure Code",''])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937446-2937450` — `ERROR(
              Text001,
              FIELDCAPTION("Unit of Measure Code"),
              TABLECAPTION,
              TempSalesPrice.TABLECAPTION);`
- **error** — IF (TempSalesPrice."Starting Date" > SalesHeaderStartDate(SalesHeader,DateCaption)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937452-2937456` — `ERROR(
              Text000,
              DateCaption,
              TempSalesPrice.FIELDCAPTION("Starting Date"),
              TempSalesPrice.TABLECAPTION);`

---

### Codeunit 80.CalcInsentifTambahanLineAmt2

- Depth: 1
- Call path: Page 46 → Codeunit 80.CalcInsentifTambahanLineAmt2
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

### Codeunit 80.CalcSlsChrgLineAmt2

- Depth: 1
- Call path: Page 46 → Codeunit 80.CalcSlsChrgLineAmt2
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

### Codeunit 80.InsentifTmbhnLineAmtUpdToInsentifTmbhnAmtHdr

- Depth: 1
- Call path: Page 46 → Codeunit 80.InsentifTmbhnLineAmtUpdToInsentifTmbhnAmtHdr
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

### Codeunit 80.SlsChrgLineAmtUpdToSlsChrgAmtHdr

- Depth: 1
- Call path: Page 46 → Codeunit 80.SlsChrgLineAmtUpdToSlsChrgAmtHdr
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

### Codeunit 80.UpdateInsentifTambahanHdr

- Depth: 1
- Call path: Page 46 → Codeunit 80.UpdateInsentifTambahanHdr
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

### Codeunit 80.UpdateSlsChrgInvAmt

- Depth: 1
- Call path: Page 46 → Codeunit 80.UpdateSlsChrgInvAmt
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

### Codeunit 99000832.DeleteLine

- Depth: 1
- Call path: Page 46 → Codeunit 99000832.DeleteLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000832.DeleteLineConfirm

- Depth: 1
- Call path: Page 46 → Codeunit 99000832.DeleteLineConfirm
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004688-3004690` — `WITH SalesLine DO BEGIN
        IF NOT ReservEntryExist(SalesLine) THEN
          EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004697` — `EXIT(DeleteItemTracking);`

---

### Page 99000822.SetSalesLine

- Depth: 1
- Call path: Page 46.ShowTracking → Page 99000822.SetSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 99000959.SetSourceType

- Depth: 1
- Call path: Page 46.OrderPromisingLine → Page 99000959.SetSourceType
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 353.FilterItem

- Depth: 2
- Call path: Page 46 → Codeunit 353.ShowItemAvailFromSalesLine → Codeunit 353.FilterItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791071` — `Item.SETRANGE("No.",Item."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791072` — `Item.SETRANGE("Date Filter",0D,Date);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791073` — `Item.SETRANGE("Variant Filter",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791074` — `Item.SETRANGE("Location Filter",LocationCode);`

---

### Codeunit 353.ShowItemAvailByBOMLevel

- Depth: 2
- Call path: Page 46 → Codeunit 353.ShowItemAvailFromSalesLine → Codeunit 353.ShowItemAvailByBOMLevel
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791035` — `Item.SETRANGE("Date Filter");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791038` — `EXIT(ShowBOMLevelAbleToMake(FieldCaption,OldDate,NewDate));`

---

### Codeunit 353.ShowItemAvailByDate

- Depth: 2
- Call path: Page 46 → Codeunit 353.ShowItemAvailFromSalesLine → Codeunit 353.ShowItemAvailByDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791002` — `Item.SETRANGE("Date Filter");`
- **exit** — IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) THEN → IF (OldDate <> NewDate) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791011` — `EXIT(TRUE);`

---

### Codeunit 353.ShowItemAvailByEvent

- Depth: 2
- Call path: Page 46 → Codeunit 353.ShowItemAvailFromSalesLine → Codeunit 353.ShowItemAvailByEvent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) THEN → IF ((NewDate <> 0D) AND (NewDate <> OldDate)) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790977` — `EXIT(TRUE);`

---

### Codeunit 353.ShowItemAvailByLoc

- Depth: 2
- Call path: Page 46 → Codeunit 353.ShowItemAvailFromSalesLine → Codeunit 353.ShowItemAvailByLoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790985` — `Item.SETRANGE("Location Filter");`
- **exit** — IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) THEN → IF (OldLocationCode <> NewLocationCode) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldLocationCode,NewLocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790994` — `EXIT(TRUE);`

---

### Codeunit 353.ShowItemAvailFromAsmHeader

- Depth: 2
- Call path: Page 46 → Codeunit 353.ShowItemAvailFromSalesLine → Codeunit 353.ShowItemAvailFromAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790865` — `Item.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790866` — `Item.GET("Item No.");`

---

### Codeunit 353.ShowItemAvailVariant

- Depth: 2
- Call path: Page 46 → Codeunit 353.ShowItemAvailFromSalesLine → Codeunit 353.ShowItemAvailVariant
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791019` — `Item.SETRANGE("Variant Filter");`
- **exit** — IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) THEN → IF (OldVariant <> NewVariant) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldVariant,NewVariant)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791028` — `EXIT(TRUE);`

---

### Codeunit 378.DeleteSalesLines

- Depth: 2
- Call path: Page 46.InsertExtendedText → Codeunit 378.SalesCheckIfAnyExtText → Codeunit 378.DeleteSalesLines
- Object origin: STANDARD_UNCHANGED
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
  - Evidence: `AllObjects.txt:2794970` — `SalesLine2.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794971` — `SalesLine2.SETRANGE("Document No.",SalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794972` — `SalesLine2.SETRANGE("Attached to Line No.",SalesLine."Line No.");`
- **record_write** — IF (SalesLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794975-2794976` — `REPEAT
          SalesLine2.DELETE(TRUE);`
- **exit** — IF (SalesLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794978` — `EXIT(TRUE);`

---

### Codeunit 378.ReadLines

- Depth: 2
- Call path: Page 46.InsertExtendedText → Codeunit 378.SalesCheckIfAnyExtText → Codeunit 378.ReadLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 279 | READ | 10 |
| Table 280 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795037-2795038` — `ExtTextHeader.SETCURRENTKEY(
        "Table Name","No.","Language Code","All Language Codes","Starting Date","Ending Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795039` — `ExtTextHeader.SETRANGE("Starting Date",0D,DocDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795040` — `ExtTextHeader.SETFILTER("Ending Date",'%1..|%2',DocDate,0D);`
- **record_filter** — IF (LanguageCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795042` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795044` — `EXIT;`
- **record_filter** — IF (LanguageCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795046` — `ExtTextHeader.SETRANGE("Language Code",LanguageCode);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795048` — `ExtTextHeader.SETRANGE("All Language Codes",TRUE);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795049` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795051` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795055` — `ExtTextLine.SETRANGE("Table Name",ExtTextHeader."Table Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795056` — `ExtTextLine.SETRANGE("No.",ExtTextHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795057` — `ExtTextLine.SETRANGE("Language Code",ExtTextHeader."Language Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795058` — `ExtTextLine.SETRANGE("Text No.",ExtTextHeader."Text No.");`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795060` — `TmpExtTextLine.DELETEALL;`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795063` — `TmpExtTextLine.INSERT;`
- **exit** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795065` — `EXIT(TRUE);`

---

### Codeunit 56.CustInvDiscRecExists

- Depth: 2
- Call path: Page 46 → Codeunit 56.GetCustInvoiceDiscountPct → Codeunit 56.CustInvDiscRecExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 19 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763014` — `CustInvDisc.SETRANGE(Code,InvDiscCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763015` — `EXIT(NOT CustInvDisc.ISEMPTY);`

---

### Codeunit 56.InvoiceDiscIsAllowed

- Depth: 2
- Call path: Page 46 → Codeunit 56.ApplyInvDiscBasedOnAmt → Codeunit 56.InvoiceDiscIsAllowed
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763022` — `SalesReceivablesSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763023` — `EXIT(NOT (SalesReceivablesSetup."Calc. Inv. Discount" AND CustInvDiscRecExists(InvDiscCode)));`

---

### Codeunit 56.ResetRecalculateInvoiceDisc

- Depth: 2
- Call path: Page 46 → Codeunit 56.ApplyInvDiscBasedOnAmt → Codeunit 56.ResetRecalculateInvoiceDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 2 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763005` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763006` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763007` — `SalesLine.MODIFYALL("Recalculate Invoice Disc.",FALSE);`

---

### Codeunit 56.ShouldRedistributeInvoiceDiscountAmount

- Depth: 2
- Call path: Page 46 → Codeunit 57.SalesUpdateTotalsControls → Codeunit 56.ShouldRedistributeInvoiceDiscountAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762982` — `SalesHeader.CALCFIELDS("Recalculate Invoice Disc.");`
- **exit** — IF (NOT SalesHeader."Recalculate Invoice Disc.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762985` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762987` — `SalesReceivablesSetup.GET;`
- **exit** — IF ((SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) AND
         (SalesHeader."Invoice Discount Value" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762991` — `EXIT(FALSE);`
- **exit** — IF ((NOT SalesReceivablesSetup."Calc. Inv. Discount") AND
         (SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::None)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762996` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2762998` — `EXIT(TRUE);`

---

### Codeunit 57.GetCaptionWithCurrencyCode

- Depth: 2
- Call path: Page 46 → Codeunit 57.GetTotalExclVATCaption → Codeunit 57.GetCaptionWithCurrencyCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763321` — `GLSetup.GET;`
- **exit** — IF (CurrencyCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763327` — `EXIT('3,' + CaptionWithoutCurrencyCode + STRSUBSTNO(' (%1)',CurrencyCode));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763329` — `EXIT('3,' + CaptionWithoutCurrencyCode);`

---

### Codeunit 57.SalesCalculateTotalsWithInvoiceRounding

- Depth: 2
- Call path: Page 46.RedistributeTotalsOnAfterValidate → Codeunit 57.SalesRedistributeInvoiceDiscountAmounts → Codeunit 57.SalesCalculateTotalsWithInvoiceRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesHeader.GET(TempCurrentSalesLine."Document Type",TempCurrentSalesLine."Document No.")) THEN → IF (PreviousTotalSalesHeader."No." <> TempCurrentSalesLine."Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763179` — `PreviousTotalSalesHeader.GET(TempCurrentSalesLine."Document Type",TempCurrentSalesLine."Document No.");`
- **record_calculation** — IF (SalesHeader.GET(TempCurrentSalesLine."Document Type",TempCurrentSalesLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763180` — `PreviousTotalSalesHeader.CALCFIELDS(Amount,"Amount Including VAT");`

---

### Codeunit 57.SalesUpdateTotals

- Depth: 2
- Call path: Page 46 → Codeunit 57.SalesUpdateTotalsControls → Codeunit 57.SalesUpdateTotals
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763144` — `SalesHeader.CALCFIELDS(Amount,"Amount Including VAT","Invoice Discount Amount");`
- **exit** — IF (NOT SalesCheckNumberOfLinesLimit(SalesHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763153` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763156` — `EXIT(TRUE);`

---

### Codeunit 57.TotalControlsUpdateStyle

- Depth: 2
- Call path: Page 46 → Codeunit 57.SalesUpdateTotalsControls → Codeunit 57.TotalControlsUpdateStyle
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7000.ConvertPriceLCYToFCY

- Depth: 2
- Call path: Page 46.ShowPrices → Codeunit 7000.GetSalesLinePrice → Codeunit 7000.ConvertPriceLCYToFCY
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7000.ConvertPriceToUoM

- Depth: 2
- Call path: Page 46.ShowPrices → Codeunit 7000.GetSalesLinePrice → Codeunit 7000.ConvertPriceToUoM
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7000.ConvertPriceToVAT

- Depth: 2
- Call path: Page 46.ShowPrices → Codeunit 7000.GetSalesLinePrice → Codeunit 7000.ConvertPriceToVAT
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 325 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FromPricesInclVAT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937362` — `VATPostingSetup.GET(FromVATBusPostingGr,FromVATProdPostingGr);`
- **error** — IF (FromPricesInclVAT) THEN → CASE (VATPostingSetup."VAT Calculation Type") = VATPostingSetup."VAT Calculation Type"::"Sales Tax" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937368-2937371` — `ERROR(
              Text010,
              VATPostingSetup.FIELDCAPTION("VAT Calculation Type"),
              VATPostingSetup."VAT Calculation Type");`

---

### Codeunit 7000.IsInMinQty

- Depth: 2
- Call path: Page 46.ShowLineDisc → Codeunit 7000.GetSalesLineLineDisc → Codeunit 7000.IsInMinQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (UnitofMeasureCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937353` — `EXIT(MinQty <= QtyPerUOM * Qty);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937354` — `EXIT(MinQty <= Qty);`

---

### Codeunit 7000.SalesHeaderExchDate

- Depth: 2
- Call path: Page 46.ShowPrices → Codeunit 7000.GetSalesLinePrice → Codeunit 7000.SalesHeaderExchDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937697-2937699` — `WITH SalesHeader DO BEGIN
        IF "Posting Date" <> 0D THEN
          EXIT("Posting Date");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937700` — `EXIT(WORKDATE);`

---

### Codeunit 7000.SalesHeaderStartDate

- Depth: 2
- Call path: Page 46.ShowLineDisc → Codeunit 7000.GetSalesLineLineDisc → Codeunit 7000.SalesHeaderStartDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937709` — `EXIT("Posting Date")`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937712` — `EXIT("Order Date");`

---

### Codeunit 7000.SalesLineLineDiscExists

- Depth: 2
- Call path: Page 46.ShowLineDisc → Codeunit 7000.GetSalesLineLineDisc → Codeunit 7000.SalesLineLineDiscExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937528-2937533` — `WITH SalesLine DO
        IF (Type = Type::Item) AND Item.GET("No.") THEN BEGIN
          FindSalesLineDisc(
            TempSalesLineDisc,"Bill-to Customer No.",SalesHeader."Bill-to Contact No.",
            "Customer Disc. Group",'',"No.",Item."Item Disc. Group","Variant Code","Unit of Measure Code",
            SalesHeader."Currency Code",SalesHeaderStartDate(SalesHeader,DateCaption),ShowAll);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937534` — `EXIT(TempSalesLineDisc.FINDFIRST);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937536` — `EXIT(FALSE);`

---

### Codeunit 7000.SalesLinePriceExists

- Depth: 2
- Call path: Page 46.ShowPrices → Codeunit 7000.GetSalesLinePrice → Codeunit 7000.SalesLinePriceExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937515-2937520` — `WITH SalesLine DO
        IF (Type = Type::Item) AND Item.GET("No.") THEN BEGIN
          FindSalesPrice(
            TempSalesPrice,"Bill-to Customer No.",SalesHeader."Bill-to Contact No.",
            "Customer Price Group",'',"No.","Variant Code","Unit of Measure Code",
            SalesHeader."Currency Code",SalesHeaderStartDate(SalesHeader,DateCaption),ShowAll);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937521` — `EXIT(TempSalesPrice.FINDFIRST);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937523` — `EXIT(FALSE);`

---

### Codeunit 7000.SetCurrency

- Depth: 2
- Call path: Page 46.ShowLineDisc → Codeunit 7000.GetSalesLineLineDisc → Codeunit 7000.SetCurrency
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PricesInCurrency) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937321` — `Currency.GET(CurrencyCode2);`
- **record_validation** — IF (PricesInCurrency) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937322` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`
- **record_lookup** — IF (PricesInCurrency) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2937326` — `GLSetup.GET;`

---

### Codeunit 7000.SetUoM

- Depth: 2
- Call path: Page 46.ShowLineDisc → Codeunit 7000.GetSalesLineLineDisc → Codeunit 7000.SetUoM
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7000.SetVAT

- Depth: 2
- Call path: Page 46.ShowPrices → Codeunit 7000.GetSalesLinePrice → Codeunit 7000.SetVAT
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000778.SetSalesLine

- Depth: 2
- Call path: Page 46.ShowTracking → Page 99000822.SetSalesLine → Codeunit 99000778.SetSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 5 |
| Table 32 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2995473` — `CurrentSalesLine.TESTFIELD(Type,CurrentSalesLine.Type::Item);`
- **record_filter** — IF (CurrentSalesLine."Qty. Shipped (Base)" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2995483` — `SaleShptLine.SETCURRENTKEY("Order No.","Order Line No.");`
- **record_filter** — IF (CurrentSalesLine."Qty. Shipped (Base)" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2995484` — `SaleShptLine.SETRANGE("Order No.",CurrentSalesLine."Document No.");`
- **record_filter** — IF (CurrentSalesLine."Qty. Shipped (Base)" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2995485` — `SaleShptLine.SETRANGE("Order Line No.",CurrentSalesLine."Line No.");`
- **record_lookup** — IF (CurrentSalesLine."Qty. Shipped (Base)" <> 0) THEN → IF (SaleShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2995487-2995489` — `REPEAT
            IF ItemLedgEntry2.GET(SaleShptLine."Item Shpt. Entry No.") THEN
              ItemLedgEntry2.MARK(TRUE);`

---

### Codeunit 99000832.AssignForPlanning

- Depth: 2
- Call path: Page 46 → Codeunit 99000832.DeleteLine → Codeunit 99000832.AssignForPlanning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004717-3004719` — `WITH SalesLine DO BEGIN
        IF "Document Type" <> "Document Type"::Order THEN
          EXIT;`
- **exit** — IF (Type <> Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004721` — `EXIT;`

---

### Codeunit 99000832.DeleteInvoiceSpecFromLine

- Depth: 2
- Call path: Page 46 → Codeunit 99000832.DeleteLine → Codeunit 99000832.DeleteInvoiceSpecFromLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 9 |
| Table 37 | REF | 1 |
| Table 336 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004862-3004863` — `TrackingSpecification.SETCURRENTKEY("Source ID","Source Type",
        "Source Subtype","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004864` — `TrackingSpecification.SETRANGE("Source ID",SalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004865` — `TrackingSpecification.SETRANGE("Source Type",DATABASE::"Sales Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004866` — `TrackingSpecification.SETRANGE("Source Subtype",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004867` — `TrackingSpecification.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004868` — `TrackingSpecification.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004869` — `TrackingSpecification.SETRANGE("Source Ref. No.",SalesLine."Line No.");`
- **record_write** — IF (TrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004871-3004872` — `REPEAT
          TrackingSpecification.DELETE;`

---

### Codeunit 99000832.ReservEntryExist

- Depth: 2
- Call path: Page 46 → Codeunit 99000832.DeleteLineConfirm → Codeunit 99000832.ReservEntryExist
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3004413` — `EXIT(NOT ReservEntry.ISEMPTY);`

---

### Codeunit 99000845.DeleteItemTrackingConfirm

- Depth: 2
- Call path: Page 46 → Codeunit 99000832.DeleteLineConfirm → Codeunit 99000845.DeleteItemTrackingConfirm
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT ItemTrackingExist(CalcReservEntry2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013560` — `EXIT(TRUE);`
- **exit** — IF (CONFIRM(Text011,FALSE,CalcReservEntry2."Item No.",CalcReservEntry2.TextCaption)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013563` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013565` — `EXIT(FALSE);`

---

### Codeunit 99000845.DeleteReservEntries

- Depth: 2
- Call path: Page 46 → Codeunit 99000832.DeleteLine → Codeunit 99000845.DeleteReservEntries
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

### Codeunit 99000845.SetItemTrackingHandling

- Depth: 2
- Call path: Page 46 → Codeunit 99000832.DeleteLine → Codeunit 99000845.SetItemTrackingHandling
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.SetSalesLine

- Depth: 2
- Call path: Page 46 → Codeunit 99000832.DeleteLine → Codeunit 99000845.SetSalesLine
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
  - Evidence: `AllObjects.txt:3010303` — `TempTrackingSpecification.DELETEALL;`

---

### Table 37.CalcVATAmountLines

- Depth: 2
- Call path: Page 46 → Codeunit 56.ApplyInvDiscBasedOnAmt → Table 37.CalcVATAmountLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | READ | 2 |
| Table 4 | READ | 1 |
| Table 290 | WRITE | 6 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18685` — `Currency.GET(SalesHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18687` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NOT VATAmountLine.GET(
                   "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18711` — `VATAmountLine.INSERT;`
- **record_write** — CASE (QtyType) = QtyType::General (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18726` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Invoicing (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18776` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Shipping (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18800` — `VATAmountLine.MODIFY;`
- **record_write** — IF (RoundingLineInserted AND (TotalVATAmount <> 0)) THEN → IF (VATAmountLine.GET(SalesLine."VAT Identifier",SalesLine."VAT Calculation Type",
             SalesLine."Tax Group Code",FALSE,SalesLine."Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18930` — `VATAmountLine.MODIFY;`

---

### Table 37.UpdateVATOnLines

- Depth: 2
- Call path: Page 46 → Codeunit 56.ApplyInvDiscBasedOnAmt → Table 37.UpdateVATOnLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | READ | 1 |
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (QtyType = QtyType::Shipping) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18539` — `EXIT;`
- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18543` — `Currency.GET(SalesHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18545` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18552-18554` — `REPEAT
            IF NOT ZeroAmountLine(QtyType) THEN BEGIN
              VATAmountLine.GET("VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0);`
- **record_write** — IF (VATAmountLine.Modified) THEN → IF (NOT TempVATAmountLineRemainder.GET(
                     "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18561` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — IF (VATAmountLine.Modified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18666` — `TempVATAmountLineRemainder.MODIFY;`

---

## 4. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 29 | 0 |
| Table 1012 — Job Resource Price | READ | 28 | 0 |
| Table 1013 — Job Item Price | READ | 20 | 0 |
| Table 1014 — Job G/L Account Price | READ | 14 | 0 |
| Table 1020 — Job Usage Link | READ | 5 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 25 | 0 |
| Table 112 — Sales Invoice Header | READ | 12 | 1 |
| Table 113 — Sales Invoice Line | READ | 10 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 5 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 10 | 1 |
| Table 120 — Purch. Rcpt. Header | READ | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 5 | 0 |
| Table 122 — Purch. Inv. Header | READ | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 14 — Location | READ | 11 | 0 |
| Table 15 — G/L Account | READ | 12 | 0 |
| Table 156 — Resource | READ | 9 | 1 |
| Table 167 — Job | READ | 8 | 0 |
| Table 169 — Job Ledger Entry | READ | 1 | 0 |
| Table 17 — G/L Entry | READ | 13 | 1 |
| Table 18 — Customer | READ | 7 | 0 |
| Table 19 — Cust. Invoice Disc. | READ | 2 | 0 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 4 | 0 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 3 | 0 |
| Table 246 — Requisition Line | READ | 29 | 0 |
| Table 252 — General Posting Setup | READ | 3 | 0 |
| Table 27 — Item | READ | 58 | 1 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 308 — No. Series | READ | 2 | 1 |
| Table 309 — No. Series Line | READ | 8 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 8 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 4 | 0 |
| Table 32 — Item Ledger Entry | READ | 125 | 1 |
| Table 325 — VAT Posting Setup | READ | 4 | 0 |
| Table 336 — Tracking Specification | READ | 33 | 1 |
| Table 337 — Reservation Entry | READ | 224 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 339 — Item Application Entry | READ | 10 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 59 | 1 |
| Table 37 — Sales Line | READ | 304 | 1 |
| Table 38 — Purchase Header | READ | 15 | 0 |
| Table 39 — Purchase Line | READ | 39 | 0 |
| Table 4 — Currency | READ | 8 | 0 |
| Table 409 — SMTP Mail Setup | READ | 1 | 1 |
| Table 410 — IC G/L Account | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 5 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 3 | 0 |
| Table 43 — Purch. Comment Line | READ | 4 | 0 |
| Table 44 — Sales Comment Line | READ | 14 | 0 |
| Table 454 — Approval Entry | READ | 5 | 0 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50003 — Proforma Inv. Header | READ | 2 | 1 |
| Table 50004 — Proforma Inv. Line | READ | 4 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | READ | 4 | 1 |
| Table 5050 — Contact | READ | 1 | 0 |
| Table 5092 — Opportunity | READ | 5 | 0 |
| Table 5093 — Opportunity Entry | READ | 4 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 23 | 0 |
| Table 5407 — Prod. Order Component | READ | 22 | 0 |
| Table 5600 — Fixed Asset | READ | 2 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 1 | 1 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 27 | 0 |
| Table 5765 — Warehouse Request | READ | 5 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 14 | 0 |
| Table 5769 — Warehouse Setup | READ | 2 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 1 |
| Table 5790 — Shipping Agent Services | READ | 2 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 10 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 58 | 0 |
| Table 5900 — Service Header | READ | 6 | 0 |
| Table 5902 — Service Line | READ | 30 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5905 — Service Cost | READ | 3 | 0 |
| Table 5941 — Service Item Component | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 5 | 0 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6661 — Return Receipt Line | READ | 14 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 1 | 0 |
| Table 7312 — Warehouse Entry | READ | 8 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 18 | 1 |
| Table 7320 — Warehouse Shipment Header | READ | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 14 | 0 |
| Table 83 — Item Journal Line | READ | 11 | 0 |
| Table 900 — Assembly Header | READ | 25 | 0 |
| Table 901 — Assembly Line | READ | 22 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 914 — Posted Assemble-to-Order Link | READ | 2 | 0 |
| Table 92 — Customer Posting Group | READ | 9 | 1 |
| Table 98 — General Ledger Setup | READ | 5 | 1 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 16 | 0 |
| Table 99000849 — Action Message Entry | READ | 18 | 0 |
| Table 1003 — Job Planning Line | REF | 10 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 1 | 0 |
| Table 167 — Job | REF | 4 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 210 — Job Journal Line | REF | 2 | 0 |
| Table 246 — Requisition Line | REF | 16 | 0 |
| Table 32 — Item Ledger Entry | REF | 18 | 1 |
| Table 36 — Sales Header | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 46 | 0 |
| Table 39 — Purchase Line | REF | 20 | 1 |
| Table 5071 — Campaign | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 19 | 0 |
| Table 5407 — Prod. Order Component | REF | 15 | 0 |
| Table 5714 — Responsibility Center | REF | 4 | 0 |
| Table 5741 — Transfer Line | REF | 10 | 0 |
| Table 5902 — Service Line | REF | 12 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 11 | 1 |
| Table 900 — Assembly Header | REF | 11 | 0 |
| Table 901 — Assembly Line | REF | 11 | 0 |
| Table 99000829 — Planning Component | REF | 13 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 7 | 0 |
| Table 15 — G/L Account | RELATION | 2 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 2 | 0 |
| Table 200 — Work Type | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 20 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 3 | 0 |
| Table 349 — Dimension Value | RELATION | 3 | 0 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 2 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 2 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 1 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 37 — Sales Line | SOURCE | 2 | 0 |
| Table 99000799 — Order Tracking Entry | SOURCE | 1 | 0 |
| Table 99000880 — Order Promising Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 20 | 0 |
| Table 1012 — Job Resource Price | VAR | 7 | 0 |
| Table 1013 — Job Item Price | VAR | 4 | 0 |
| Table 1014 — Job G/L Account Price | VAR | 4 | 0 |
| Table 1020 — Job Usage Link | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 5 | 0 |
| Table 111 — Sales Shipment Line | VAR | 16 | 0 |
| Table 112 — Sales Invoice Header | VAR | 12 | 1 |
| Table 113 — Sales Invoice Line | VAR | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 8 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 2 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 8 | 0 |
| Table 15 — G/L Account | VAR | 7 | 0 |
| Table 156 — Resource | VAR | 6 | 1 |
| Table 167 — Job | VAR | 8 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 5 | 0 |
| Table 19 — Cust. Invoice Disc. | VAR | 1 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 201 — Resource Price | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 5 | 0 |
| Table 210 — Job Journal Line | VAR | 13 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 246 — Requisition Line | VAR | 15 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 2 | 0 |
| Table 27 — Item | VAR | 49 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 308 — No. Series | VAR | 1 | 1 |
| Table 309 — No. Series Line | VAR | 2 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 5 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 3 | 0 |
| Table 32 — Item Ledger Entry | VAR | 35 | 0 |
| Table 325 — VAT Posting Setup | VAR | 3 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 3 | 0 |
| Table 336 — Tracking Specification | VAR | 25 | 0 |
| Table 337 — Reservation Entry | VAR | 104 | 0 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 82 | 0 |
| Table 37 — Sales Line | VAR | 196 | 0 |
| Table 38 — Purchase Header | VAR | 11 | 0 |
| Table 39 — Purchase Line | VAR | 23 | 0 |
| Table 4 — Currency | VAR | 8 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 1 |
| Table 410 — IC G/L Account | VAR | 3 | 0 |
| Table 413 — IC Partner | VAR | 3 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 3 | 0 |
| Table 44 — Sales Comment Line | VAR | 5 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 1 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50003 — Proforma Inv. Header | VAR | 3 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 3 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 1 | 0 |
| Table 5092 — Opportunity | VAR | 1 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 12 | 0 |
| Table 5407 — Prod. Order Component | VAR | 11 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 1 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 7 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 7 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 2 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 9 | 0 |
| Table 5900 — Service Header | VAR | 15 | 0 |
| Table 5902 — Service Line | VAR | 24 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 2 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 6507 — Item Entry Relation | VAR | 5 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 3 | 0 |
| Table 6661 — Return Receipt Line | VAR | 5 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7002 — Sales Price | VAR | 8 | 0 |
| Table 7004 — Sales Line Discount | VAR | 6 | 0 |
| Table 7030 — Campaign Target Group | VAR | 2 | 0 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 3 | 1 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 5 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 753 — Standard Item Journal Line | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 780 — Certificate of Supply | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 5 | 0 |
| Table 83 — Item Journal Line | VAR | 17 | 0 |
| Table 900 — Assembly Header | VAR | 27 | 0 |
| Table 901 — Assembly Line | VAR | 11 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 6 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 4 | 0 |
| Table 92 — Customer Posting Group | VAR | 3 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000799 — Order Tracking Entry | VAR | 4 | 0 |
| Table 99000829 — Planning Component | VAR | 11 | 0 |
| Table 99000849 — Action Message Entry | VAR | 3 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 2 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 7 | 0 |
| Table 113 — Sales Invoice Line | WRITE | 7 | 0 |
| Table 114 — Sales Cr.Memo Header | WRITE | 7 | 0 |
| Table 115 — Sales Cr.Memo Line | WRITE | 7 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 1 | 0 |
| Table 246 — Requisition Line | WRITE | 1 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 336 — Tracking Specification | WRITE | 4 | 0 |
| Table 337 — Reservation Entry | WRITE | 11 | 0 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 36 — Sales Header | WRITE | 6 | 1 |
| Table 37 — Sales Line | WRITE | 24 | 1 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 4 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 1 | 0 |
| Table 44 — Sales Comment Line | WRITE | 4 | 0 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 5092 — Opportunity | WRITE | 1 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 1 | 0 |
| Table 5765 — Warehouse Request | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 7 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 3 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6660 — Return Receipt Header | WRITE | 2 | 0 |
| Table 6661 — Return Receipt Line | WRITE | 3 | 0 |
| Table 7002 — Sales Price | WRITE | 2 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7030 — Campaign Target Group | WRITE | 4 | 0 |
| Table 900 — Assembly Header | WRITE | 1 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 10 | 0 |

## 5. Unresolved call targets

- `Page 46.OpenPurchOrderForm` → `Page 50`: CALL edge targets an object/non-procedure graph node
- `Page 46.OpenSpecialPurchOrderForm` → `Page 50`: CALL edge targets an object/non-procedure graph node

## 6. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 57.SalesUpdateTotals | CHANGED | Codeunit 57.SalesCalculateTotalsWithInvoiceRounding | MODIFIED_STANDARD |
| Codeunit 57.SalesUpdateTotals | CHANGED | Codeunit 57.SalesCheckNumberOfLinesLimit | MODIFIED_STANDARD |
| Codeunit 57.SalesUpdateTotalsControls | MODIFIED_STANDARD | Codeunit 57.SalesUpdateTotals | CHANGED |
| Codeunit 99000832.DeleteLine | MODIFIED_STANDARD | Codeunit 99000845.DeleteReservEntries | STANDARD_UNCHANGED |
| Codeunit 99000832.DeleteLine | MODIFIED_STANDARD | Codeunit 99000845.SetItemTrackingHandling | STANDARD_UNCHANGED |
| Codeunit 99000832.DeleteLine | MODIFIED_STANDARD | Codeunit 99000845.SetSalesLine | STANDARD_UNCHANGED |
| Codeunit 99000832.DeleteLineConfirm | MODIFIED_STANDARD | Codeunit 99000845.DeleteItemTrackingConfirm | STANDARD_UNCHANGED |
| Codeunit 99000832.DeleteLineConfirm | MODIFIED_STANDARD | Codeunit 99000845.SetSalesLine | STANDARD_UNCHANGED |
| Page 46.InsertExtendedText | MODIFIED_STANDARD | Codeunit 378.InsertSalesExtText | STANDARD_UNCHANGED |
| Page 46.InsertExtendedText | MODIFIED_STANDARD | Codeunit 378.MakeUpdate | STANDARD_UNCHANGED |
| Page 46.InsertExtendedText | MODIFIED_STANDARD | Codeunit 378.SalesCheckIfAnyExtText | STANDARD_UNCHANGED |
| Page 46.OrderPromisingLine | MODIFIED_STANDARD | Page 99000959.SetSourceType | STANDARD_UNCHANGED |
| Page 46.ShowLineDisc | MODIFIED_STANDARD | Codeunit 7000.GetSalesLineLineDisc | STANDARD_UNCHANGED |
| Page 46.ShowPrices | MODIFIED_STANDARD | Codeunit 7000.GetSalesLinePrice | STANDARD_UNCHANGED |
| Page 46.ShowTracking | MODIFIED_STANDARD | Page 99000822.SetSalesLine | STANDARD_UNCHANGED |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

## 7. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting object nodes (for example Var.RUN) are reported as unresolved targets, not expanded into guessed procedures.
- Calls absent from the graph, dynamic dispatch, triggers and implicit side effects are not discovered.
- Missing or ambiguous source exports are reported rather than inferred.
- Depth is measured in procedure-call edges; starting all procedures of an object begins at depth zero.
- Each procedure has one shortest first-discovered call_path; alternate paths are retained in call_edges, not collapsed into a single asserted execution path.
- Branch-effect counts are syntactic source occurrences, not execution counts.
- A source-level MODIFY/INSERT/DELETE is not proof that the database change committed.
- Record filter and snapshot conclusions require explicit supported input values; absent values remain unknown.

## 8. Reproducibility

The companion JSON file contains the full trace payload, including source-resolution status,
condition trees, assignment/filter analysis, graph edges, and branch-effect evidence.

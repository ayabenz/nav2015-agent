# NAV Business Process: Codeunit 57

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 57`
- Maximum call depth: `2`
- Procedures discovered: `41`
- CALL edges: `34`
- Procedures with condition analysis: `41`
- Table metadata loaded: `117`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 41 |
| Call edges | 34 |
| Tables referenced | 126 |
| Unresolved call targets | 0 |
| Table usage READ | 1058 |
| Table usage REF | 73 |
| Table usage RELATION | 21 |
| Table usage SOURCE | 4 |
| Table usage VAR | 699 |
| Table usage WRITE | 165 |
| Source effect exit | 34 |
| Source effect object_run | 2 |
| Source effect record_calculation | 12 |
| Source effect record_filter | 15 |
| Source effect record_lookup | 17 |
| Source effect record_validation | 16 |
| Source effect record_write | 14 |

## 3. Procedure call paths

### Codeunit 57.CalculateBayanganPostedSalesInvoiceTotals

- Depth: 0
- Call path: Codeunit 57.CalculateBayanganPostedSalesInvoiceTotals
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 2 |
| Table 50043 | READ | 2 |

**Source-level effects by branch**

- **record_calculation** — IF (SalesInvoiceHeader.GET(SalesInvoiceLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763373` — `SalesInvoiceHeader.CALCFIELDS(Amount,"Amount Including VAT","Invoice Discount Amount");`

---

### Codeunit 57.CalculatePostedPurchCreditMemoTotals

- Depth: 0
- Call path: Codeunit 57.CalculatePostedPurchCreditMemoTotals
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 124 | READ | 2 |

**Source-level effects by branch**

- **record_calculation** — IF (PurchCrMemoHdr.GET(PurchCrMemoLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763285` — `PurchCrMemoHdr.CALCFIELDS(Amount,"Amount Including VAT","Invoice Discount Amount");`

---

### Codeunit 57.CalculatePostedPurchInvoiceTotals

- Depth: 0
- Call path: Codeunit 57.CalculatePostedPurchInvoiceTotals
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 122 | READ | 2 |

**Source-level effects by branch**

- **record_calculation** — IF (PurchInvHeader.GET(PurchInvLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763277` — `PurchInvHeader.CALCFIELDS(Amount,"Amount Including VAT","Invoice Discount Amount");`

---

### Codeunit 57.CalculatePostedSalesCreditMemoTotals

- Depth: 0
- Call path: Codeunit 57.CalculatePostedSalesCreditMemoTotals
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 114 | READ | 2 |

**Source-level effects by branch**

- **record_calculation** — IF (SalesCrMemoHeader.GET(SalesCrMemoLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763113` — `SalesCrMemoHeader.CALCFIELDS(Amount,"Amount Including VAT","Invoice Discount Amount");`

---

### Codeunit 57.CalculatePostedSalesInvoiceTotals

- Depth: 0
- Call path: Codeunit 57.CalculatePostedSalesInvoiceTotals
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 2 |
| Table 50043 | READ | 2 |

**Source-level effects by branch**

- **record_calculation** — IF (SalesInvoiceHeader.GET(SalesInvoiceLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763105` — `SalesInvoiceHeader.CALCFIELDS(Amount,"Amount Including VAT","Invoice Discount Amount");`

---

### Codeunit 57.CalculateProformaInvoiceTotals

- Depth: 0
- Call path: Codeunit 57.CalculateProformaInvoiceTotals
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50003 | READ | 2 |

**Source-level effects by branch**

- **record_calculation** — IF (ProformaInvoiceHeader.GET(ProformaInvoiceLine."Document Type", ProformaInvoiceLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763381` — `ProformaInvoiceHeader.CALCFIELDS(Amount, "Amount Including VAT","Invoice Discount Amount");`

---

### Codeunit 57.GetCaptionWithCurrencyCode

- Depth: 0
- Call path: Codeunit 57.GetCaptionWithCurrencyCode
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

### Codeunit 57.GetCaptionWithVATInfo

- Depth: 0
- Call path: Codeunit 57.GetCaptionWithVATInfo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (IncludesVAT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763335` — `EXIT('2,1,' + CaptionWithoutVATInfo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763337` — `EXIT('2,0,' + CaptionWithoutVATInfo);`

---

### Codeunit 57.GetInvoiceDiscAmountWithVATCaption

- Depth: 0
- Call path: Codeunit 57.GetInvoiceDiscAmountWithVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763342` — `EXIT(GetCaptionWithVATInfo(InvoiceDiscountAmountLbl,IncludesVAT));`

---

### Codeunit 57.GetInvoiceDiscPctWithVATCaption

- Depth: 0
- Call path: Codeunit 57.GetInvoiceDiscPctWithVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763347` — `EXIT(GetCaptionWithVATInfo(InvoiceDiscPctLbl,IncludesVAT));`

---

### Codeunit 57.GetTotalExclVATCaption

- Depth: 0
- Call path: Codeunit 57.GetTotalExclVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763313` — `EXIT(GetCaptionWithCurrencyCode(TotalAmountExclVATLbl,CurrencyCode));`

---

### Codeunit 57.GetTotalInclVATCaption

- Depth: 0
- Call path: Codeunit 57.GetTotalInclVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763308` — `EXIT(GetCaptionWithCurrencyCode(TotalAmountInclVatLbl,CurrencyCode));`

---

### Codeunit 57.GetTotalVATCaption

- Depth: 0
- Call path: Codeunit 57.GetTotalVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763303` — `EXIT(GetCaptionWithCurrencyCode(TotalVATLbl,CurrencyCode));`

---

### Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding

- Depth: 0
- Call path: Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — IF (PurchaseHeader.GET(TempCurrentPurchaseLine."Document Type",TempCurrentPurchaseLine."Document No.")) THEN → IF (PreviousTotalPurchaseHeader."No." <> TempCurrentPurchaseLine."Document No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763255` — `PreviousTotalPurchaseHeader.GET(TempCurrentPurchaseLine."Document Type",TempCurrentPurchaseLine."Document No.");`
- **record_calculation** — IF (PurchaseHeader.GET(TempCurrentPurchaseLine."Document Type",TempCurrentPurchaseLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763256` — `PreviousTotalPurchaseHeader.CALCFIELDS(Amount,"Amount Including VAT");`

---

### Codeunit 57.PurchaseCheckNumberOfLinesLimit

- Depth: 0
- Call path: Codeunit 57.PurchaseCheckNumberOfLinesLimit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763364` — `PurchaseLine.SETRANGE("Document No.",PurchaseHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763365` — `PurchaseLine.SETRANGE("Document Type",PurchaseHeader."Document Type");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763367` — `EXIT(PurchaseLine.COUNT <= 100);`

---

### Codeunit 57.PurchaseRedistributeInvoiceDiscountAmounts

- Depth: 0
- Call path: Codeunit 57.PurchaseRedistributeInvoiceDiscountAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **object_run** — IF ("Recalculate Invoice Disc.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763268` — `CODEUNIT.RUN(CODEUNIT::"Purch - Calc Disc. By Type",TempPurchaseLine);`

---

### Codeunit 57.PurchaseUpdateTotals

- Depth: 0
- Call path: Codeunit 57.PurchaseUpdateTotals
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763224` — `PurchaseHeader.CALCFIELDS(Amount,"Amount Including VAT","Invoice Discount Amount");`
- **exit** — IF (NOT PurchaseCheckNumberOfLinesLimit(PurchaseHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763232` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763235` — `EXIT(TRUE);`

---

### Codeunit 57.PurchaseUpdateTotalsControls

- Depth: 0
- Call path: Codeunit 57.PurchaseUpdateTotalsControls
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (CurrentPurchaseLine."Document No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763203` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763205` — `TotalPurchaseHeader.GET(CurrentPurchaseLine."Document Type",CurrentPurchaseLine."Document No.");`

---

### Codeunit 57.SalesCalculateTotalsWithInvoiceRounding

- Depth: 0
- Call path: Codeunit 57.SalesCalculateTotalsWithInvoiceRounding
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

### Codeunit 57.SalesCheckNumberOfLinesLimit

- Depth: 0
- Call path: Codeunit 57.SalesCheckNumberOfLinesLimit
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

- Depth: 0
- Call path: Codeunit 57.SalesRedistributeInvoiceDiscountAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **object_run** — IF ("Recalculate Invoice Disc.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763192` — `CODEUNIT.RUN(CODEUNIT::"Sales - Calc Discount By Type",TempSalesLine);`

---

### Codeunit 57.SalesUpdateTotals

- Depth: 0
- Call path: Codeunit 57.SalesUpdateTotals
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

### Codeunit 57.SalesUpdateTotalsControls

- Depth: 0
- Call path: Codeunit 57.SalesUpdateTotalsControls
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

### Codeunit 57.TotalControlsUpdateStyle

- Depth: 0
- Call path: Codeunit 57.TotalControlsUpdateStyle
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 56.InvoiceDiscIsAllowed

- Depth: 1
- Call path: Codeunit 57.SalesUpdateTotalsControls → Codeunit 56.InvoiceDiscIsAllowed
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

### Codeunit 56.ShouldRedistributeInvoiceDiscountAmount

- Depth: 1
- Call path: Codeunit 57.SalesUpdateTotalsControls → Codeunit 56.ShouldRedistributeInvoiceDiscountAmount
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

### Codeunit 66.InvoiceDiscIsAllowed

- Depth: 1
- Call path: Codeunit 57.PurchaseUpdateTotalsControls → Codeunit 66.InvoiceDiscIsAllowed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764227` — `PurchasesPayablesSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764228` — `EXIT(NOT (PurchasesPayablesSetup."Calc. Inv. Discount" AND VendorInvDiscRecExists(InvDiscCode)));`

---

### Codeunit 66.ShouldRedistributeInvoiceDiscountAmount

- Depth: 1
- Call path: Codeunit 57.PurchaseUpdateTotalsControls → Codeunit 66.ShouldRedistributeInvoiceDiscountAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764187` — `PurchHeader.CALCFIELDS("Recalculate Invoice Disc.");`
- **exit** — IF (NOT PurchHeader."Recalculate Invoice Disc.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764190` — `EXIT(FALSE);`
- **exit** — IF ((PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) AND
         (PurchHeader."Invoice Discount Value" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764195` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764197` — `PurchPayablesSetup.GET;`
- **exit** — IF ((NOT PurchPayablesSetup."Calc. Inv. Discount") AND
         (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::None)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764201` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764203` — `EXIT(TRUE);`

---

### Codeunit 80.GetSalesLines

- Depth: 1
- Call path: Codeunit 57.SalesCalculateTotalsWithInvoiceRounding → Codeunit 80.GetSalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.SumSalesLinesTemp

- Depth: 1
- Call path: Codeunit 57.SalesCalculateTotalsWithInvoiceRounding → Codeunit 80.SumSalesLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.GetPurchLines

- Depth: 1
- Call path: Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding → Codeunit 90.GetPurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.SumPurchLinesTemp

- Depth: 1
- Call path: Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding → Codeunit 90.SumPurchLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 98.GetCurrencyCode

- Depth: 1
- Call path: Codeunit 57.GetCaptionWithCurrencyCode → Table 98.GetCurrencyCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE (CurrencyCode) = '' (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:39584` — `EXIT("LCY Code");`
- **exit** — CASE (CurrencyCode) = "LCY Code" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:39586` — `EXIT('');`
- **exit** — CASE (CurrencyCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:39588` — `EXIT(CurrencyCode);`

---

### Codeunit 56.CustInvDiscRecExists

- Depth: 2
- Call path: Codeunit 57.SalesUpdateTotalsControls → Codeunit 56.InvoiceDiscIsAllowed → Codeunit 56.CustInvDiscRecExists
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

### Codeunit 66.VendorInvDiscRecExists

- Depth: 2
- Call path: Codeunit 57.PurchaseUpdateTotalsControls → Codeunit 66.InvoiceDiscIsAllowed → Codeunit 66.VendorInvDiscRecExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 24 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764219` — `VendorInvoiceDisc.SETRANGE(Code,InvDiscCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764220` — `EXIT(NOT VendorInvoiceDisc.ISEMPTY);`

---

### Codeunit 80.CreatePrepaymentLines

- Depth: 2
- Call path: Codeunit 57.SalesCalculateTotalsWithInvoiceRounding → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines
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

### Codeunit 80.MergeSaleslines

- Depth: 2
- Call path: Codeunit 57.SalesCalculateTotalsWithInvoiceRounding → Codeunit 80.GetSalesLines → Codeunit 80.MergeSaleslines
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

### Codeunit 80.SumSalesLines2

- Depth: 2
- Call path: Codeunit 57.SalesCalculateTotalsWithInvoiceRounding → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2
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

### Codeunit 90.CreatePrepmtLines

- Depth: 2
- Call path: Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 39 | READ | 4 |
| Table 123 | REF | 1 |
| Table 39 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779273` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779322` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779323` — `GenPostingSetup.TESTFIELD("Purch. Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779325` — `GLAcc.GET(GenPostingSetup."Purch. Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779328` — `TempPrepmtPurchLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779329` — `TempPrepmtPurchLine.SETRANGE("Job No.","Job No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779330` — `TempPrepmtPurchLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779331` — `TempLineFound := TempPrepmtPurchLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779338-2779339` — `TempPrepmtPurchLine.VALIDATE(
                  "Direct Unit Cost",TempPrepmtPurchLine."Direct Unit Cost" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779340` — `TempPrepmtPurchLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779344` — `TempPrepmtPurchLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779352` — `TempPrepmtPurchLine.VALIDATE(Type,TempPrepmtPurchLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779355` — `TempPrepmtPurchLine.VALIDATE("No.",GenPostingSetup."Purch. Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779356` — `TempPrepmtPurchLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779360` — `TempPrepmtPurchLine.VALIDATE("Direct Unit Cost","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779361` — `TempPrepmtPurchLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779373` — `TempPrepmtPurchLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779386` — `TempPrepmtPurchLine.INSERT;`

---

### Codeunit 90.MergePurchLines

- Depth: 2
- Call path: Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding → Codeunit 90.GetPurchLines → Codeunit 90.MergePurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779710` — `MergedPurchLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2779719` — `MergedPurchLine.INSERT;`

---

### Codeunit 90.SumPurchLines2

- Depth: 2
- Call path: Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 39 | READ | 4 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777819` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777823` — `PurchSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777825` — `OldPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777826` — `OldPurchLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertPurchLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2777859` — `NewPurchLine.INSERT;`

---

## 4. Condition-to-data lineage

### Codeunit 57.CalculateBayanganPostedSalesInvoiceTotals

IF condition: SalesInvoiceHeader.GET(SalesInvoiceLine."Document No.")
- Source: AllObjects.txt:2763372
- Table field references:
  - SalesInvoiceLine -> Table 50044 (Bayangan Sales Invoice Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesInvoiceLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.CalculatePostedPurchCreditMemoTotals

IF condition: PurchCrMemoHdr.GET(PurchCrMemoLine."Document No.")
- Source: AllObjects.txt:2763284
- Table field references:
  - PurchCrMemoLine -> Table 125 (Purch. Cr. Memo Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchCrMemoLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.CalculatePostedPurchInvoiceTotals

IF condition: PurchInvHeader.GET(PurchInvLine."Document No.")
- Source: AllObjects.txt:2763276
- Table field references:
  - PurchInvLine -> Table 123 (Purch. Inv. Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchInvLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.CalculatePostedSalesCreditMemoTotals

IF condition: SalesCrMemoHeader.GET(SalesCrMemoLine."Document No.")
- Source: AllObjects.txt:2763112
- Table field references:
  - SalesCrMemoLine -> Table 115 (Sales Cr.Memo Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesCrMemoLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.CalculatePostedSalesInvoiceTotals

IF condition: SalesInvoiceHeader.GET(SalesInvoiceLine."Document No.")
- Source: AllObjects.txt:2763104
- Table field references:
  - SalesInvoiceLine -> Table 113 (Sales Invoice Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesInvoiceLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.CalculateProformaInvoiceTotals

IF condition: ProformaInvoiceHeader.GET(ProformaInvoiceLine."Document Type", ProformaInvoiceLine."Document No.")
- Source: AllObjects.txt:2763380
- Table field references:
  - ProformaInvoiceLine -> Table 50004 (Proforma Inv. Line).Document Type [Field 1, Option]
  - ProformaInvoiceLine -> Table 50004 (Proforma Inv. Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProformaInvoiceLine."Document Type", ProformaInvoiceLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.GetCaptionWithCurrencyCode

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:2763320
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode <> ''
- Source: AllObjects.txt:2763326
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - CurrencyCode := GLSetup.GetCurrencyCode(CurrencyCode) (source line 2763322)
      - Depends on CurrencyCode assigned GLSetup.GetCurrencyCode(CurrencyCode) at line 2763322
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.GetCaptionWithVATInfo

IF condition: IncludesVAT
- Source: AllObjects.txt:2763334
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IncludesVAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding

IF condition: PurchaseHeader.GET(TempCurrentPurchaseLine."Document Type",TempCurrentPurchaseLine."Document No.")
- Source: AllObjects.txt:2763247
- Table field references:
  - TempCurrentPurchaseLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - TempCurrentPurchaseLine -> Table 39 (Purchase Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempCurrentPurchaseLine."Document Type", TempCurrentPurchaseLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PreviousTotalPurchaseHeader."No." <> TempCurrentPurchaseLine."Document No."
- Source: AllObjects.txt:2763254
- Table field references:
  - PreviousTotalPurchaseHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
  - TempCurrentPurchaseLine -> Table 39 (Purchase Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.GET(TempCurrentPurchaseLine."Document Type",TempCurrentPurchaseLine."Document No.")) = True
    - Unresolved incoming values: PreviousTotalPurchaseHeader."No.", TempCurrentPurchaseLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.PurchaseRedistributeInvoiceDiscountAmounts

IF condition: "Recalculate Invoice Disc."
- Source: AllObjects.txt:2763267
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.PurchaseUpdateTotals

IF condition: NOT PurchaseCheckNumberOfLinesLimit(PurchaseHeader)
- Source: AllObjects.txt:2763231
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.PurchaseUpdateTotalsControls

IF condition: CurrentPurchaseLine."Document No." = ''
- Source: AllObjects.txt:2763202
- Table field references:
  - CurrentPurchaseLine -> Table 39 (Purchase Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentPurchaseLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RefreshMessageEnabled
- Source: AllObjects.txt:2763208
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentPurchaseLine."Document No." = '') = True
    - RefreshMessageEnabled := PurchCalcDiscByType.ShouldRedistributeInvoiceDiscountAmount(TotalPurchaseHeader) (source line 2763206)
      - Upstream TotalPurchaseHeader has no tracked assignment on this path
  - Incoming path 2: IF (CurrentPurchaseLine."Document No." = '') = False
    - RefreshMessageEnabled := PurchCalcDiscByType.ShouldRedistributeInvoiceDiscountAmount(TotalPurchaseHeader) (source line 2763206)
      - Upstream TotalPurchaseHeader has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RefreshMessageEnabled
- Source: AllObjects.txt:2763215
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentPurchaseLine."Document No." = '') = True -> IF (NOT RefreshMessageEnabled) = True
    - Unresolved incoming values: RefreshMessageEnabled
  - Incoming path 2: IF (CurrentPurchaseLine."Document No." = '') = False -> IF (NOT RefreshMessageEnabled) = True
    - Unresolved incoming values: RefreshMessageEnabled
  - Incoming path 3: IF (CurrentPurchaseLine."Document No." = '') = True -> IF (NOT RefreshMessageEnabled) = False
    - Unresolved incoming values: RefreshMessageEnabled
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.SalesCalculateTotalsWithInvoiceRounding

IF condition: SalesHeader.GET(TempCurrentSalesLine."Document Type",TempCurrentSalesLine."Document No.")
- Source: AllObjects.txt:2763171
- Table field references:
  - TempCurrentSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - TempCurrentSalesLine -> Table 37 (Sales Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempCurrentSalesLine."Document Type", TempCurrentSalesLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PreviousTotalSalesHeader."No." <> TempCurrentSalesLine."Document No."
- Source: AllObjects.txt:2763178
- Table field references:
  - PreviousTotalSalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
  - TempCurrentSalesLine -> Table 37 (Sales Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.GET(TempCurrentSalesLine."Document Type",TempCurrentSalesLine."Document No.")) = True
    - Unresolved incoming values: PreviousTotalSalesHeader."No.", TempCurrentSalesLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.SalesRedistributeInvoiceDiscountAmounts

IF condition: "Recalculate Invoice Disc."
- Source: AllObjects.txt:2763191
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.SalesUpdateTotals

IF condition: NOT SalesCheckNumberOfLinesLimit(SalesHeader)
- Source: AllObjects.txt:2763152
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.SalesUpdateTotalsControls

IF condition: CurrentSalesLine."Document No." = ''
- Source: AllObjects.txt:2763122
- Table field references:
  - CurrentSalesLine -> Table 37 (Sales Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentSalesLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RefreshMessageEnabled
- Source: AllObjects.txt:2763128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSalesLine."Document No." = '') = True
    - RefreshMessageEnabled := SalesCalcDiscountByType.ShouldRedistributeInvoiceDiscountAmount(TotalSalesHeader) (source line 2763126)
      - Upstream TotalSalesHeader has no tracked assignment on this path
  - Incoming path 2: IF (CurrentSalesLine."Document No." = '') = False
    - RefreshMessageEnabled := SalesCalcDiscountByType.ShouldRedistributeInvoiceDiscountAmount(TotalSalesHeader) (source line 2763126)
      - Upstream TotalSalesHeader has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RefreshMessageEnabled
- Source: AllObjects.txt:2763135
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSalesLine."Document No." = '') = True -> IF (NOT RefreshMessageEnabled) = True
    - Unresolved incoming values: RefreshMessageEnabled
  - Incoming path 2: IF (CurrentSalesLine."Document No." = '') = False -> IF (NOT RefreshMessageEnabled) = True
    - Unresolved incoming values: RefreshMessageEnabled
  - Incoming path 3: IF (CurrentSalesLine."Document No." = '') = True -> IF (NOT RefreshMessageEnabled) = False
    - Unresolved incoming values: RefreshMessageEnabled
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.TotalControlsUpdateStyle

IF condition: RefreshMessageEnabled
- Source: AllObjects.txt:2763292
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RefreshMessageEnabled
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 56.ShouldRedistributeInvoiceDiscountAmount

IF condition: NOT SalesHeader."Recalculate Invoice Disc."
- Source: AllObjects.txt:2762984
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Recalculate Invoice Disc. [Field 56, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Recalculate Invoice Disc."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) AND          (SalesHeader."Invoice Discount Value" = 0)
- Source: AllObjects.txt:2762988
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Invoice Discount Calculation [Field 121, Option]
  - SalesHeader -> Table 36 (Sales Header).Invoice Discount Value [Field 122, Decimal]
- Option member: Invoice Discount Calculation::Amount - unverified; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader."Recalculate Invoice Disc.") = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation", SalesHeader."Invoice Discount Value"
  - Incoming path 2: IF (NOT SalesHeader."Recalculate Invoice Disc.") = False
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation", SalesHeader."Invoice Discount Value"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT SalesReceivablesSetup."Calc. Inv. Discount") AND          (SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::None)
- Source: AllObjects.txt:2762993
- Table field references:
  - SalesReceivablesSetup -> Table 311 (Sales & Receivables Setup).Calc. Inv. Discount [Field 24, Boolean]
  - SalesHeader -> Table 36 (Sales Header).Invoice Discount Calculation [Field 121, Option]
- Option member: Invoice Discount Calculation::None - resolved; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesHeader."Recalculate Invoice Disc.") = True -> IF ((SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) A…) = True
    - Unresolved incoming values: SalesReceivablesSetup."Calc. Inv. Discount", SalesHeader."Invoice Discount Calculation"
  - Incoming path 2: IF (NOT SalesHeader."Recalculate Invoice Disc.") = False -> IF ((SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) A…) = True
    - Unresolved incoming values: SalesReceivablesSetup."Calc. Inv. Discount", SalesHeader."Invoice Discount Calculation"
  - Incoming path 3: IF (NOT SalesHeader."Recalculate Invoice Disc.") = True -> IF ((SalesHeader."Invoice Discount Calculation" = SalesHeader."Invoice Discount Calculation"::Amount) A…) = False
    - Unresolved incoming values: SalesReceivablesSetup."Calc. Inv. Discount", SalesHeader."Invoice Discount Calculation"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 66.ShouldRedistributeInvoiceDiscountAmount

IF condition: NOT PurchHeader."Recalculate Invoice Disc."
- Source: AllObjects.txt:2764189
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Recalculate Invoice Disc. [Field 56, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Recalculate Invoice Disc."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) AND          (PurchHeader."Invoice Discount Value" = 0)
- Source: AllObjects.txt:2764192
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Invoice Discount Calculation [Field 121, Option]
  - PurchHeader -> Table 38 (Purchase Header).Invoice Discount Value [Field 122, Decimal]
- Option member: Invoice Discount Calculation::Amount - unverified; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchHeader."Recalculate Invoice Disc.") = True
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation", PurchHeader."Invoice Discount Value"
  - Incoming path 2: IF (NOT PurchHeader."Recalculate Invoice Disc.") = False
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation", PurchHeader."Invoice Discount Value"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT PurchPayablesSetup."Calc. Inv. Discount") AND          (PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::None)
- Source: AllObjects.txt:2764198
- Table field references:
  - PurchPayablesSetup -> Table 312 (Purchases & Payables Setup).Calc. Inv. Discount [Field 20, Boolean]
  - PurchHeader -> Table 38 (Purchase Header).Invoice Discount Calculation [Field 121, Option]
- Option member: Invoice Discount Calculation::None - resolved; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PurchHeader."Recalculate Invoice Disc.") = True -> IF ((PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) A…) = True
    - Unresolved incoming values: PurchPayablesSetup."Calc. Inv. Discount", PurchHeader."Invoice Discount Calculation"
  - Incoming path 2: IF (NOT PurchHeader."Recalculate Invoice Disc.") = False -> IF ((PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) A…) = True
    - Unresolved incoming values: PurchPayablesSetup."Calc. Inv. Discount", PurchHeader."Invoice Discount Calculation"
  - Incoming path 3: IF (NOT PurchHeader."Recalculate Invoice Disc.") = True -> IF ((PurchHeader."Invoice Discount Calculation" = PurchHeader."Invoice Discount Calculation"::Amount) A…) = False
    - Unresolved incoming values: PurchPayablesSetup."Calc. Inv. Discount", PurchHeader."Invoice Discount Calculation"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLines

IF condition: QtyType = QtyType::Invoicing
- Source: AllObjects.txt:2768801
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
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

### Codeunit 90.GetPurchLines

IF condition: QtyType = QtyType::Invoicing
- Source: AllObjects.txt:2777780
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SumPurchLinesTemp

IF condition: TotalPurchLine."VAT %" = 0
- Source: AllObjects.txt:2777805
- Table field references:
  - TotalPurchLine -> Table 39 (Purchase Line).VAT % [Field 25, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalPurchLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 98.GetCurrencyCode

CASE condition: CurrencyCode
- Source: AllObjects.txt:39582
- Assignment provenance: no tracked prior explicit assignment found.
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

### Codeunit 90.CreatePrepmtLines

IF condition: NOT FIND('+')
- Source: AllObjects.txt:2779272
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2779277
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: AllObjects.txt:2779286
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:2779287
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: AllObjects.txt:2779312
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C…
    - Unresolved incoming values: PrePmtTestRun
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched
    - Unresolved incoming values: PrePmtTestRun
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt Amt to Deduct" <> 0
- Source: AllObjects.txt:2779318
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: AllObjects.txt:2779319
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Compress Prepayment"
- Source: AllObjects.txt:2779327
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Compress Prepayment [Field 136, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - Incoming path 2: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempLineFound
- Source: AllObjects.txt:2779333
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 2779331)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 2779331)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 2779331)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtPurchLine."Prepayment %"
- Source: AllObjects.txt:2779342
- Table field references:
  - TempPrepmtPurchLine -> Table 39 (Purchase Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = True
    - Unresolved incoming values: TempPrepmtPurchLine."Prepayment %"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompleteFunctionality
- Source: AllObjects.txt:2779351
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 2: CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - Incoming path 3: CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True -> IF (TempLineFound) = False
    - Unresolved incoming values: CompleteFunctionality
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempExtTextLine.FIND('-')
- Source: AllObjects.txt:2779378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.MergePurchLines

IF condition: FIND('-')
- Source: AllObjects.txt:2779707
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2779716
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SumPurchLines2

IF condition: OldPurchLine.FINDSET
- Source: AllObjects.txt:2777828
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldPurchLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: AllObjects.txt:2777832
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2777839
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLineQty <> 0
- Source: AllObjects.txt:2777847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General)
    - Unresolved incoming values: PurchLineQty
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing)
    - Unresolved incoming values: PurchLineQty
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchLineQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PurchLine.Amount <> 0) AND NOT RoundingLineInserted
- Source: AllObjects.txt:2777848
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True
    - Unresolved incoming values: PurchLine.Amount, RoundingLineInserted
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalPurchLine.Amount = 0
- Source: AllObjects.txt:2777849
- Table field references:
  - TotalPurchLine -> Table 39 (Purchase Line).Amount [Field 29, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True
    - Unresolved incoming values: TotalPurchLine.Amount
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalPurchLine."VAT %" <> PurchLine."VAT %"
- Source: AllObjects.txt:2777852
- Table field references:
  - TotalPurchLine.VAT % VAT %: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = False
    - Unresolved incoming values: TotalPurchLine."VAT %", PurchLine."VAT %"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertPurchLine
- Source: AllObjects.txt:2777857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - Incoming path 3: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True
    - Unresolved incoming values: InsertPurchLine
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: AllObjects.txt:2777861
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (OldPurchLine.FINDSET) = True -> CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True
    - Unresolved incoming values: RoundingLineInserted
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLineRetrieved AND PurchSetup."Invoice Rounding"
- Source: AllObjects.txt:2777866
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 2777865)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 2: CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 2777865)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 2777865)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 19 | 0 |
| Table 112 — Sales Invoice Header | READ | 9 | 1 |
| Table 113 — Sales Invoice Line | READ | 10 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 5 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 10 | 1 |
| Table 121 — Purch. Rcpt. Line | READ | 15 | 0 |
| Table 122 — Purch. Inv. Header | READ | 6 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 14 — Location | READ | 3 | 1 |
| Table 15 — G/L Account | READ | 4 | 0 |
| Table 156 — Resource | READ | 1 | 1 |
| Table 167 — Job | READ | 1 | 0 |
| Table 169 — Job Ledger Entry | READ | 1 | 0 |
| Table 17 — G/L Entry | READ | 18 | 1 |
| Table 18 — Customer | READ | 8 | 0 |
| Table 19 — Cust. Invoice Disc. | READ | 2 | 0 |
| Table 203 — Res. Ledger Entry | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 4 | 0 |
| Table 222 — Ship-to Address | READ | 2 | 0 |
| Table 23 — Vendor | READ | 7 | 0 |
| Table 230 — Source Code | READ | 2 | 0 |
| Table 24 — Vendor Invoice Disc. | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 4 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 11 | 0 |
| Table 252 — General Posting Setup | READ | 4 | 0 |
| Table 262 — Intrastat Jnl. Batch | READ | 4 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 2 | 0 |
| Table 27 — Item | READ | 12 | 1 |
| Table 308 — No. Series | READ | 2 | 1 |
| Table 309 — No. Series Line | READ | 8 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 9 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 6 | 0 |
| Table 313 — Inventory Setup | READ | 4 | 0 |
| Table 32 — Item Ledger Entry | READ | 33 | 1 |
| Table 320 — Tax Jurisdiction | READ | 6 | 0 |
| Table 325 — VAT Posting Setup | READ | 10 | 0 |
| Table 336 — Tracking Specification | READ | 5 | 0 |
| Table 337 — Reservation Entry | READ | 26 | 0 |
| Table 339 — Item Application Entry | READ | 6 | 0 |
| Table 36 — Sales Header | READ | 37 | 1 |
| Table 363 — Analysis View | READ | 2 | 0 |
| Table 365 — Analysis View Entry | READ | 1 | 0 |
| Table 366 — Analysis View Budget Entry | READ | 1 | 0 |
| Table 37 — Sales Line | READ | 230 | 1 |
| Table 38 — Purchase Header | READ | 17 | 0 |
| Table 39 — Purchase Line | READ | 173 | 1 |
| Table 4 — Currency | READ | 4 | 0 |
| Table 409 — SMTP Mail Setup | READ | 1 | 1 |
| Table 410 — IC G/L Account | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 6 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 9 | 0 |
| Table 43 — Purch. Comment Line | READ | 11 | 0 |
| Table 436 — IC Inbox Purchase Header | READ | 6 | 0 |
| Table 44 — Sales Comment Line | READ | 11 | 0 |
| Table 454 — Approval Entry | READ | 10 | 0 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50003 — Proforma Inv. Header | READ | 2 | 1 |
| Table 50004 — Proforma Inv. Line | READ | 4 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | READ | 4 | 1 |
| Table 5092 — Opportunity | READ | 5 | 0 |
| Table 5093 — Opportunity Entry | READ | 4 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 3 | 0 |
| Table 5601 — FA Ledger Entry | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 2 | 0 |
| Table 5625 — Maintenance Ledger Entry | READ | 1 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 2 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 10 | 0 |
| Table 5769 — Warehouse Setup | READ | 2 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 1 |
| Table 5802 — Value Entry | READ | 10 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 27 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 27 | 0 |
| Table 5941 — Service Item Component | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6507 — Item Entry Relation | READ | 4 | 0 |
| Table 6651 — Return Shipment Line | READ | 12 | 0 |
| Table 6661 — Return Receipt Line | READ | 14 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 40 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 5 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 28 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 7 | 1 |
| Table 93 — Vendor Posting Group | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 5 | 1 |
| Table 110 — Sales Shipment Header | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 3 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 167 — Job | REF | 2 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 18 | 0 |
| Table 38 — Purchase Header | REF | 2 | 0 |
| Table 39 — Purchase Line | REF | 19 | 0 |
| Table 5071 — Campaign | REF | 2 | 0 |
| Table 5714 — Responsibility Center | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 2 | 0 |
| Table 99000754 — Work Center | REF | 1 | 0 |
| Table 1222 — Posting Exch. Def | RELATION | 1 | 0 |
| Table 232 — Gen. Journal Batch | RELATION | 1 | 1 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 14 | 0 |
| Table 349 — Dimension Value | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 80 — Gen. Journal Template | RELATION | 1 | 1 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 1 | 0 |
| Table 39 — Purchase Line | SOURCE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 8 | 0 |
| Table 111 — Sales Shipment Line | VAR | 16 | 0 |
| Table 112 — Sales Invoice Header | VAR | 11 | 0 |
| Table 113 — Sales Invoice Line | VAR | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 8 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 4 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 9 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 7 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 6 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 130 — Incoming Document | VAR | 2 | 0 |
| Table 14 — Location | VAR | 3 | 0 |
| Table 15 — G/L Account | VAR | 4 | 0 |
| Table 156 — Resource | VAR | 1 | 1 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 5 | 0 |
| Table 18 — Customer | VAR | 5 | 0 |
| Table 19 — Cust. Invoice Disc. | VAR | 1 | 0 |
| Table 203 — Res. Ledger Entry | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 5 | 0 |
| Table 222 — Ship-to Address | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 4 | 0 |
| Table 230 — Source Code | VAR | 2 | 0 |
| Table 24 — Vendor Invoice Disc. | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 3 | 0 |
| Table 252 — General Posting Setup | VAR | 2 | 0 |
| Table 262 — Intrastat Jnl. Batch | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 1 | 0 |
| Table 27 — Item | VAR | 6 | 0 |
| Table 308 — No. Series | VAR | 1 | 1 |
| Table 309 — No. Series Line | VAR | 2 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 6 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 4 | 0 |
| Table 313 — Inventory Setup | VAR | 4 | 0 |
| Table 32 — Item Ledger Entry | VAR | 11 | 0 |
| Table 320 — Tax Jurisdiction | VAR | 1 | 0 |
| Table 325 — VAT Posting Setup | VAR | 5 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 16 | 0 |
| Table 337 — Reservation Entry | VAR | 7 | 0 |
| Table 339 — Item Application Entry | VAR | 2 | 0 |
| Table 348 — Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 51 | 0 |
| Table 363 — Analysis View | VAR | 1 | 0 |
| Table 365 — Analysis View Entry | VAR | 1 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 133 | 0 |
| Table 38 — Purchase Header | VAR | 28 | 0 |
| Table 39 — Purchase Line | VAR | 108 | 0 |
| Table 4 — Currency | VAR | 3 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 1 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 4 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 2 | 0 |
| Table 43 — Purch. Comment Line | VAR | 5 | 0 |
| Table 436 — IC Inbox Purchase Header | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 6 | 0 |
| Table 454 — Approval Entry | VAR | 2 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 2 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50003 — Proforma Inv. Header | VAR | 3 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 3 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 50049 — Handheld Login | VAR | 1 | 1 |
| Table 5092 — Opportunity | VAR | 1 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 0 |
| Table 5601 — FA Ledger Entry | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 2 | 0 |
| Table 5625 — Maintenance Ledger Entry | VAR | 1 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 2 | 0 |
| Table 5765 — Warehouse Request | VAR | 2 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 1 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 7 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 7 | 0 |
| Table 5814 — Inventory Period | VAR | 1 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 6507 — Item Entry Relation | VAR | 9 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6650 — Return Shipment Header | VAR | 4 | 0 |
| Table 6651 — Return Shipment Line | VAR | 4 | 0 |
| Table 6660 — Return Receipt Header | VAR | 3 | 0 |
| Table 6661 — Return Receipt Line | VAR | 5 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 3 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 5 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 2 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 2 | 0 |
| Table 780 — Certificate of Supply | VAR | 3 | 0 |
| Table 81 — Gen. Journal Line | VAR | 7 | 0 |
| Table 83 — Item Journal Line | VAR | 15 | 0 |
| Table 900 — Assembly Header | VAR | 7 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 2 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 3 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 93 — Vendor Posting Group | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 3 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 4 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 7 | 0 |
| Table 113 — Sales Invoice Line | WRITE | 7 | 0 |
| Table 114 — Sales Cr.Memo Header | WRITE | 7 | 0 |
| Table 115 — Sales Cr.Memo Line | WRITE | 7 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 3 | 0 |
| Table 122 — Purch. Inv. Header | WRITE | 4 | 0 |
| Table 123 — Purch. Inv. Line | WRITE | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | WRITE | 4 | 0 |
| Table 125 — Purch. Cr. Memo Line | WRITE | 3 | 0 |
| Table 17 — G/L Entry | WRITE | 1 | 1 |
| Table 263 — Intrastat Jnl. Line | WRITE | 1 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 336 — Tracking Specification | WRITE | 4 | 0 |
| Table 337 — Reservation Entry | WRITE | 1 | 0 |
| Table 36 — Sales Header | WRITE | 8 | 1 |
| Table 363 — Analysis View | WRITE | 2 | 0 |
| Table 365 — Analysis View Entry | WRITE | 1 | 0 |
| Table 366 — Analysis View Budget Entry | WRITE | 1 | 0 |
| Table 37 — Sales Line | WRITE | 21 | 1 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 18 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 2 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 3 | 0 |
| Table 44 — Sales Comment Line | WRITE | 4 | 0 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 50049 — Handheld Login | WRITE | 1 | 1 |
| Table 5092 — Opportunity | WRITE | 1 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 1 | 0 |
| Table 5765 — Warehouse Request | WRITE | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 4 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 4 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 6 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 2 | 0 |
| Table 6650 — Return Shipment Header | WRITE | 2 | 0 |
| Table 6651 — Return Shipment Line | WRITE | 3 | 0 |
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
| Codeunit 57.PurchaseUpdateTotals | CHANGED | Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding | MODIFIED_STANDARD |
| Codeunit 57.PurchaseUpdateTotals | CHANGED | Codeunit 57.PurchaseCheckNumberOfLinesLimit | MODIFIED_STANDARD |
| Codeunit 57.PurchaseUpdateTotalsControls | MODIFIED_STANDARD | Codeunit 57.PurchaseUpdateTotals | CHANGED |
| Codeunit 57.PurchaseUpdateTotalsControls | MODIFIED_STANDARD | Codeunit 66.InvoiceDiscIsAllowed | STANDARD_UNCHANGED |
| Codeunit 57.PurchaseUpdateTotalsControls | MODIFIED_STANDARD | Codeunit 66.ShouldRedistributeInvoiceDiscountAmount | STANDARD_UNCHANGED |
| Codeunit 57.SalesUpdateTotals | CHANGED | Codeunit 57.SalesCalculateTotalsWithInvoiceRounding | MODIFIED_STANDARD |
| Codeunit 57.SalesUpdateTotals | CHANGED | Codeunit 57.SalesCheckNumberOfLinesLimit | MODIFIED_STANDARD |
| Codeunit 57.SalesUpdateTotalsControls | MODIFIED_STANDARD | Codeunit 57.SalesUpdateTotals | CHANGED |
| Codeunit 80.GetSalesLines | MODIFIED_STANDARD | Codeunit 80.CreatePrepaymentLines | CHANGED |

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

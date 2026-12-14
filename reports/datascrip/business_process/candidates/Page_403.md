# NAV Business Process: Page 403

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 403`
- Maximum call depth: `5`
- Procedures discovered: `119`
- CALL edges: `197`
- Procedures with condition analysis: `119`
- Table metadata loaded: `208`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 119 |
| Call edges | 197 |
| Tables referenced | 199 |
| Unresolved call targets | 0 |
| Table usage DELETE | 7 |
| Table usage DELETEALL | 29 |
| Table usage INSERT | 72 |
| Table usage MODIFY | 53 |
| Table usage MODIFYALL | 1 |
| Table usage READ | 1262 |
| Table usage REF | 146 |
| Table usage RELATION | 159 |
| Table usage SOURCE | 5 |
| Table usage VALIDATE | 18 |
| Table usage VAR | 1006 |
| Table usage WRITE | 162 |
| Source effect commit | 2 |
| Source effect error | 15 |
| Source effect exit | 82 |
| Source effect record_calculation | 4 |
| Source effect record_filter | 76 |
| Source effect record_lookup | 51 |
| Source effect record_validation | 33 |
| Source effect record_write | 67 |

## 3. Procedure call paths

### Page 403.CheckAllowInvDisc

- Depth: 0
- Call path: Page 403.CheckAllowInvDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT AllowInvDisc) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page403.txt:755-757` — `ERROR(
          Text005,
          VendInvDisc.TABLECAPTION,FIELDCAPTION("Invoice Disc. Code"),"Invoice Disc. Code");`

---

### Page 403.GetCaptionClass

- Depth: 0
- Call path: Page 403.GetCaptionClass
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Prices Including VAT" XOR ReverseCaption) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page403.txt:725` — `EXIT('2,1,' + FieldCaption);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page403.txt:727` — `EXIT('2,0,' + FieldCaption);`

---

### Page 403.GetVATSpecification

- Depth: 0
- Call path: Page 403.GetVATSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 403.Pct

- Depth: 0
- Call path: Page 403.Pct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Denominator = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page403.txt:763` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page403.txt:764` — `EXIT(ROUND(Numerator / Denominator * 10000,1));`

---

### Page 403.RefreshOnAfterGetRecord

- Depth: 0
- Call path: Page 403.RefreshOnAfterGetRecord
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (PrevNo = "No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page403.txt:476` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page403.txt:486-487` — `FOR i := 1 TO 3 DO BEGIN
        TempPurchLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page403.txt:513` — `TempPurchLine.DELETEALL;`
- **record_calculation** — IF (Vend.GET("Pay-to Vendor No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page403.txt:529` — `Vend.CALCFIELDS("Balance (LCY)")`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page403.txt:533` — `TempVATAmountLine1.MODIFYALL(Modified,FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page403.txt:534` — `TempVATAmountLine2.MODIFYALL(Modified,FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page403.txt:535` — `TempVATAmountLine3.MODIFYALL(Modified,FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page403.txt:536` — `TempVATAmountLine4.MODIFYALL(Modified,FALSE);`

---

### Page 403.UpdateHeaderInfo

- Depth: 0
- Call path: Page 403.UpdateHeaderInfo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 403.UpdateInvDiscAmount

- Depth: 0
- Call path: Page 403.UpdateInvDiscAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (NOT (ModifiedIndexNo IN [1,2])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page403.txt:620` — `EXIT;`
- **error** — IF (InvoicedLineExists) THEN → IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page403.txt:624` — `ERROR('');`
- **error** — IF (InvDiscBaseAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page403.txt:632` — `ERROR(Text003,TempVATAmountLine2.FIELDCAPTION("Inv. Disc. Base Amount"));`
- **error** — IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page403.txt:635-638` — `ERROR(
          Text004,
          TotalPurchLine[ModifiedIndexNo].FIELDCAPTION("Inv. Discount Amount"),
          TempVATAmountLine2.FIELDCAPTION("Inv. Disc. Base Amount"));`

---

### Page 403.UpdatePrepmtAmount

- Depth: 0
- Call path: Page 403.UpdatePrepmtAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 403.UpdateTotalAmount

- Depth: 0
- Call path: Page 403.UpdateTotalAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 403.UpdateVATOnPurchLines

- Depth: 0
- Call path: Page 403.UpdateVATOnPurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 403.VATLinesDrillDown

- Depth: 0
- Call path: Page 403.VATLinesDrillDown
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 403.VendInvDiscRecExists

- Depth: 0
- Call path: Page 403.VendInvDiscRecExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 24 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page403.txt:746` — `VendInvDisc.SETRANGE(Code,InvDiscCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page403.txt:747` — `EXIT(VendInvDisc.FINDFIRST);`

---

### Codeunit 444.GetPurchLines

- Depth: 1
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 1 |
| Table 312 | READ | 1 |
| Table 39 | READ | 4 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (FromPurchLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:959` — `ToPurchLine.INSERT;`
- **record_lookup** — IF (FromPurchLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:962` — `PurchSetup.GET;`
- **record_calculation** — IF (FromPurchLine.FIND('-')) THEN → IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:966` — `ToPurchLine.CALCSUMS("Prepmt. Amt. Incl. VAT");`
- **record_lookup** — IF (FromPurchLine.FIND('-')) THEN → IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:968` — `ToPurchLine.FINDLAST;`

---

### Codeunit 444.SumPrepmt

- Depth: 1
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 461 | READ | 2 |

---

### Codeunit 444.UpdatePrepmtAmountOnPurchLines

- Depth: 1
- Call path: Page 403.UpdatePrepmtAmount → Codeunit 444.UpdatePrepmtAmountOnPurchLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1359` — `ERROR(Text017,FIELDCAPTION("Prepayment %"));`
- **error** — IF (TotalLineAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1361` — `ERROR(Text013,NewTotalPrepmtAmount);`
- **error** — IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1363` — `ERROR(Text016,TotalPrepmtAmtInv,TotalLineAmount);`

---

### Codeunit 90.GetPurchLines

- Depth: 1
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.SumPurchLinesTemp

- Depth: 1
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.SumPurchLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 9401.GetTempVATAmountLine

- Depth: 1
- Call path: Page 403.GetVATSpecification → Page 9401.GetTempVATAmountLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | DELETEALL | 1 |
| Table 290 | INSERT | 1 |
| Table 290 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page9401.txt:180` — `NewVATAmountLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page9401.txt:184` — `NewVATAmountLine.INSERT;`

---

### Page 9401.InitGlobals

- Depth: 1
- Call path: Page 403.VATLinesDrillDown → Page 9401.InitGlobals
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page9401.txt:201` — `Currency.GET(CurrencyCode);`

---

### Page 9401.SetTempVATAmountLine

- Depth: 1
- Call path: Page 403.UpdateInvDiscAmount → Page 9401.SetTempVATAmountLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | READ | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page9401.txt:170` — `TempVATAmountLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page9401.txt:174` — `TempVATAmountLine.INSERT;`

---

### Table 290.GetTotalAmountInclVAT

- Depth: 1
- Call path: Page 403.UpdateHeaderInfo → Table 290.GetTotalAmountInclVAT
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table290.txt:251` — `EXIT("Amount Including VAT");`

---

### Table 290.GetTotalInvDiscAmount

- Depth: 1
- Call path: Page 403.UpdateHeaderInfo → Table 290.GetTotalInvDiscAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table290.txt:218` — `EXIT("Invoice Discount Amount");`

---

### Table 290.GetTotalVATAmount

- Depth: 1
- Call path: Page 403.UpdateHeaderInfo → Table 290.GetTotalVATAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table290.txt:212` — `EXIT("VAT Amount");`

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 1
- Call path: Page 403.UpdateHeaderInfo → Table 330.ExchangeAmtFCYToLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:184` — `EXIT(Amount);`
- **exit** — IF ("Relational Currency Code" = '') ELSE → CASE (FixExchangeRateAmt) = "Fix Exchange Rate Amount"::Both → CASE ("Fix Exchange Rate Amount") = "Fix Exchange Rate Amount"::Both (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:238` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:245` — `EXIT(Amount);`

---

### Table 39.CalcVATAmountLines

- Depth: 1
- Call path: Page 403.RefreshOnAfterGetRecord → Table 39.CalcVATAmountLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | DELETEALL | 1 |
| Table 290 | INSERT | 1 |
| Table 290 | MODIFY | 4 |
| Table 290 | READ | 2 |
| Table 4 | READ | 1 |
| Table 290 | WRITE | 6 |

**Source-level effects by branch**

- **record_lookup** — IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3916` — `Currency.GET(PurchHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3918` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NOT VATAmountLine.GET(
                   "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3943` — `VATAmountLine.INSERT;`
- **record_write** — CASE (QtyType) = QtyType::General (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3958` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Invoicing (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4004` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Shipping (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4028` — `VATAmountLine.MODIFY;`
- **record_write** — IF (RoundingLineInserted AND (TotalVATAmount <> 0)) THEN → IF (VATAmountLine.GET(PurchLine."VAT Identifier",PurchLine."VAT Calculation Type",
             PurchLine."Tax Group Code",PurchLine."Use Tax",PurchLine."Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4164` — `VATAmountLine.MODIFY;`

---

### Table 39.UpdateVATOnLines

- Depth: 1
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines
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
  - Evidence: `Table39.txt:3761` — `EXIT;`
- **record_lookup** — IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3765` — `Currency.GET(PurchHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3767` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3774-3776` — `REPEAT
            IF NOT ZeroAmountLine(QtyType) THEN BEGIN
              VATAmountLine.GET("VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0);`
- **record_write** — IF (VATAmountLine.Modified) THEN → IF (NOT TempVATAmountLineRemainder.GET(
                     "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3783` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — IF (VATAmountLine.Modified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3897` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 398.CalculateTax

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Table 39.CalcVATAmountLines → Codeunit 398.CalculateTax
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

### Codeunit 398.ReverseCalculateTax

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Table 39.CalcVATAmountLines → Codeunit 398.ReverseCalculateTax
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
  - Evidence: `Codeunit398.txt:140` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:149` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:150` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:164` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:165` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:167` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:169` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:171` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:173` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:174` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:266` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit398.txt:286-289` — `ERROR(
            Text000,
            TaxAreaLine.FIELDCAPTION("Calculation Order"),TaxArea.TABLECAPTION,TaxAreaLine."Tax Area",
            TaxDetail.FIELDCAPTION("Calculate Tax on Tax"),CalculationOrderViolation);`

---

### Codeunit 444.ApplyFilter

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.BuildInvLineBuffer

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt → Codeunit 444.BuildInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |
| Table 39 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:998-999` — `WITH PurchHeader DO BEGIN
        TempPrepmtInvLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1000` — `TempPrepmtInvLineBuf.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1001` — `PurchSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1003` — `PurchLine.SETRANGE("System-Created Entry",FALSE);`

---

### Codeunit 444.CalcVATAmountLines

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.CalcVATAmountLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | DELETEALL | 1 |
| Table 290 | INSERT | 1 |
| Table 290 | MODIFY | 1 |
| Table 290 | READ | 1 |
| Table 290 | WRITE | 3 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:766` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NewAmount <> 0) THEN → IF (NOT VATAmountLine.GET(
                   "Prepayment VAT Identifier",
                   "Prepmt. VAT Calc. Type","Prepayment Tax Group Code",
                   FALSE,NewAmount >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:793` — `VATAmountLine.INSERT;`
- **record_write** — IF (NewAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:801` — `VATAmountLine.MODIFY;`

---

### Codeunit 444.InitInvoiceRoundingLine

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.InitInvoiceRoundingLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1114` — `Currency.TESTFIELD("Invoice Rounding Precision");`
- **exit** — IF (InvoiceRoundingAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1125` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1146` — `EXIT(TRUE);`

---

### Codeunit 444.RoundAmounts

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt → Codeunit 444.RoundAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.UpdateVATOnLines

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.UpdateVATOnLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PrepmtAmt <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:666-671` — `VATAmountLine.GET(
                "Prepayment VAT Identifier",
                "Prepmt. VAT Calc. Type",
                "Prepayment Tax Group Code",
                FALSE,
                PrepmtAmt >= 0);`
- **record_write** — IF (PrepmtAmt <> 0) THEN → IF (VATAmountLine.Modified) THEN → IF (NOT TempVATAmountLineRemainder.GET(
                     "Prepayment VAT Identifier",
                     "Prepmt. VAT Calc. Type",
                     "Prepayment Tax Group Code",
                     FALSE,
                     PrepmtAmt >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:682` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — IF (PrepmtAmt <> 0) THEN → IF (VATAmountLine.Modified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:749` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 90.CreatePrepmtLines

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 2 |
| Table 39 | MODIFY | 1 |
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 39 | READ | 4 |
| Table 123 | REF | 1 |
| Table 39 | VALIDATE | 7 |
| Table 39 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5257` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5306` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5307` — `GenPostingSetup.TESTFIELD("Purch. Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5309` — `GLAcc.GET(GenPostingSetup."Purch. Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5312` — `TempPrepmtPurchLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5313` — `TempPrepmtPurchLine.SETRANGE("Job No.","Job No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5314` — `TempPrepmtPurchLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5315` — `TempLineFound := TempPrepmtPurchLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5322-5323` — `TempPrepmtPurchLine.VALIDATE(
                  "Direct Unit Cost",TempPrepmtPurchLine."Direct Unit Cost" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5324` — `TempPrepmtPurchLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5328` — `TempPrepmtPurchLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5336` — `TempPrepmtPurchLine.VALIDATE(Type,TempPrepmtPurchLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5339` — `TempPrepmtPurchLine.VALIDATE("No.",GenPostingSetup."Purch. Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5340` — `TempPrepmtPurchLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5344` — `TempPrepmtPurchLine.VALIDATE("Direct Unit Cost","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5345` — `TempPrepmtPurchLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5357` — `TempPrepmtPurchLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5370` — `TempPrepmtPurchLine.INSERT;`

---

### Codeunit 90.MergePurchLines

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.MergePurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 2 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5694` — `MergedPurchLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5703` — `MergedPurchLine.INSERT;`

---

### Codeunit 90.SumPurchLines2

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 1 |
| Table 312 | READ | 1 |
| Table 39 | READ | 4 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3803` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3807` — `PurchSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3809` — `OldPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3810` — `OldPurchLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertPurchLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3843` — `NewPurchLine.INSERT;`

---

### Table 330.FindCurrency

- Depth: 2
- Call path: Page 403.UpdateHeaderInfo → Table 330.ExchangeAmtFCYToLCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.CalcInvDiscToInvoice

- Depth: 2
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.CalcInvDiscToInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.GetAbsMin

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Table 39.CalcVATAmountLines → Table 39.GetAbsMin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ABS(QtyHandled) < ABS(QtyToHandle)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4433` — `EXIT(QtyHandled);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4435` — `EXIT(QtyToHandle);`

---

### Table 39.GetLineAmountToHandle

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Table 39.CalcVATAmountLines → Table 39.GetLineAmountToHandle
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Line Discount %" = 100) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4525` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4530` — `EXIT(LineAmount - LineDiscAmount);`

---

### Table 39.GetVPGInvRoundAcc

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Table 39.CalcVATAmountLines → Table 39.GetVPGInvRoundAcc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 23 | READ | 1 |
| Table 93 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PurchSetup."Invoice Rounding") THEN → IF (Vendor.GET(PurchHeader."Pay-to Vendor No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4779` — `VendorPostingGroup.GET(Vendor."Vendor Posting Group");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4781` — `EXIT(VendorPostingGroup."Invoice Rounding Account");`

---

### Table 39.InitOutstanding

- Depth: 2
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.InitOutstanding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.SetUpdateFromVAT

- Depth: 2
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.SetUpdateFromVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.UpdateItemChargeAssgnt

- Depth: 2
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateItemChargeAssgnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5805 | MODIFY | 1 |
| Table 5805 | READ | 12 |
| Table 5805 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3540` — `ERROR(Text032,FIELDCAPTION("Quantity Invoiced"),FIELDCAPTION("Qty. Assigned"),FIELDCAPTION("Qty. to Assign"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3542` — `ItemChargeAssgntPurch.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3543` — `ItemChargeAssgntPurch.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3544` — `ItemChargeAssgntPurch.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3545` — `ItemChargeAssgntPurch.SETRANGE("Document Line No.","Line No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3546` — `ItemChargeAssgntPurch.CALCSUMS("Qty. to Assign");`
- **record_filter** — IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3549` — `ItemChargeAssgntPurch.SETFILTER("Qty. Assigned",'<>0');`
- **error** — IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) THEN → IF (ItemChargeAssgntPurch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3551-3552` — `ERROR(Text022,
            FIELDCAPTION("Unit Cost"));`
- **record_filter** — IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3553` — `ItemChargeAssgntPurch.SETRANGE("Qty. Assigned");`
- **record_filter** — IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3557` — `ItemChargeAssgntPurch.SETFILTER("Qty. Assigned",'<>0');`
- **error** — IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) THEN → IF (ItemChargeAssgntPurch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3559-3560` — `ERROR(Text022,
            FIELDCAPTION(Quantity));`
- **record_filter** — IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3561` — `ItemChargeAssgntPurch.SETRANGE("Qty. Assigned");`
- **record_write** — IF (ItemChargeAssgntPurch.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3586` — `ItemChargeAssgntPurch.MODIFY;`

---

### Table 39.UpdateUnitCost

- Depth: 2
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — IF (PurchHeader."Currency Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2991` — `PurchHeader.TESTFIELD("Currency Factor");`
- **record_validation** — IF (PurchHeader."Currency Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3011` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`
- **record_validation** — IF (JobTaskIsSet AND NOT UpdateFromVAT AND NOT "Prepayment Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3018` — `JobJnlLine.VALIDATE("Unit Cost (LCY)","Unit Cost (LCY)");`

---

### Table 39.ZeroAmountLine

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Table 39.CalcVATAmountLines → Table 39.ZeroAmountLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF (Type = Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4732` — `EXIT(TRUE);`
- **exit** — IF (Quantity = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4734` — `EXIT(TRUE);`
- **exit** — IF ("Direct Unit Cost" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4736` — `EXIT(TRUE);`
- **exit** — IF (QtyType = QtyType::Invoicing) THEN → IF ("Qty. to Invoice" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4739` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4740` — `EXIT(FALSE);`

---

### Table 4.Initialize

- Depth: 2
- Call path: Page 403.UpdatePrepmtAmount → Codeunit 444.UpdatePrepmtAmountOnPurchLines → Table 4.Initialize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.InitRoundingPrecision

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Table 39.CalcVATAmountLines → Table 4.InitRoundingPrecision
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

### Table 4.VATRoundingDirection

- Depth: 2
- Call path: Page 403.RefreshOnAfterGetRecord → Table 39.CalcVATAmountLines → Table 4.VATRoundingDirection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Nearest (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:353` — `EXIT('=');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Up (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:355` — `EXIT('>');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Down (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:357` — `EXIT('<');`

---

### Codeunit 378.PrepmtGetAnyExtText

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 378.PrepmtGetAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 280 | DELETEALL | 1 |
| Table 280 | INSERT | 1 |
| Table 15 | READ | 1 |
| Table 279 | READ | 6 |
| Table 113 | REF | 1 |
| Table 115 | REF | 1 |
| Table 123 | REF | 1 |
| Table 125 | REF | 1 |
| Table 280 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:202` — `ExtTextLine.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:204` — `GLAcc.GET(GLAccNo);`
- **exit** — IF (NOT GLAcc."Automatic Ext. Texts") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:206` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:208` — `ExtTextHeader.SETRANGE("Table Name",ExtTextHeader."Table Name"::"G/L Account");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:209` — `ExtTextHeader.SETRANGE("No.",GLAccNo);`
- **record_filter** — CASE (TabNo) = DATABASE::"Sales Invoice Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:212` — `ExtTextHeader.SETRANGE("Prepmt. Sales Invoice",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Sales Cr.Memo Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:214` — `ExtTextHeader.SETRANGE("Prepmt. Sales Credit Memo",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Purch. Inv. Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:216` — `ExtTextHeader.SETRANGE("Prepmt. Purchase Invoice",TRUE);`
- **record_filter** — CASE (TabNo) = DATABASE::"Purch. Cr. Memo Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:218` — `ExtTextHeader.SETRANGE("Prepmt. Purchase Credit Memo",TRUE);`
- **record_lookup** — IF (ReadLines(ExtTextHeader,DocumentDate,LanguageCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:221` — `TmpExtTextLine.FIND('-');`
- **record_write** — IF (ReadLines(ExtTextHeader,DocumentDate,LanguageCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:224` — `ExtTextLine.INSERT;`

---

### Codeunit 444.AmountToLCY

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt → Codeunit 444.RoundAmounts → Codeunit 444.AmountToLCY
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:474-478` — `WITH PurchHeader DO
        EXIT(
          ROUND(
            CurrExchRate.ExchangeAmtFCYToLCY("Posting Date","Currency Code",TotalAmt,"Currency Factor")) -
          PrevTotalAmt);`

---

### Codeunit 444.FillInvLineBuffer

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt → Codeunit 444.BuildInvLineBuffer → Codeunit 444.FillInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.GetInvRoundingAccNo

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.InitInvoiceRoundingLine → Codeunit 444.GetInvRoundingAccNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 93 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:615` — `VendPostingGr.GET(VendorPostingGroup);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:616` — `VendPostingGr.TESTFIELD("Invoice Rounding Account");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:617` — `GLAcc.GET(VendPostingGr."Invoice Rounding Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:618` — `EXIT(VendPostingGr."Invoice Rounding Account");`

---

### Codeunit 444.InsertInvoiceRounding

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt → Codeunit 444.BuildInvLineBuffer → Codeunit 444.InsertInvoiceRounding
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1104` — `EXIT(TRUE);`

---

### Codeunit 444.Invoice

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.PrepmtAmount

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.CalcVATAmountLines → Codeunit 444.PrepmtAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1194-1197` — `WITH PurchLine DO
        CASE DocumentType OF
          DocumentType::Statistic:
            EXIT("Prepmt. Line Amount");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1198-1199` — `DocumentType::Invoice:
            EXIT("Prepmt. Line Amount" - "Prepmt. Amt. Inv.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1201` — `EXIT("Prepmt. Amt. Inv." - "Prepmt Amt Deducted");`

---

### Codeunit 444.PrepmtVATDiffAmount

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.CalcVATAmountLines → Codeunit 444.PrepmtVATDiffAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1419-1422` — `WITH PurchLine DO
        CASE DocumentType OF
          DocumentType::Statistic:
            EXIT("Prepayment VAT Difference");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1423-1424` — `DocumentType::Invoice:
            EXIT("Prepayment VAT Difference");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1426` — `EXIT("Prepmt VAT Diff. to Deduct");`

---

### Codeunit 90.DivideAmount

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.DivideAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3463` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3473-3475` — `TempVATAmountLine.GET(
            "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax",
            "Line Amount" >= 0);`
- **record_write** — IF (NOT TempVATAmountLineRemainder.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3481` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3567` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 90.DividePrepmtAmountLCY

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.DividePrepmtAmountLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.GetCurrency

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.GetCurrency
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
  - Evidence: `Codeunit90.txt:3455` — `Currency.GET("Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3456` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Codeunit 90.GetGLSetup

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.GetGLSetup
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
  - Evidence: `Codeunit90.txt:4678` — `GLSetup.GET;`

---

### Codeunit 90.InsertedPrepmtVATBaseToDeduct

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.InsertedPrepmtVATBaseToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5407` — `EXIT(PrepmtVATBaseToDeduct);`

---

### Codeunit 90.InvoiceRounding

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.InvoiceRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 93 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3682` — `Currency.TESTFIELD("Invoice Rounding Precision");`
- **record_lookup** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3692` — `VendPostingGr.GET(PurchHeader."Vendor Posting Group");`
- **record_validation** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:3693` — `VendPostingGr.TESTFIELD("Invoice Rounding Account");`

---

### Codeunit 90.MAX

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.MAX
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (number1 > number2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:6020` — `EXIT(number1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:6021` — `EXIT(number2);`

---

### Codeunit 90.RoundAmount

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.RoundAmount
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.TestGetRcptPPmtAmtToDeduct

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.TestGetRcptPPmtAmtToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | READ | 1 |
| Table 39 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5813` — `PurchLine2.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5814` — `PurchLine2.SETRANGE("Document No.",PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5815` — `PurchLine2.SETFILTER(Quantity,'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5816` — `PurchLine2.SETFILTER("Qty. to Invoice",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5817` — `PurchLine2.SETFILTER("Receipt No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5818` — `PurchLine2.SETFILTER("Prepmt Amt to Deduct",'<>0');`
- **exit** — IF (PurchLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5820` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5821` — `PurchLine2.SETRANGE("Prepmt Amt to Deduct");`
- **record_lookup** — IF (PurchLine2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5824-5826` — `REPEAT
          IF PurchRcptLine.GET(PurchLine2."Receipt No.",PurchLine2."Receipt Line No.") THEN BEGIN
            TempPurchLine3 := PurchLine2;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5827` — `TempPurchLine3.INSERT;`
- **record_write** — IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLine."Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5837` — `TempTotalPurchLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5842` — `TempTotalPurchLine.MODIFY;`
- **record_lookup** — IF (TempPurchLine3.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5847-5853` — `REPEAT
          IF TempPurchRcptLine.GET(TempPurchLine3."Receipt No.",TempPurchLine3."Receipt Line No.") THEN BEGIN
            IF PurchLine2.GET(TempPurchLine3."Document Type"::Order,TempPurchRcptLine."Order No.",TempPurchRcptLine."Order Line No.") THEN
              IF TempTotalPurchLine.GET(
                   TempPurchLine3."Document Type"::Order,TempPurchRcptLine."Order No.",TempPurchRcptLine."Order Line No.")
              THEN BEGIN
                MaxAmtToDeduct := PurchLine2."Prepmt. Amt. Inv." - PurchLine2."Prepmt Amt Deducted";`
- **error** — IF (TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5856` — `ERROR(STRSUBSTNO(Text050,PurchLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`
- **error** — IF ((TempTotalPurchLine."Qty. to Invoice" = PurchLine2.Quantity - PurchLine2."Quantity Invoiced") AND
                   (TempTotalPurchLine."Prepmt Amt to Deduct" <> MaxAmtToDeduct)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5861` — `ERROR(STRSUBSTNO(Text051,PurchLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`

---

### Table 39.CalcTotalAmtToAssign

- Depth: 3
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateItemChargeAssgnt → Table 39.CalcTotalAmtToAssign
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.CreateTempJobJnlLine

- Depth: 3
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.CreateTempJobJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4543` — `JobJnlLine.VALIDATE("Job No.","Job No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4544` — `JobJnlLine.VALIDATE("Job Task No.","Job Task No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4545` — `JobJnlLine.VALIDATE("Posting Date",PurchHeader."Posting Date");`
- **record_validation** — IF (Type = Type::"G/L Account") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4548` — `JobJnlLine.VALIDATE(Type,JobJnlLine.Type::"G/L Account")`
- **record_validation** — IF (Type = Type::"G/L Account") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4550` — `JobJnlLine.VALIDATE(Type,JobJnlLine.Type::Item);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4551` — `JobJnlLine.VALIDATE("No.","No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4552` — `JobJnlLine.VALIDATE(Quantity,Quantity);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4553` — `JobJnlLine.VALIDATE("Variant Code","Variant Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4554` — `JobJnlLine.VALIDATE("Unit of Measure Code","Unit of Measure Code");`
- **record_validation** — IF (NOT GetPrices) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4572` — `JobJnlLine.VALIDATE("Unit Price");`
- **record_validation** — IF (NOT GetPrices) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4574` — `JobJnlLine.VALIDATE("Unit Cost (LCY)","Unit Cost (LCY)");`

---

### Table 39.GetDate

- Depth: 3
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (PurchHeader."Posting Date" <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3357` — `EXIT(PurchHeader."Posting Date");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3358` — `EXIT(WORKDATE);`

---

### Table 39.GetGLSetup

- Depth: 3
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetGLSetup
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
  - Evidence: `Table39.txt:4322` — `GLSetup.GET;`

---

### Table 39.GetItem

- Depth: 3
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> "No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2939` — `Item.GET("No.");`

---

### Table 39.GetOverheadRateFCY

- Depth: 3
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetOverheadRateFCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4305-4307` — `EXIT(
        CurrExchRate.ExchangeAmtLCYToFCY(
          GetDate,"Currency Code","Overhead Rate" * QtyPerUOM,PurchHeader."Currency Factor"));`

---

### Table 39.GetPurchHeader

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Table 39.CalcVATAmountLines → Table 39.GetLineAmountToHandle → Table 39.GetPurchHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 38 | READ | 1 |
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2924` — `PurchHeader.GET("Document Type","Document No.");`
- **record_validation** — IF (("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")) THEN → IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2928` — `PurchHeader.TESTFIELD("Currency Factor");`
- **record_lookup** — IF (("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")) THEN → IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2929` — `Currency.GET(PurchHeader."Currency Code");`
- **record_validation** — IF (("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")) THEN → IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:2930` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Table 39.GetPurchSetup

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Table 39.CalcVATAmountLines → Table 39.GetVPGInvRoundAcc → Table 39.GetPurchSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 312 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT PurchSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4329` — `PurchSetup.GET;`

---

### Table 39.GetSKU

- Depth: 3
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetSKU
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((SKU."Location Code" = "Location Code") AND
         (SKU."Item No." = "No.") AND
         (SKU."Variant Code" = "Variant Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3465` — `EXIT(TRUE);`
- **exit** — IF (SKU.GET("Location Code","No.","Variant Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3467` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3469` — `EXIT(FALSE);`

---

### Table 39.InitOutstandingAmount

- Depth: 3
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.InitOutstanding → Table 39.InitOutstandingAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.JobTaskIsSet

- Depth: 3
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.JobTaskIsSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4535` — `EXIT(("Job No." <> '') AND ("Job Task No." <> '') AND (Type IN [Type::"G/L Account",Type::Item]));`

---

### Table 39.UpdateJobPrices

- Depth: 3
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.UpdateJobPrices
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("Receipt No." = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:4592` — `PurchRcptLine.GET("Receipt No.","Receipt Line No.");`

---

### Table 39.UpdateSalesCost

- Depth: 3
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.UpdateSalesCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 1 |
| Table 37 | READ | 2 |
| Table 37 | VALIDATE | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — CASE (TRUE) = "Sales Order Line No." <> 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3257-3260` — `SalesOrderLine.GET(
            SalesOrderLine."Document Type"::Order,
            "Sales Order No.",
            "Sales Order Line No.");`
- **exit** — CASE (TRUE) = "Special Order Sales Line No." <> 0 → IF (NOT
               SalesOrderLine.GET(
                 SalesOrderLine."Document Type"::Order,
                 "Special Order Sales No.",
                 "Special Order Sales Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3270` — `EXIT;`
- **exit** — CASE (TRUE) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3273` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3277` — `SalesOrderLine.VALIDATE("Unit Cost (LCY)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:3278` — `SalesOrderLine.MODIFY;`

---

### Table 4.InvoiceRoundingDirection

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.InitInvoiceRoundingLine → Table 4.InvoiceRoundingDirection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE ("Invoice Rounding Type") = "Invoice Rounding Type"::Nearest (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:365` — `EXIT('=');`
- **exit** — CASE ("Invoice Rounding Type") = "Invoice Rounding Type"::Up (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:367` — `EXIT('>');`
- **exit** — CASE ("Invoice Rounding Type") = "Invoice Rounding Type"::Down (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table4.txt:369` — `EXIT('<');`

---

### Table 461.IncrAmounts

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt → Codeunit 444.RoundAmounts → Table 461.IncrAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 461.InsertInvLineBuffer

- Depth: 3
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt → Codeunit 444.BuildInvLineBuffer → Table 461.InsertInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 378.ReadLines

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 378.PrepmtGetAnyExtText → Codeunit 378.ReadLines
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
  - Evidence: `Codeunit378.txt:444-445` — `ExtTextHeader.SETCURRENTKEY(
        "Table Name","No.","Language Code","All Language Codes","Starting Date","Ending Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:446` — `ExtTextHeader.SETRANGE("Starting Date",0D,DocDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:447` — `ExtTextHeader.SETFILTER("Ending Date",'%1..|%2',DocDate,0D);`
- **record_filter** — IF (LanguageCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:449` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:451` — `EXIT;`
- **record_filter** — IF (LanguageCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:453` — `ExtTextHeader.SETRANGE("Language Code",LanguageCode);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:455` — `ExtTextHeader.SETRANGE("All Language Codes",TRUE);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:456` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:458` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:462` — `ExtTextLine.SETRANGE("Table Name",ExtTextHeader."Table Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:463` — `ExtTextLine.SETRANGE("No.",ExtTextHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:464` — `ExtTextLine.SETRANGE("Language Code",ExtTextHeader."Language Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:465` — `ExtTextLine.SETRANGE("Text No.",ExtTextHeader."Text No.");`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:467` — `TmpExtTextLine.DELETEALL;`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:470` — `TmpExtTextLine.INSERT;`
- **exit** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:472` — `EXIT(TRUE);`

---

### Codeunit 444.Code

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 461 | DELETEALL | 1 |
| Table 461 | MODIFY | 1 |
| Table 23 | READ | 2 |
| Table 242 | READ | 1 |
| Table 25 | READ | 2 |
| Table 312 | READ | 1 |
| Table 325 | READ | 1 |
| Table 461 | READ | 8 |
| Table 98 | READ | 1 |
| Table 122 | REF | 1 |
| Table 123 | REF | 1 |
| Table 124 | REF | 1 |
| Table 125 | REF | 1 |
| Table 461 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:98` — `GLSetup.GET;`
- **error** — IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:109` — `ERROR(Text001);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:112` — `Vend.GET("Buy-from Vendor No.");`
- **record_lookup** — IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:115` — `Vend.GET("Pay-to Vendor No.");`
- **commit** — CASE (DocumentType) = DocumentType::Invoice → IF ("Prepayment No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:130` — `COMMIT;`
- **commit** — CASE (DocumentType) = DocumentType::"Credit Memo" → IF ("Prepmt. Cr. Memo No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:143` — `COMMIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:158` — `PurchSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:159` — `SourceCodeSetup.GET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:205` — `PrepmtInvBuffer.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:210` — `PrepmtInvBuffer.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:238` — `PrepmtInvBuffer.SETRANGE(Adjustment,FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:239` — `PrepmtInvBuffer.FINDSET(TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:249` — `PrepmtInvBuffer.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:252` — `PrepmtInvBuffer.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:253` — `PrepmtInvBuffer.SETCURRENTKEY(Adjustment);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:254` — `PrepmtInvBuffer.FIND('+');`
- **record_lookup** — IF (PrepmtInvBuffer."VAT Calculation Type" = PrepmtInvBuffer."VAT Calculation Type"::"Reverse Charge VAT") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:261-262` — `VATPostingSetup.GET(
              PrepmtInvBuffer."VAT Bus. Posting Group",PrepmtInvBuffer."VAT Prod. Posting Group");`
- **record_lookup** — IF ("Bal. Account No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:372` — `VendLedgEntry.FINDLAST;`
- **record_calculation** — IF ("Bal. Account No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:399` — `VendLedgEntry.CALCFIELDS(Amount);`

---

### Codeunit 444.CreateDimensions

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt → Codeunit 444.BuildInvLineBuffer → Codeunit 444.InsertInvoiceRounding → Codeunit 444.CreateDimensions
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 15 | REF | 1 |
| Table 167 | REF | 1 |
| Table 23 | REF | 1 |
| Table 5714 | REF | 1 |
| Table 99000754 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1387` — `SourceCodeSetup.GET;`

---

### Codeunit 444.FillInvLineBufKey

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt → Codeunit 444.BuildInvLineBuffer → Codeunit 444.FillInvLineBuffer → Codeunit 444.FillInvLineBufKey
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 4
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetOverheadRateFCY → Codeunit 5402.GetQtyPerUnitOfMeasure
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:24` — `Item.TESTFIELD("No.");`
- **exit** — IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:26` — `EXIT(1);`
- **record_lookup** — IF ((Item."No." <> ItemUnitOfMeasure."Item No.") OR
         (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:30` — `ItemUnitOfMeasure.GET(Item."No.",UnitOfMeasureCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:31` — `ItemUnitOfMeasure.TESTFIELD("Qty. per Unit of Measure");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:32` — `EXIT(ItemUnitOfMeasure."Qty. per Unit of Measure");`

---

### Codeunit 90.AdjustInvLineWith100PctPrepmt

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.TestGetRcptPPmtAmtToDeduct → Codeunit 90.AdjustInvLineWith100PctPrepmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | MODIFY | 1 |
| Table 39 | READ | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PurchInvoiceLine."Prepayment %" = 100) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5874` — `PurchOrderLine.FIND;`
- **record_write** — IF (PurchInvoiceLine."Prepayment %" = 100) THEN → IF (TempTotalPurchLine."Qty. to Invoice" = PurchOrderLine.Quantity - PurchOrderLine."Quantity Invoiced") THEN → IF (DiffAmtToDeduct <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5882` — `PurchInvoiceLine.MODIFY;`

---

### Codeunit 90.GetLineDataFromOrder

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.InsertedPrepmtVATBaseToDeduct → Codeunit 90.GetLineDataFromOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 121 | READ | 1 |
| Table 39 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5541-5542` — `WITH PurchLine DO BEGIN
        PurchRcptLine.GET("Receipt No.","Receipt Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5543` — `PurchOrderLine.GET("Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLine."Order Line No.");`

---

### Codeunit 90.GetPrepmtDiffToLineAmount

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.DivideAmount → Codeunit 90.GetPrepmtDiffToLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5679-5682` — `WITH TempPrepmtDeductLCYPurchLine DO
        IF PurchLine."Prepayment %" = 100 THEN
          IF GET(PurchLine."Document Type",PurchLine."Document No.",PurchLine."Line No.") THEN
            EXIT("Prepmt Amt to Deduct" - "Line Amount");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5683` — `EXIT(0);`

---

### Codeunit 90.GetQtyToInvoice

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.InsertedPrepmtVATBaseToDeduct → Codeunit 90.GetQtyToInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Qty. to Invoice" > AllowedQtyToInvoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5531` — `EXIT(AllowedQtyToInvoice);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5532` — `EXIT("Qty. to Invoice");`

---

### Codeunit 90.IncrAmount

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.RoundAmount → Codeunit 90.IncrAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.Increment

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.RoundAmount → Codeunit 90.Increment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.UpdatePrepmtAmountInvBuf

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.DividePrepmtAmountLCY → Codeunit 90.UpdatePrepmtAmountInvBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeAmtLCYToFCY

- Depth: 4
- Call path: Page 403.UpdateVATOnPurchLines → Table 39.UpdateVATOnLines → Table 39.UpdateUnitCost → Table 39.GetOverheadRateFCY → Table 330.ExchangeAmtLCYToFCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:137` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:178` — `EXIT(Amount);`

---

### Table 330.VATExchangeAmtFCYToLCY

- Depth: 4
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.RoundAmount → Table 330.VATExchangeAmtFCYToLCY
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table330.txt:582` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table330.txt:587` — `EXIT(Amount);`

---

### Codeunit 11.DateNotAllowed

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 11.DateNotAllowed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 91 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) THEN → IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:390` — `GLSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:397` — `EXIT((PostingDate < AllowPostingFrom) OR (PostingDate > AllowPostingTo));`

---

### Codeunit 12.RunWithCheck

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:108` — `EXIT(GLEntryNo);`

---

### Codeunit 396.GetNextNo

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 408.GetDefaultDimID

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt → Codeunit 444.BuildInvLineBuffer → Codeunit 444.InsertInvoiceRounding → Codeunit 444.CreateDimensions → Codeunit 408.GetDefaultDimID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:585` — `TempDimBuf2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:586` — `TempDimBuf2.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:594` — `TempDimBuf2.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:598-600` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:602-603` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:605-607` — `REPEAT
                IF DefaultDim."Dimension Value Code" <> '' THEN BEGIN
                  TempDimBuf2.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:614` — `TempDimBuf2.INSERT;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) THEN → IF (DefaultDimPriority1.Priority < DefaultDimPriority2.Priority) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:619` — `TempDimBuf2.DELETE;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) THEN → IF (DefaultDimPriority1.Priority < DefaultDimPriority2.Priority) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:623` — `TempDimBuf2.INSERT;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:626` — `TempDimBuf2.DELETE;`
- **record_write** — IF (NOT TempDimBuf2.FINDFIRST) ELSE → IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) THEN → IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:630` — `TempDimBuf2.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:643` — `TempDimBuf2.RESET;`
- **record_lookup** — IF (TempDimBuf2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:645-646` — `REPEAT
          DimVal.GET(TempDimBuf2."Dimension Code",TempDimBuf2."Dimension Value Code");`
- **record_write** — IF (TempDimBuf2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:650` — `TempDimSetEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:654` — `EXIT(NewDimSetID);`

---

### Codeunit 444.AdjustInvLineBuffers

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.AdjustInvLineBuffers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.CheckDim

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CheckDim
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1213` — `PurchLine.SETRANGE("Document Type",PurchHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1214` — `PurchLine.SETRANGE("Document No.",PurchHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1215` — `PurchLine.SETFILTER(Type,'<>%1',PurchLine.Type::" ");`

---

### Codeunit 444.CheckOpenPrepaymentLines

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CheckOpenPrepaymentLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:438-440` — `REPEAT
            IF PrepmtAmount(PurchLine,DocumentType) <> 0 THEN
              EXIT(TRUE);`

---

### Codeunit 444.CompressInvLineBuffer

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CompressInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 461 | DELETEALL | 1 |
| Table 461 | INSERT | 1 |
| Table 461 | READ | 2 |
| Table 461 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (PurchHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1154` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1156-1157` — `WITH PrepmtInvBuffer2 DO BEGIN
        PrepmtInvBuffer.FIND('-');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1168` — `PrepmtInvBuffer.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1173` — `PrepmtInvBuffer.INSERT;`

---

### Codeunit 444.CopyCommentLines

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CopyCommentLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 43 | INSERT | 1 |
| Table 122 | REF | 1 |
| Table 124 | REF | 1 |
| Table 43 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1290` — `PurchCommentLine2.INSERT;`

---

### Codeunit 444.GetCalcPmtDiscOnCrMemos

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.GetCalcPmtDiscOnCrMemos
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 3 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PrepmtPmtTermsCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1531` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1532` — `PaymentTerms.GET(PrepmtPmtTermsCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1533` — `EXIT(PaymentTerms."Calc. Pmt. Disc. on Cr. Memos");`

---

### Codeunit 444.GetPrepmtAccNo

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.SumPrepmt → Codeunit 444.BuildInvLineBuffer → Codeunit 444.FillInvLineBuffer → Codeunit 444.FillInvLineBufKey → Codeunit 444.GetPrepmtAccNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 252 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((GenBusPostingGroup <> GenPostingSetup."Gen. Bus. Posting Group") OR
         (GenProdPostingGroup <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:593` — `GenPostingSetup.GET(GenBusPostingGroup,GenProdPostingGroup);`
- **record_validation** — IF ((GenBusPostingGroup <> GenPostingSetup."Gen. Bus. Posting Group") OR
         (GenProdPostingGroup <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:594` — `GenPostingSetup.TESTFIELD("Purch. Prepayments Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:596` — `EXIT(GenPostingSetup."Purch. Prepayments Account");`

---

### Codeunit 444.GetPurchLinesToDeduct

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.GetPurchLinesToDeduct
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | INSERT | 1 |
| Table 39 | READ | 2 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1412` — `PurchLines.INSERT;`

---

### Codeunit 444.InsertExtendedText

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.InsertExtendedText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 123 | INSERT | 1 |
| Table 125 | INSERT | 1 |
| Table 123 | REF | 1 |
| Table 125 | REF | 1 |
| Table 123 | WRITE | 1 |
| Table 125 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (TempExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1313` — `PurchInvLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1320` — `PurchCrMemoLine.INSERT;`

---

### Codeunit 444.InsertPurchCrMemoHeader

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.InsertPurchCrMemoHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 124 | INSERT | 1 |
| Table 124 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1522` — `PurchCrMemoHdr.INSERT;`

---

### Codeunit 444.InsertPurchCrMemoLine

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.InsertPurchCrMemoLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 125 | INSERT | 1 |
| Table 125 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1616` — `PurchCrMemoLine.INSERT;`

---

### Codeunit 444.InsertPurchInvHeader

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.InsertPurchInvHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 122 | INSERT | 1 |
| Table 122 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1495` — `PurchInvHeader.INSERT;`

---

### Codeunit 444.InsertPurchInvLine

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.InsertPurchInvLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 123 | INSERT | 1 |
| Table 123 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1574` — `PurchInvLine.INSERT;`

---

### Codeunit 444.RunGenJnlPostLine

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.RunGenJnlPostLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.UpdatePurchaseDocument

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.UpdatePurchaseDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | MODIFY | 2 |
| Table 39 | READ | 8 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1432-1433` — `WITH PurchaseHeader DO BEGIN
        PurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1434` — `PurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1435` — `PurchLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (DocumentType = DocumentType::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1439` — `PurchLine.SETFILTER("Prepmt. Line Amount",'<>0');`
- **record_write** — IF (DocumentType = DocumentType::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1449` — `PurchLine.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1455` — `PurchLine.SETFILTER("Prepmt. Amt. Inv.",'<>0');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1471` — `PurchLine.MODIFY;`

---

### Codeunit 90.CalcRoundedAmount

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.DividePrepmtAmountLCY → Codeunit 90.UpdatePrepmtAmountInvBuf → Codeunit 90.CalcRoundedAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5628` — `EXIT(AmountRnded);`

---

### Table 23.CheckBlockedVendOnDocs

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Table 23.CheckBlockedVendOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 461.ReverseAmounts

- Depth: 5
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 444.GetPurchLines → Codeunit 444.ApplyFilter → Codeunit 444.Invoice → Codeunit 444.Code → Table 461.ReverseAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Page 403.CheckAllowInvDisc

IF condition: NOT AllowInvDisc
- Source: Page403.txt:754
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AllowInvDisc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.GetCaptionClass

IF condition: "Prices Including VAT" XOR ReverseCaption
- Source: Page403.txt:724
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReverseCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.GetVATSpecification

CASE condition: QtyType
- Source: Page403.txt:577
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine1.GetAnyLineModified
- Source: Page403.txt:581
- Table field references:
  - TempVATAmountLine1.GetAnyLineModified: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE QtyType IN (QtyType::General)
    - Unresolved incoming values: TempVATAmountLine1.GetAnyLineModified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine2.GetAnyLineModified
- Source: Page403.txt:587
- Table field references:
  - TempVATAmountLine2.GetAnyLineModified: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE QtyType IN (QtyType::Invoicing)
    - Unresolved incoming values: TempVATAmountLine2.GetAnyLineModified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.Pct

IF condition: Denominator = 0
- Source: Page403.txt:762
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Denominator
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.RefreshOnAfterGetRecord

IF condition: PrevNo = "No."
- Source: Page403.txt:475
- Table field references:
  - Rec -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PrevNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: i
- Source: Page403.txt:492
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Page403.txt:504
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrevNo = "No.") = True -> CASE i IN (1)
  - Incoming path 2: IF (PrevNo = "No.") = True -> CASE i IN (2)
  - Incoming path 3: IF (PrevNo = "No.") = True -> CASE i IN (3)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Page403.txt:522
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrevNo = "No.") = True -> CASE i IN (1) -> IF ("Prices Including VAT") = True
  - Incoming path 2: IF (PrevNo = "No.") = True -> CASE i IN (2) -> IF ("Prices Including VAT") = True
  - Incoming path 3: IF (PrevNo = "No.") = True -> CASE i IN (3) -> IF ("Prices Including VAT") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET("Pay-to Vendor No.")
- Source: Page403.txt:528
- Table field references:
  - Rec -> Table 38 (Purchase Header).Pay-to Vendor No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrevNo = "No.") = True -> CASE i IN (1) -> IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True
  - Incoming path 2: IF (PrevNo = "No.") = True -> CASE i IN (2) -> IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True
  - Incoming path 3: IF (PrevNo = "No.") = True -> CASE i IN (3) -> IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.UpdateHeaderInfo

IF condition: "Prices Including VAT"
- Source: Page403.txt:551
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Page403.txt:559
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prices Including VAT") = True
  - Incoming path 2: IF ("Prices Including VAT") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Page403.txt:563
- Table field references:
  - Rec -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True
  - Incoming path 2: IF ("Prices Including VAT") = False -> IF ("Prices Including VAT") = True
  - Incoming path 3: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Date" = 0D
- Source: Page403.txt:564
- Table field references:
  - Rec -> Table 38 (Purchase Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Prices Including VAT") = False -> IF ("Prices Including VAT") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = False -> IF ("Currency Code" <> '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.UpdateInvDiscAmount

IF condition: NOT (ModifiedIndexNo IN [1,2])
- Source: Page403.txt:619
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ModifiedIndexNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoicedLineExists
- Source: Page403.txt:622
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True
    - Unresolved incoming values: InvoicedLineExists
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False
    - Unresolved incoming values: InvoicedLineExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(UpdateInvDiscountQst,FALSE)
- Source: Page403.txt:623
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True
    - Unresolved incoming values: UpdateInvDiscountQst
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True
    - Unresolved incoming values: UpdateInvDiscountQst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifiedIndexNo = 1
- Source: Page403.txt:626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 3: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False
    - Unresolved incoming values: ModifiedIndexNo
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvDiscBaseAmount = 0
- Source: Page403.txt:631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 627)
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 627)
  - Incoming path 3: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 627)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1
- Source: Page403.txt:634
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True
    - Unresolved incoming values: TotalPurchLine, ModifiedIndexNo, InvDiscBaseAmount
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True
    - Unresolved incoming values: TotalPurchLine, ModifiedIndexNo, InvDiscBaseAmount
  - Incoming path 3: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True
    - Unresolved incoming values: TotalPurchLine, ModifiedIndexNo, InvDiscBaseAmount
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ModifiedIndexNo = 2) AND PartialInvoicing
- Source: Page403.txt:644
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 640)
      - Upstream TotalPurchLine has no tracked assignment on this path
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 640)
      - Upstream TotalPurchLine has no tracked assignment on this path
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 3: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 640)
      - Upstream TotalPurchLine has no tracked assignment on this path
    - Unresolved incoming values: ModifiedIndexNo
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PartialInvoicing
- Source: Page403.txt:649
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 640)
      - Upstream TotalPurchLine has no tracked assignment on this path
  - Incoming path 2: IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 640)
      - Upstream TotalPurchLine has no tracked assignment on this path
  - Incoming path 3: IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 640)
      - Upstream TotalPurchLine has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifiedIndexNo = 1
- Source: Page403.txt:650
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True -> IF (NOT PartialInvoicing) = True
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 2: IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True -> IF (NOT PartialInvoicing) = True
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 3: IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True -> IF (NOT PartialInvoicing) = True
    - Unresolved incoming values: ModifiedIndexNo
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (i = 2) AND PartialInvoicing
- Source: Page403.txt:665
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: i, PartialInvoicing
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: i, PartialInvoicing
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: i, PartialInvoicing
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IndexNo[i] = 1
- Source: Page403.txt:666
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True
    - Unresolved incoming values: IndexNo, i
  - Incoming path 2: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True
    - Unresolved incoming values: IndexNo, i
  - Incoming path 3: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True
    - Unresolved incoming values: IndexNo, i
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvDiscBaseAmount = 0
- Source: Page403.txt:668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine2.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 667)
  - Incoming path 2: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine2.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 667)
  - Incoming path 3: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine2.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 667)
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvDiscBaseAmount = 0
- Source: Page403.txt:677
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = False
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 676)
  - Incoming path 2: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = False
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 676)
  - Incoming path 3: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = False
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 676)
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifiedIndexNo = 1
- Source: Page403.txt:690
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 2: IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 3: IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ModifiedIndexNo
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.UpdatePrepmtAmount

IF condition: "Prices Including VAT"
- Source: Page403.txt:714
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.UpdateTotalAmount

IF condition: "Prices Including VAT"
- Source: Page403.txt:600
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.UpdateVATOnPurchLines

IF condition: TempVATAmountLine1.GetAnyLineModified
- Source: Page403.txt:735
- Table field references:
  - TempVATAmountLine1.GetAnyLineModified: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempVATAmountLine1.GetAnyLineModified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine2.GetAnyLineModified
- Source: Page403.txt:737
- Table field references:
  - TempVATAmountLine2.GetAnyLineModified: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempVATAmountLine1.GetAnyLineModified) = True
    - Unresolved incoming values: TempVATAmountLine2.GetAnyLineModified
  - Incoming path 2: IF (TempVATAmountLine1.GetAnyLineModified) = False
    - Unresolved incoming values: TempVATAmountLine2.GetAnyLineModified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.GetPurchLines

IF condition: FromPurchLine.FIND('-')
- Source: Codeunit444.txt:956
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Invoice Rounding"
- Source: Codeunit444.txt:963
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchLine.FIND('-')) = True
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InitInvoiceRoundingLine(PurchHeader,TotalAmt,InvRoundingPurchLine)
- Source: Codeunit444.txt:969
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchLine.FIND('-')) = True -> IF (PurchSetup."Invoice Rounding") = True
    - TotalAmt := ToPurchLine."Prepmt. Amt. Incl. VAT" (source line 967)
      - Upstream ToPurchLine."Prepmt. Amt. Incl. VAT" has no tracked assignment on this path
    - Unresolved incoming values: PurchHeader, InvRoundingPurchLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType <> DocumentType::"Credit Memo"
- Source: Codeunit444.txt:975
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchLine.FIND('-')) = True -> IF (PurchSetup."Invoice Rounding") = True -> IF (InitInvoiceRoundingLine(PurchHeader,TotalAmt,InvRoundingPurchLine)) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (FromPurchLine.FIND('-')) = True -> IF (PurchSetup."Invoice Rounding") = True -> IF (InitInvoiceRoundingLine(PurchHeader,TotalAmt,InvRoundingPurchLine)) = False
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.SumPrepmt

IF condition: PrepmtInvBuf.FIND('-')
- Source: Codeunit444.txt:930
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtInvBuf."VAT %" <> PrevVATPct
- Source: Codeunit444.txt:934
- Table field references:
  - PrepmtInvBuf -> Table 461 (Prepayment Inv. Line Buffer).VAT % [Field 16, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtInvBuf.FIND('-')) = True
    - Unresolved incoming values: PrepmtInvBuf."VAT %", PrevVATPct
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DifVATPct OR (PrepmtInvBuf."VAT %" = 0)
- Source: Codeunit444.txt:940
- Table field references:
  - PrepmtInvBuf -> Table 461 (Prepayment Inv. Line Buffer).VAT % [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtInvBuf.FIND('-')) = True -> IF (PrepmtInvBuf."VAT %" <> PrevVATPct) = True
    - DifVATPct := TRUE (source line 935)
    - Unresolved incoming values: PrepmtInvBuf."VAT %"
  - Incoming path 2: IF (PrepmtInvBuf.FIND('-')) = True -> IF (PrepmtInvBuf."VAT %" <> PrevVATPct) = False
    - Unresolved incoming values: DifVATPct, PrepmtInvBuf."VAT %"
  - Incoming path 3: IF (PrepmtInvBuf.FIND('-')) = False
    - Unresolved incoming values: DifVATPct, PrepmtInvBuf."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.UpdatePrepmtAmountOnPurchLines

IF condition: FIND('-')
- Source: Codeunit444.txt:1352
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalLineAmount = 0
- Source: Codeunit444.txt:1360
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: TotalLineAmount
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: TotalLineAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])
- Source: Codeunit444.txt:1362
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (TotalLineAmount = 0) = True
    - Unresolved incoming values: NewTotalPrepmtAmount, TotalPrepmtAmtInv
  - Incoming path 2: IF (FIND('-')) = False -> IF (TotalLineAmount = 0) = True
    - Unresolved incoming values: NewTotalPrepmtAmount, TotalPrepmtAmtInv
  - Incoming path 3: IF (FIND('-')) = True -> IF (TotalLineAmount = 0) = False
    - Unresolved incoming values: NewTotalPrepmtAmount, TotalPrepmtAmtInv
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit444.txt:1364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (TotalLineAmount = 0) = True -> IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) = True
  - Incoming path 2: IF (FIND('-')) = False -> IF (TotalLineAmount = 0) = True -> IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) = True
  - Incoming path 3: IF (FIND('-')) = True -> IF (TotalLineAmount = 0) = False -> IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetPurchLines

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit90.txt:3764
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SumPurchLinesTemp

IF condition: TotalPurchLine."VAT %" = 0
- Source: Codeunit90.txt:3789
- Table field references:
  - TotalPurchLine -> Table 39 (Purchase Line).VAT % [Field 25, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalPurchLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 9401.GetTempVATAmountLine

IF condition: TempVATAmountLine.FIND('-')
- Source: Page9401.txt:181
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 9401.InitGlobals

IF condition: CurrencyCode = ''
- Source: Page9401.txt:198
- Assignment provenance: path_specific; symbolic only, not evaluated
    - CurrencyCode := NewCurrencyCode (source line 190)
      - Upstream NewCurrencyCode has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 9401.SetTempVATAmountLine

IF condition: NewVATAmountLine.FIND('-')
- Source: Page9401.txt:171
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtFCYToLCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:183
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:195
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: Table330.txt:196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: Table330.txt:206
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: Table330.txt:215
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: Table330.txt:225
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.CalcVATAmountLines

IF condition: PurchHeader."Currency Code" = ''
- Source: Table39.txt:3913
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Table39.txt:3923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calculation Type"::"Sales Tax"]
- Source: Table39.txt:3928
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0)
- Source: Table39.txt:3932
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: Table39.txt:3945
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table39.txt:3950
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table39.txt:3956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Table39.txt:3962
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Receipt No." = ''
- Source: Table39.txt:3965
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Return Shipment No." = ''
- Source: Table39.txt:3975
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table39.txt:3991
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = False
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Shipment No." = '') = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount
- Source: Table39.txt:3994
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Invoice Discount Calculation [Field 121, Option]
- Option member: Invoice Discount Calculation::Amount - unverified; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = True -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation"
  - Incoming path 2: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = False -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation"
  - Incoming path 3: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Shipment No." = '') = True -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: PurchHeader."Invoice Discount Calculation"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table39.txt:4002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = False -> IF ("Allow Invoice Disc.") = True -> IF (PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 3: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Shipment No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table39.txt:4008
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table39.txt:4019
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table39.txt:4026
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False -> IF ("Allow Invoice Disc.") = True
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:4045
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE 
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE 
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Table39.txt:4046
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Table39.txt:4062
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: Table39.txt:4083
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Table39.txt:4093
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Table39.txt:4100
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Table39.txt:4112
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Includes Prepayment"
- Source: Table39.txt:4115
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T… -> IF (Positive) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: Table39.txt:4133
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Table39.txt:4140
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: Table39.txt:4151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE  -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE  -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted AND (TotalVATAmount <> 0)
- Source: Table39.txt:4157
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4152)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4152
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4152)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4152
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4152)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4152
    - Unresolved incoming values: RoundingLineInserted
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.GET(PurchLine."VAT Identifier",PurchLine."VAT Calculation Type",              PurchLine."Tax Group Code",PurchLine."Use Tax",PurchLine."Line Amount" >= 0)
- Source: Table39.txt:4158
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).VAT Identifier [Field 106, Code10]
  - PurchLine -> Table 39 (Purchase Line).VAT Calculation Type [Field 77, Option]
  - PurchLine -> Table 39 (Purchase Line).Tax Group Code [Field 87, Code10]
  - PurchLine -> Table 39 (Purchase Line).Use Tax [Field 88, Boolean]
  - PurchLine -> Table 39 (Purchase Line).Line Amount [Field 103, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: PurchLine."VAT Identifier", PurchLine."VAT Calculation Type", PurchLine."Tax Group Code", PurchLine."Use Tax", PurchLine."Line Amount"
  - Incoming path 2: CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: PurchLine."VAT Identifier", PurchLine."VAT Calculation Type", PurchLine."Tax Group Code", PurchLine."Use Tax", PurchLine."Line Amount"
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: PurchLine."VAT Identifier", PurchLine."VAT Calculation Type", PurchLine."Tax Group Code", PurchLine."Use Tax", PurchLine."Line Amount"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateVATOnLines

IF condition: QtyType = QtyType::Shipping
- Source: Table39.txt:3760
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" = ''
- Source: Table39.txt:3762
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Table39.txt:3773
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False
    - Unresolved incoming values: FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.Modified
- Source: Table39.txt:3777
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Modified [Field 12, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0)
- Source: Table39.txt:3778
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table39.txt:3786
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table39.txt:3792
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)
- Source: Table39.txt:3793
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Inv. Disc. Base Amount [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3787)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3787)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3787)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table39.txt:3796
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = False
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = False
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = False
    - Unresolved incoming values: QtyType
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table39.txt:3812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table39.txt:3819
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 2: CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 3: CASE 
    - Unresolved incoming values: QtyType
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:3820
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                        ("Line Amount" = 0)
- Source: Table39.txt:3821
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - VATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Table39.txt:3846
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine."VAT Base" = 0
- Source: Table39.txt:3856
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0
- Source: Table39.txt:3866
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - VATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = False
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = False
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = False
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineAmountToInvoice = 0
- Source: Table39.txt:3873
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3787)
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3787)
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3787)
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table39.txt:3879
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((Type = Type::"Charge (Item)") AND ("Quantity Invoiced" <> "Qty. Assigned"))
- Source: Table39.txt:3885
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::"Charge (Item)"
- Source: Table39.txt:3889
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE  -> IF (NOT ((Type = Type::"Charge (Item)") AND ("Quantity Invoiced" <> "Qty. Assigned"))) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE  -> IF (NOT ((Type = Type::"Charge (Item)") AND ("Quantity Invoiced" <> "Qty. Assigned"))) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE  -> IF (NOT ((Type = Type::"Charge (Item)") AND ("Quantity Invoiced" <> "Qty. Assigned"))) = True -> CASE 
    - Unresolved incoming values: Type
  - 125 additional incoming paths omitted.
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

### Codeunit 398.ReverseCalculateTax

IF condition: NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity = 0))
- Source: Codeunit398.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Amount := TotalAmount (source line 135)
      - Upstream TotalAmount has no tracked assignment on this path
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: Codeunit398.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: Codeunit398.txt:155
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: Codeunit398.txt:166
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
- Source: Codeunit398.txt:170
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
- Source: Codeunit398.txt:175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Maximum Amount/Qty." = 0
- Source: Codeunit398.txt:180
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:188
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount
- Source: Codeunit398.txt:196
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty.", MaxTaxAmount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Codeunit398.txt:205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 201)
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: Codeunit398.txt:252
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Calculate Tax on Tax [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - Incoming path 3: CASE 
    - Unresolved incoming values: TaxDetail."Calculate Tax on Tax"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: Codeunit398.txt:267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 2: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - Incoming path 3: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE 
    - Unresolved incoming values: TaxDetail.FINDLAST
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty." = 0)
- Source: Codeunit398.txt:268
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: CASE  -> IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True
    - Unresolved incoming values: Quantity, TaxDetail."Maximum Amount/Qty."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxOnTaxCalculated AND CalculationOrderViolation
- Source: Codeunit398.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 2: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - Incoming path 3: IF (TaxDetail."Calculate Tax on Tax") = True -> CASE  -> IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE 
    - Unresolved incoming values: TaxOnTaxCalculated, CalculationOrderViolation
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TotalAmount) < MaxTaxAmount
- Source: Codeunit398.txt:296
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - Incoming path 2: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - Incoming path 3: IF (TaxDetail.FINDLAST) = True -> IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE 
    - Unresolved incoming values: TotalAmount, MaxTaxAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: Codeunit398.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 2: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 3: IF ((ABS(Quantity) <= TaxDetail."Maximum Amount/Qty.") OR                (TaxDetail."Maximum Amount/Qty…) = True -> CASE  -> CASE  -> IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True
    - Unresolved incoming values: TotalAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Codeunit398.txt:309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE 
    - Found := TRUE (source line 304)
  - Incoming path 2: CASE  -> CASE 
    - Found := TRUE (source line 304)
  - Incoming path 3: CASE  -> CASE 
    - Found := TRUE (source line 304)
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: Codeunit398.txt:310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 2: CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - Incoming path 3: CASE  -> CASE  -> IF (NOT Found) = True
    - Unresolved incoming values: TotalAmount
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.ApplyFilter

IF condition: DocumentType IN [DocumentType::Invoice,DocumentType::Statistic]
- Source: Codeunit444.txt:1185
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.BuildInvLineBuffer

IF condition: PurchLine.FIND('-')
- Source: Codeunit444.txt:1004
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateLines
- Source: Codeunit444.txt:1008
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True
    - Unresolved incoming values: UpdateLines
  - Incoming path 2: IF (PurchLine.FIND('-')) = False
    - Unresolved incoming values: UpdateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Invoice Rounding"
- Source: Codeunit444.txt:1011
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (UpdateLines) = True
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (UpdateLines) = True
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 3: IF (PurchLine.FIND('-')) = True -> IF (UpdateLines) = False
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Invoice Rounding"
- Source: Codeunit444.txt:1016
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (UpdateLines) = True -> IF (PurchSetup."Invoice Rounding") = True
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (UpdateLines) = True -> IF (PurchSetup."Invoice Rounding") = True
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 3: IF (PurchLine.FIND('-')) = True -> IF (UpdateLines) = False -> IF (PurchSetup."Invoice Rounding") = True
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertInvoiceRounding(                PurchHeader,PrepmtInvBuf2,TotalPrepmtInvLineBuffer,PurchLine."Line No.")
- Source: Codeunit444.txt:1017
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True -> IF (UpdateLines) = True -> IF (PurchSetup."Invoice Rounding") = True -> IF (PurchSetup."Invoice Rounding") = True
    - Unresolved incoming values: PurchHeader, PrepmtInvBuf2, TotalPrepmtInvLineBuffer, PurchLine."Line No."
  - Incoming path 2: IF (PurchLine.FIND('-')) = False -> IF (UpdateLines) = True -> IF (PurchSetup."Invoice Rounding") = True -> IF (PurchSetup."Invoice Rounding") = True
    - Unresolved incoming values: PurchHeader, PrepmtInvBuf2, TotalPrepmtInvLineBuffer, PurchLine."Line No."
  - Incoming path 3: IF (PurchLine.FIND('-')) = True -> IF (UpdateLines) = False -> IF (PurchSetup."Invoice Rounding") = True -> IF (PurchSetup."Invoice Rounding") = True
    - Unresolved incoming values: PurchHeader, PrepmtInvBuf2, TotalPrepmtInvLineBuffer, PurchLine."Line No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.CalcVATAmountLines

IF condition: FIND('-')
- Source: Codeunit444.txt:770
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewAmount <> 0
- Source: Codeunit444.txt:773
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: NewAmount
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: NewAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit444.txt:774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calculation Type"::"Sales Tax"]
- Source: Codeunit444.txt:776
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. VAT Calc. Type","Prepayment Tax Group Code",                    FALSE,NewAmount >= 0)
- Source: Codeunit444.txt:780
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - NewAmount := "Prepmt. Line Amount" (source line 775)
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - NewAmount := "Prepmt. Line Amount" (source line 775)
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - Unresolved incoming values: NewAmount
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit444.txt:797
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True
    - Unresolved incoming values: DocumentType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Codeunit444.txt:815
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Codeunit444.txt:816
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit444.txt:832
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Codeunit444.txt:860
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Codeunit444.txt:867
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit444.txt:879
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Codeunit444.txt:903
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.InitInvoiceRoundingLine

IF condition: InvoiceRoundingAmount = 0
- Source: Codeunit444.txt:1124
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvoiceRoundingAmount := -ROUND(           TotalAmount -           ROUND(             TotalAmount,             Currency."Invoice Rounding Precision",             Currency.InvoiceRoundingDirection),           Currency."Amount Rounding Precision") (source line 1115)
      - Upstream TotalAmount has no tracked assignment on this path
      - Upstream Currency."Invoice Rounding Precision" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Codeunit444.txt:1134
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount = 0) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (InvoiceRoundingAmount = 0) = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.RoundAmounts

IF condition: PurchHeader."Currency Code" <> ''
- Source: Codeunit444.txt:451
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VAT
- Source: Codeunit444.txt:457
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: VAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtInvLineBuf."VAT Base Amount" <> 0
- Source: Codeunit444.txt:462
- Table field references:
  - PrepmtInvLineBuf -> Table 461 (Prepayment Inv. Line Buffer).VAT Base Amount [Field 11, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" <> '') = True -> IF (VAT) = True
    - Unresolved incoming values: PrepmtInvLineBuf."VAT Base Amount"
  - Incoming path 2: IF (PurchHeader."Currency Code" <> '') = True -> IF (VAT) = False
    - Unresolved incoming values: PrepmtInvLineBuf."VAT Base Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.UpdateVATOnLines

IF condition: FIND('-')
- Source: Codeunit444.txt:662
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtAmt <> 0
- Source: Codeunit444.txt:665
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: PrepmtAmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.Modified
- Source: Codeunit444.txt:672
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Modified [Field 12, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 2: IF (FIND('-')) = False -> IF (PrepmtAmt <> 0) = True
    - Unresolved incoming values: VATAmountLine.Modified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",                      "Prepmt. VAT Calc. Type",                      "Prepayment Tax Group Code",                      FALSE,                      PrepmtA…
- Source: Codeunit444.txt:673
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 2: IF (FIND('-')) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True
    - Unresolved incoming values: PrepmtAmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Codeunit444.txt:685
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (FIND('-')) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtAmt = 0
- Source: Codeunit444.txt:686
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 2: IF (FIND('-')) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 3: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: PrepmtAmt
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Codeunit444.txt:705
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 2: IF (FIND('-')) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 3: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (PurchHeader."Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine."VAT Base" = 0
- Source: Codeunit444.txt:715
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 2: IF (FIND('-')) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 3: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0
- Source: Codeunit444.txt:730
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - VATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 2: IF (FIND('-')) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 3: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtAmtToInvTotal = 0
- Source: Codeunit444.txt:733
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = False
    - Unresolved incoming values: PrepmtAmtToInvTotal
  - Incoming path 2: IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = False
    - Unresolved incoming values: PrepmtAmtToInvTotal
  - Incoming path 3: IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = False
    - Unresolved incoming values: PrepmtAmtToInvTotal
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.CreatePrepmtLines

IF condition: NOT FIND('+')
- Source: Codeunit90.txt:5256
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit90.txt:5261
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: Codeunit90.txt:5270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit90.txt:5271
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: Codeunit90.txt:5296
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
- Source: Codeunit90.txt:5302
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: Codeunit90.txt:5303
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
- Source: Codeunit90.txt:5311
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
- Source: Codeunit90.txt:5317
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     (ROUND(Fraction * "Line Amount",Curr… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 5315)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 5315)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (PurchHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtPurchLine.FINDFIRST (source line 5315)
      - Upstream TempPrepmtPurchLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtPurchLine."Prepayment %"
- Source: Codeunit90.txt:5326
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
- Source: Codeunit90.txt:5335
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
- Source: Codeunit90.txt:5362
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.MergePurchLines

IF condition: FIND('-')
- Source: Codeunit90.txt:5691
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit90.txt:5700
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.SumPurchLines2

IF condition: OldPurchLine.FINDSET
- Source: Codeunit90.txt:3812
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldPurchLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: Codeunit90.txt:3816
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit90.txt:3823
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldPurchLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLineQty <> 0
- Source: Codeunit90.txt:3831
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
- Source: Codeunit90.txt:3832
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
- Source: Codeunit90.txt:3833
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
- Source: Codeunit90.txt:3836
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
- Source: Codeunit90.txt:3841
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
- Source: Codeunit90.txt:3845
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
- Source: Codeunit90.txt:3850
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE QtyType IN (QtyType::General) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 3849)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 2: CASE QtyType IN (QtyType::Invoicing) -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 3849)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - Incoming path 3: IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (PurchLineQty <> 0) = True -> IF ((PurchLine.Amount <> 0) AND NOT RoundingLineInserted) = True -> IF (TotalPurchLine.Amount = 0) = True -> IF (InsertPurchLine) = True -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldPurchLine.NEXT = 0 (source line 3849)
      - Upstream OldPurchLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.FindCurrency

IF condition: (CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)
- Source: Table330.txt:323
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode2, CacheNo, CurrencyCode, Date2, Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Table330.txt:326
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)) = False
    - Unresolved incoming values: Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.CalcInvDiscToInvoice

IF condition: Quantity = 0
- Source: Table39.txt:2868
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldInvDiscAmtToInv <> "Inv. Disc. Amount to Invoice"
- Source: Table39.txt:2877
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True
    - Unresolved incoming values: OldInvDiscAmtToInv
  - Incoming path 2: IF (Quantity = 0) = False
    - Unresolved incoming values: OldInvDiscAmtToInv
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetAbsMin

IF condition: ABS(QtyHandled) < ABS(QtyToHandle)
- Source: Table39.txt:4432
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyHandled, QtyToHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetLineAmountToHandle

IF condition: "Line Discount %" = 100
- Source: Table39.txt:4524
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetVPGInvRoundAcc

IF condition: PurchSetup."Invoice Rounding"
- Source: Table39.txt:4777
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor.GET(PurchHeader."Pay-to Vendor No.")
- Source: Table39.txt:4778
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Pay-to Vendor No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchSetup."Invoice Rounding") = True
    - Unresolved incoming values: PurchHeader."Pay-to Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.InitOutstanding

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table39.txt:2727
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateItemChargeAssgnt

IF condition: ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))
- Source: Table39.txt:3539
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")
- Source: Table39.txt:3548
- Table field references:
  - xRec.Unit Cost: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True
    - Unresolved incoming values: CurrFieldNo, xRec."Unit Cost"
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False
    - Unresolved incoming values: CurrFieldNo, xRec."Unit Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntPurch.FINDFIRST
- Source: Table39.txt:3550
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)
- Source: Table39.txt:3556
- Table field references:
  - xRec.Quantity: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True
    - Unresolved incoming values: CurrFieldNo, Quantity, xRec.Quantity
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True
    - Unresolved incoming values: CurrFieldNo, Quantity, xRec.Quantity
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = False
    - Unresolved incoming values: CurrFieldNo, Quantity, xRec.Quantity
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntPurch.FINDFIRST
- Source: Table39.txt:3558
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntPurch.FINDSET
- Source: Table39.txt:3564
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDSET
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDSET
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDSET
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:3569
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> 0
- Source: Table39.txt:3571
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntPurch."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount") / Quantity / ShareOfVAT,                  Currency."Unit-Amount Rounding Precision")
- Source: Table39.txt:3572
- Table field references:
  - ItemChargeAssgntPurch -> Table 5805 (Item Charge Assignment (Purch)).Unit Cost [Field 10, Decimal]
  - Currency -> Table 4 (Currency).Unit-Amount Rounding Precision [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3570)
    - Unresolved incoming values: ItemChargeAssgntPurch."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - Incoming path 2: IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3570)
    - Unresolved incoming values: ItemChargeAssgntPurch."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - Incoming path 3: IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3570)
    - Unresolved incoming values: ItemChargeAssgntPurch."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtyToAssign > 0
- Source: Table39.txt:3579
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntPurch."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - Incoming path 2: IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntPurch."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - Incoming path 3: IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntPurch."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateUnitCost

IF condition: Quantity = 0
- Source: Table39.txt:2971
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Table39.txt:2978
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True
  - Incoming path 2: IF (Quantity = 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:2981
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: Table39.txt:2990
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 3: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type = Type::Item) AND ("Prod. Order No." = '')
- Source: Table39.txt:2999
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: Type
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Standard
- Source: Table39.txt:3001
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Standard - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True
    - Unresolved incoming values: Item."Costing Method"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetSKU
- Source: Table39.txt:3002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True
    - Unresolved incoming values: GetSKU
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True
    - Unresolved incoming values: GetSKU
  - Incoming path 3: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True
    - Unresolved incoming values: GetSKU
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: Table39.txt:3010
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (PurchHeader."Prices Including VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: JobTaskIsSet AND NOT UpdateFromVAT AND NOT "Prepayment Line"
- Source: Table39.txt:3016
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: JobTaskIsSet, UpdateFromVAT
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: JobTaskIsSet, UpdateFromVAT
  - Incoming path 3: IF (PurchHeader."Prices Including VAT") = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF ((Type = Type::Item) AND ("Prod. Order No." = '')) = True -> IF (Item."Costing Method" = Item."Costing Method"::Standard) = True -> IF (GetSKU) = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: JobTaskIsSet, UpdateFromVAT
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.ZeroAmountLine

IF condition: Type = Type::" "
- Source: Table39.txt:4731
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity = 0
- Source: Table39.txt:4733
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Type = Type::" ") = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Direct Unit Cost" = 0
- Source: Table39.txt:4735
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Table39.txt:4737
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True -> IF ("Direct Unit Cost" = 0) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True -> IF ("Direct Unit Cost" = 0) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False -> IF ("Direct Unit Cost" = 0) = True
    - Unresolved incoming values: QtyType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" = 0
- Source: Table39.txt:4738
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True -> IF ("Direct Unit Cost" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True -> IF ("Direct Unit Cost" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False -> IF ("Direct Unit Cost" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.Initialize

IF condition: CurrencyCode <> ''
- Source: Table4.txt:409
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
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

### Table 4.VATRoundingDirection

CASE condition: "VAT Rounding Type"
- Source: Table4.txt:351
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.PrepmtGetAnyExtText

IF condition: NOT GLAcc."Automatic Ext. Texts"
- Source: Codeunit378.txt:205
- Table field references:
  - GLAcc -> Table 15 (G/L Account).Automatic Ext. Texts [Field 49, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLAcc."Automatic Ext. Texts"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TabNo
- Source: Codeunit378.txt:210
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadLines(ExtTextHeader,DocumentDate,LanguageCode)
- Source: Codeunit378.txt:220
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Sales Invoice Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - Incoming path 2: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Sales Cr.Memo Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - Incoming path 3: IF (NOT GLAcc."Automatic Ext. Texts") = True -> CASE TabNo IN (DATABASE::"Purch. Inv. Line")
    - Unresolved incoming values: ExtTextHeader, DocumentDate, LanguageCode
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.FillInvLineBuffer

IF condition: NOT PurchHeader."Compress Prepayment"
- Source: Codeunit444.txt:1036
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Compress Prepayment [Field 136, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.InsertInvoiceRounding

IF condition: InitInvoiceRoundingLine(PurchHeader,TotalPrepmtInvBuf."Amount Incl. VAT",PurchLine)
- Source: Codeunit444.txt:1076
- Table field references:
  - TotalPrepmtInvBuf -> Table 461 (Prepayment Inv. Line Buffer).Amount Incl. VAT [Field 22, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader, TotalPrepmtInvBuf."Amount Incl. VAT", PurchLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.DivideAmount

IF condition: RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")
- Source: Codeunit90.txt:3462
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RoundingLineInserted, RoundingLineNo, PurchLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: Codeunit90.txt:3476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.FIND
- Source: Codeunit90.txt:3479
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False
    - Unresolved incoming values: TempVATAmountLineRemainder.FIND
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLineQty <> Quantity
- Source: Codeunit90.txt:3484
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: PurchLineQty, Quantity
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: PurchLineQty, Quantity
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True
    - Unresolved incoming values: PurchLineQty, Quantity
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)
- Source: Codeunit90.txt:3488
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Inv. Disc. Base Amount [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit90.txt:3489
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True
    - Unresolved incoming values: QtyType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Codeunit90.txt:3503
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = PurchLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR                ("Line Amount" = 0)
- Source: Codeunit90.txt:3504
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True
    - Unresolved incoming values: TempVATAmountLine."Line Amount", TempVATAmountLine."Invoice Discount Amount"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: Codeunit90.txt:3521
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Codeunit90.txt:3537
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: Codeunit90.txt:3538
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine."VAT Base" = 0
- Source: Codeunit90.txt:3549
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: TempVATAmountLine."VAT Base"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: Codeunit90.txt:3557
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 2: IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 3: IF (PurchLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.DividePrepmtAmountLCY

IF condition: FINDSET
- Source: Codeunit90.txt:5417
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Codeunit90.txt:4677
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.InsertedPrepmtVATBaseToDeduct

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit90.txt:5397
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.InvoiceRounding

IF condition: InvoiceRoundingAmount <> 0
- Source: Codeunit90.txt:3691
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvoiceRoundingAmount := -ROUND(           TotalPurchLine."Amount Including VAT" -           ROUND(             TotalPurchLine."Amount Including VAT",             Currency."Invoice Rounding Precision",             Currency.InvoiceRoundingDirection),           Curr… (source line 3683)
      - Upstream TotalPurchLine."Amount Including VAT" has no tracked assignment on this path
      - Upstream Currency."Invoice Rounding Precision" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseTempData
- Source: Codeunit90.txt:3698
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True
    - Unresolved incoming values: UseTempData
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit90.txt:3707
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Codeunit90.txt:3711
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 3: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.MAX

IF condition: number1 > number2
- Source: Codeunit90.txt:6019
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: number1, number2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.RoundAmount

IF condition: "Units per Parcel" > 0
- Source: Codeunit90.txt:3581
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: Codeunit90.txt:3588
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Posting Date" = 0D
- Source: Codeunit90.txt:3589
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Posting Date"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: PurchHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::" "
- Source: Codeunit90.txt:3604
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True
    - Unresolved incoming values: Type
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True
    - Unresolved incoming values: Type
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = False
    - Unresolved incoming values: Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("No." <> '')
- Source: Codeunit90.txt:3605
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoVAT
- Source: Codeunit90.txt:3618
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (PurchHeader."Currency Code" <> '') = True -> IF (PurchHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.TestGetRcptPPmtAmtToDeduct

IF condition: PurchLine2.ISEMPTY
- Source: Codeunit90.txt:5819
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine2.FINDSET
- Source: Codeunit90.txt:5823
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True
    - Unresolved incoming values: PurchLine2.FINDSET
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False
    - Unresolved incoming values: PurchLine2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPurchRcptLine.INSERT
- Source: Codeunit90.txt:5829
- Table field references:
  - TempPurchRcptLine.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = True
    - Unresolved incoming values: TempPurchRcptLine.INSERT
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (PurchLine2.FINDSET) = True
    - Unresolved incoming values: TempPurchRcptLine.INSERT
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = False
    - Unresolved incoming values: TempPurchRcptLine.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLine."Order Line No.")
- Source: Codeunit90.txt:5831
- Table field references:
  - PurchLine2 -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - PurchRcptLine -> Table 121 (Purch. Rcpt. Line).Order No. [Field 65, Code20]
  - PurchRcptLine -> Table 121 (Purch. Rcpt. Line).Order Line No. [Field 66, Integer]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True
    - Unresolved incoming values: PurchLine2."Document Type", PurchRcptLine."Order No.", PurchRcptLine."Order Line No."
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True
    - Unresolved incoming values: PurchLine2."Document Type", PurchRcptLine."Order No.", PurchRcptLine."Order Line No."
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = False -> IF (TempPurchRcptLine.INSERT) = True
    - Unresolved incoming values: PurchLine2."Document Type", PurchRcptLine."Order No.", PurchRcptLine."Order Line No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPurchLine3.FINDSET
- Source: Codeunit90.txt:5846
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True
    - Unresolved incoming values: TempPurchLine3.FINDSET
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True
    - Unresolved incoming values: TempPurchLine3.FINDSET
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = False -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True
    - Unresolved incoming values: TempPurchLine3.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct
- Source: Codeunit90.txt:5855
- Table field references:
  - TempTotalPurchLine -> Table 39 (Purchase Line).Prepmt Amt to Deduct [Field 121, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = False -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True
    - Unresolved incoming values: TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempTotalPurchLine."Qty. to Invoice" = PurchLine2.Quantity - PurchLine2."Quantity Invoiced") AND                    (TempTotalPurchLine."Prepmt Amt to Deduct" <> MaxAmtToDeduct)
- Source: Codeunit90.txt:5858
- Table field references:
  - TempTotalPurchLine -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - PurchLine2 -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
  - TempTotalPurchLine -> Table 39 (Purchase Line).Prepmt Amt to Deduct [Field 121, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True -> IF (TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalPurchLine."Qty. to Invoice", PurchLine2.Quantity, PurchLine2."Quantity Invoiced", TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 2: IF (PurchLine2.ISEMPTY) = False -> IF (PurchLine2.FINDSET) = True -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True -> IF (TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalPurchLine."Qty. to Invoice", PurchLine2.Quantity, PurchLine2."Quantity Invoiced", TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - Incoming path 3: IF (PurchLine2.ISEMPTY) = True -> IF (PurchLine2.FINDSET) = False -> IF (TempPurchRcptLine.INSERT) = True -> IF (NOT TempTotalPurchLine.GET(PurchLine2."Document Type"::Order,PurchRcptLine."Order No.",PurchRcptLin…) = True -> IF (TempPurchLine3.FINDSET) = True -> IF (TempTotalPurchLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) = True
    - Unresolved incoming values: TempTotalPurchLine."Qty. to Invoice", PurchLine2.Quantity, PurchLine2."Quantity Invoiced", TempTotalPurchLine."Prepmt Amt to Deduct", MaxAmtToDeduct
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.CalcTotalAmtToAssign

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:4986
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.CreateTempJobJnlLine

IF condition: Type = Type::"G/L Account"
- Source: Table39.txt:4547
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GetPrices
- Source: Table39.txt:4556
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::"G/L Account") = True
    - Unresolved incoming values: GetPrices
  - Incoming path 2: IF (Type = Type::"G/L Account") = False
    - Unresolved incoming values: GetPrices
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xRec."Line No." <> 0
- Source: Table39.txt:4557
- Table field references:
  - xRec.Line No.: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::"G/L Account") = True -> IF (NOT GetPrices) = True
    - Unresolved incoming values: xRec."Line No."
  - Incoming path 2: IF (Type = Type::"G/L Account") = False -> IF (NOT GetPrices) = True
    - Unresolved incoming values: xRec."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetDate

IF condition: PurchHeader."Posting Date" <> 0D
- Source: Table39.txt:3356
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Posting Date [Field 20, Date]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Table39.txt:4321
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetItem

IF condition: Item."No." <> "No."
- Source: Table39.txt:2938
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetOverheadRateFCY

IF condition: "Prod. Order No." = ''
- Source: Table39.txt:4298
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetPurchHeader

IF condition: ("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")
- Source: Table39.txt:2923
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
  - PurchHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" = ''
- Source: Table39.txt:2925
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Document Type" <> PurchHeader."Document Type") OR ("Document No." <> PurchHeader."No.")) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetPurchSetup

IF condition: NOT PurchSetupRead
- Source: Table39.txt:4328
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetSKU

IF condition: (SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Variant Code" = "Variant Code")
- Source: Table39.txt:3461
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Location Code [Field 3, Code10]
  - SKU -> Table 5700 (Stockkeeping Unit).Item No. [Field 1, Code20]
  - SKU -> Table 5700 (Stockkeeping Unit).Variant Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SKU."Location Code", SKU."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKU.GET("Location Code","No.","Variant Code")
- Source: Table39.txt:3466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Va…) = True
  - Incoming path 2: IF ((SKU."Location Code" = "Location Code") AND          (SKU."Item No." = "No.") AND          (SKU."Va…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.InitOutstandingAmount

IF condition: Quantity = 0
- Source: Table39.txt:2746
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader.Status = PurchHeader.Status::Released
- Source: Table39.txt:2756
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Status [Field 120, Option]
- Option member: Status::Released - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False
    - Unresolved incoming values: PurchHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: Table39.txt:2759
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: Table39.txt:2762
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = False -> IF (PurchHeader."Prices Including VAT") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: Table39.txt:2763
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = False -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table39.txt:2784
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = True
  - Incoming path 2: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = False -> IF (PurchHeader."Prices Including VAT") = True
  - Incoming path 3: IF (Quantity = 0) = False -> IF (PurchHeader.Status = PurchHeader.Status::Released) = False -> IF (PurchHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF ("Use Tax") = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateJobPrices

IF condition: "Receipt No." = ''
- Source: Table39.txt:4581
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateSalesCost

CASE condition: TRUE
- Source: Table39.txt:3254
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                SalesOrderLine.GET(                  SalesOrderLine."Document Type"::Order,                  "Special Order Sales No.",                  "Special Order Sales Line No.")
- Source: Table39.txt:3264
- Table field references:
  - SalesOrderLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ("Special Order Sales Line No." <> 0)
    - Unresolved incoming values: SalesOrderLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InvoiceRoundingDirection

CASE condition: "Invoice Rounding Type"
- Source: Table4.txt:363
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 461.InsertInvLineBuffer

IF condition: FIND
- Source: Table461.txt:111
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.ReadLines

IF condition: LanguageCode = ''
- Source: Codeunit378.txt:448
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:450
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:454
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:457
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExtTextLine.FIND('-')
- Source: Codeunit378.txt:466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - Incoming path 2: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = False
  - Incoming path 3: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.Code

IF condition: GenJnlCheckLine.DateNotAllowed("Posting Date")
- Source: Codeunit444.txt:105
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)
- Source: Codeunit444.txt:108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True
    - Unresolved incoming values: PurchHeader, DocumentType
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False
    - Unresolved incoming values: PurchHeader, DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Pay-to Vendor No." <> "Buy-from Vendor No."
- Source: Codeunit444.txt:114
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True
  - Incoming path 3: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: Codeunit444.txt:120
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment No." = ''
- Source: Codeunit444.txt:125
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = False -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = False -> CASE DocumentType IN (DocumentType::Invoice)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt. Cr. Memo No." = ''
- Source: Codeunit444.txt:138
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = False -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = False -> CASE DocumentType IN (DocumentType::"Credit Memo")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt. Posting Description" <> ''
- Source: Codeunit444.txt:161
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = True
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = False
  - Incoming path 3: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE DocumentType IN (DocumentType::"Credit Memo") -> IF ("Prepmt. Cr. Memo No." = '') = True
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Ext. Doc. No. Mandatory"
- Source: Codeunit444.txt:170
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Ext. Doc. No. Mandatory [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = True -> IF ("Prepmt. Posting Description" <> '') = True
    - Unresolved incoming values: PurchSetup."Ext. Doc. No. Mandatory"
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = False -> IF ("Prepmt. Posting Description" <> '') = True
    - Unresolved incoming values: PurchSetup."Ext. Doc. No. Mandatory"
  - Incoming path 3: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE DocumentType IN (DocumentType::"Credit Memo") -> IF ("Prepmt. Cr. Memo No." = '') = True -> IF ("Prepmt. Posting Description" <> '') = True
    - Unresolved incoming values: PurchSetup."Ext. Doc. No. Mandatory"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: Codeunit444.txt:172
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Ext. Doc. No. Mandatory"
- Source: Codeunit444.txt:183
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Ext. Doc. No. Mandatory [Field 8, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = False -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = False -> CASE  -> CASE DocumentType IN (DocumentType::"Credit Memo")
    - Unresolved incoming values: PurchSetup."Ext. Doc. No. Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Copy Comments Order to Invoice"
- Source: Codeunit444.txt:195
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Copy Comments Order to Invoice [Field 23, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> CASE  -> CASE 
    - Unresolved incoming values: PurchSetup."Copy Comments Order to Invoice"
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE 
    - Unresolved incoming values: PurchSetup."Copy Comments Order to Invoice"
  - Incoming path 3: CASE 
    - Unresolved incoming values: PurchSetup."Copy Comments Order to Invoice"
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit444.txt:198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE 
    - Unresolved incoming values: DocumentType
  - Incoming path 2: CASE 
    - Unresolved incoming values: DocumentType
  - Incoming path 3: IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE  -> CASE  -> IF (PurchSetup."Copy Comments Order to Invoice") = True -> CASE 
    - Unresolved incoming values: DocumentType
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempPurchLines.ISEMPTY
- Source: Codeunit444.txt:200
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(PurchHeader,DocumentType)) = True -> IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE  -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: TempPurchLines.ISEMPTY
  - Incoming path 2: CASE  -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: TempPurchLines.ISEMPTY
  - Incoming path 3: IF ("Pay-to Vendor No." <> "Buy-from Vendor No.") = True -> CASE  -> CASE  -> IF (PurchSetup."Copy Comments Order to Invoice") = True -> CASE  -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: TempPurchLines.ISEMPTY
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtInvBuffer."Line No." <> 0
- Source: Codeunit444.txt:214
- Table field references:
  - PrepmtInvBuffer -> Table 461 (Prepayment Inv. Line Buffer).Line No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer."Line No."
  - Incoming path 2: CASE 
    - Unresolved incoming values: PrepmtInvBuffer."Line No."
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer."Line No."
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: Codeunit444.txt:218
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Codeunit444.txt:244
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE  -> IF (PrepmtInvBuffer."Line No." <> 0) = True -> CASE  -> CASE 
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtInvBuffer."VAT Calculation Type" = PrepmtInvBuffer."VAT Calculation Type"::"Reverse Charge VAT"
- Source: Codeunit444.txt:260
- Table field references:
  - PrepmtInvBuffer -> Table 461 (Prepayment Inv. Line Buffer).VAT Calculation Type [Field 10, Option]
- Option member: VAT Calculation Type::Reverse Charge VAT - resolved; allowed values: Normal VAT, Reverse Charge VAT, Full VAT, Sales Tax
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Currency Code" = '') = True -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer."VAT Calculation Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: PrepmtInvBuffer."VAT Calculation Type"
  - Incoming path 3: CASE  -> CASE  -> IF ("Currency Code" = '') = True -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer."VAT Calculation Type"
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrepmtInvBuffer.Adjustment
- Source: Codeunit444.txt:288
- Table field references:
  - PrepmtInvBuffer -> Table 461 (Prepayment Inv. Line Buffer).Adjustment [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PrepmtInvBuffer.Adjustment
  - Incoming path 2: CASE 
    - Unresolved incoming values: PrepmtInvBuffer.Adjustment
  - Incoming path 3: CASE 
    - Unresolved incoming values: PrepmtInvBuffer.Adjustment
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Codeunit444.txt:341
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocumentType = DocumentType::Invoice) OR            CalcPmtDiscOnCrMemos
- Source: Codeunit444.txt:355
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Currency Code" = '') = True -> CASE 
    - Unresolved incoming values: DocumentType, CalcPmtDiscOnCrMemos
  - Incoming path 2: CASE 
    - Unresolved incoming values: DocumentType, CalcPmtDiscOnCrMemos
  - Incoming path 3: CASE 
    - Unresolved incoming values: DocumentType, CalcPmtDiscOnCrMemos
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." <> ''
- Source: Codeunit444.txt:370
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = GenJnlLine."Document Type"::"Credit Memo"
- Source: Codeunit444.txt:383
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Type [Field 6, Option]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Bal. Account No." <> '') = True
    - Unresolved incoming values: GenJnlLine."Document Type"
  - Incoming path 2: CASE  -> IF ("Bal. Account No." <> '') = True
    - Unresolved incoming values: GenJnlLine."Document Type"
  - Incoming path 3: CASE  -> IF ("Bal. Account No." <> '') = True
    - Unresolved incoming values: GenJnlLine."Document Type"
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account Type" = "Bal. Account Type"::"Bank Account"
- Source: Codeunit444.txt:389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VendLedgEntry.Amount = 0
- Source: Codeunit444.txt:400
- Table field references:
  - VendLedgEntry -> Table 25 (Vendor Ledger Entry).Amount [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: VendLedgEntry.Amount
  - Incoming path 2: CASE 
    - Unresolved incoming values: VendLedgEntry.Amount
  - Incoming path 3: CASE 
    - Unresolved incoming values: VendLedgEntry.Amount
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Codeunit444.txt:406
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status <> Status::"Pending Prepayment"
- Source: Codeunit444.txt:423
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: CASE 
    - Unresolved incoming values: Status
  - 104 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5402.GetQtyPerUnitOfMeasure

IF condition: UnitOfMeasureCode IN [Item."Base Unit of Measure",'']
- Source: Codeunit5402.txt:25
- Table field references:
  - Item -> Table 27 (Item).Base Unit of Measure [Field 8, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UnitOfMeasureCode, Item."Base Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."No." <> ItemUnitOfMeasure."Item No.") OR          (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)
- Source: Codeunit5402.txt:27
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) = True
    - Unresolved incoming values: Item."No.", ItemUnitOfMeasure."Item No.", UnitOfMeasureCode, ItemUnitOfMeasure.Code
  - Incoming path 2: IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) = False
    - Unresolved incoming values: Item."No.", ItemUnitOfMeasure."Item No.", UnitOfMeasureCode, ItemUnitOfMeasure.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.AdjustInvLineWith100PctPrepmt

IF condition: PurchInvoiceLine."Prepayment %" = 100
- Source: Codeunit90.txt:5872
- Table field references:
  - PurchInvoiceLine -> Table 39 (Purchase Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchInvoiceLine."Prepayment %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTotalPurchLine."Qty. to Invoice" = PurchOrderLine.Quantity - PurchOrderLine."Quantity Invoiced"
- Source: Codeunit90.txt:5875
- Table field references:
  - TempTotalPurchLine -> Table 39 (Purchase Line).Qty. to Invoice [Field 17, Decimal]
  - PurchOrderLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
  - PurchOrderLine -> Table 39 (Purchase Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchInvoiceLine."Prepayment %" = 100) = True
    - Unresolved incoming values: TempTotalPurchLine."Qty. to Invoice", PurchOrderLine.Quantity, PurchOrderLine."Quantity Invoiced"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DiffAmtToDeduct <> 0
- Source: Codeunit90.txt:5878
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchInvoiceLine."Prepayment %" = 100) = True -> IF (TempTotalPurchLine."Qty. to Invoice" = PurchOrderLine.Quantity - PurchOrderLine."Quantity Invoiced") = True
    - DiffAmtToDeduct := PurchOrderLine."Prepmt. Amt. Inv." - PurchOrderLine."Prepmt Amt Deducted" - TempTotalPurchLine."Prepmt Amt to Deduct" (source line 5876)
      - Upstream PurchOrderLine."Prepmt. Amt. Inv." has no tracked assignment on this path
      - Upstream PurchOrderLine."Prepmt Amt Deducted" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetQtyToInvoice

IF condition: PurchHeader.Receive
- Source: Codeunit90.txt:5528
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Receive [Field 57, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader.Receive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > AllowedQtyToInvoice
- Source: Codeunit90.txt:5530
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader.Receive) = True
    - AllowedQtyToInvoice := AllowedQtyToInvoice + "Qty. to Receive" (source line 5529)
      - Depends on AllowedQtyToInvoice assigned AllowedQtyToInvoice + "Qty. to Receive" at line 5529
  - Incoming path 2: IF (PurchHeader.Receive) = False
    - Unresolved incoming values: AllowedQtyToInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.UpdatePrepmtAmountInvBuf

IF condition: FINDSET(TRUE)
- Source: Codeunit90.txt:5443
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtLCYToFCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:136
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: Table330.txt:141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: Table330.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF ("Relational Currency Code" = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FixExchangeRateAmt
- Source: Table330.txt:154
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: Table330.txt:164
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.VATExchangeAmtFCYToLCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:581
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.DateNotAllowed

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: Codeunit11.txt:383
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: USERID <> ''
- Source: Codeunit11.txt:384
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(USERID)
- Source: Codeunit11.txt:385
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: Codeunit11.txt:389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True
    - AllowPostingFrom := UserSetup."Allow Posting From" (source line 386)
      - Upstream UserSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := UserSetup."Allow Posting To" (source line 387)
      - Upstream UserSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllowPostingTo = 0D
- Source: Codeunit11.txt:394
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 3: IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (USERID <> '') = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 392)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDefaultDimID

IF condition: InheritFromDimSetID > 0
- Source: Codeunit408.txt:583
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InheritFromDimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimSetEntry0.FINDSET
- Source: Codeunit408.txt:587
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True
    - Unresolved incoming values: TempDimSetEntry0.FINDSET
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False
    - Unresolved incoming values: TempDimSetEntry0.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FINDSET
- Source: Codeunit408.txt:604
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False
    - Unresolved incoming values: DefaultDim.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempDimBuf2.FINDFIRST
- Source: Codeunit408.txt:608
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True
    - Unresolved incoming values: TempDimBuf2.FINDFIRST
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True
    - Unresolved incoming values: TempDimBuf2.FINDFIRST
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True
    - Unresolved incoming values: TempDimBuf2.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")
- Source: Codeunit408.txt:616
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False
    - Unresolved incoming values: SourceCode, DefaultDim."Table ID"
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False
    - Unresolved incoming values: SourceCode, DefaultDim."Table ID"
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False
    - Unresolved incoming values: SourceCode, DefaultDim."Table ID"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")
- Source: Codeunit408.txt:617
- Table field references:
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Table ID [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True
    - TempDimBuf2."Table ID" := InheritFromTableNo (source line 590)
      - Upstream InheritFromTableNo has no tracked assignment on this path
    - Unresolved incoming values: SourceCode
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True
    - TempDimBuf2."Table ID" := InheritFromTableNo (source line 590)
      - Upstream InheritFromTableNo has no tracked assignment on this path
    - Unresolved incoming values: SourceCode
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True
    - TempDimBuf2."Table ID" := InheritFromTableNo (source line 590)
      - Upstream InheritFromTableNo has no tracked assignment on this path
    - Unresolved incoming values: SourceCode
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDimPriority1.Priority < DefaultDimPriority2.Priority
- Source: Codeunit408.txt:618
- Table field references:
  - DefaultDimPriority1 -> Table 354 (Default Dimension Priority).Priority [Field 4, Integer]
  - DefaultDimPriority2 -> Table 354 (Default Dimension Priority).Priority [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True -> IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) = True
    - Unresolved incoming values: DefaultDimPriority1.Priority, DefaultDimPriority2.Priority
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True -> IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) = True
    - Unresolved incoming values: DefaultDimPriority1.Priority, DefaultDimPriority2.Priority
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = False -> IF (DefaultDimPriority1.GET(SourceCode,DefaultDim."Table ID")) = True -> IF (DefaultDimPriority2.GET(SourceCode,TempDimBuf2."Table ID")) = True
    - Unresolved incoming values: DefaultDimPriority1.Priority, DefaultDimPriority2.Priority
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[1] = TempDimBuf2."Dimension Code"
- Source: Codeunit408.txt:634
- Table field references:
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetupShortcutDimCode[2] = TempDimBuf2."Dimension Code"
- Source: Codeunit408.txt:636
- Table field references:
  - TempDimBuf2 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True -> IF (GLSetupShortcutDimCode[1] = TempDimBuf2."Dimension Code") = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 2: IF (InheritFromDimSetID > 0) = False -> IF (TempDimSetEntry0.FINDSET) = True -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True -> IF (GLSetupShortcutDimCode[1] = TempDimBuf2."Dimension Code") = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - Incoming path 3: IF (InheritFromDimSetID > 0) = True -> IF (TempDimSetEntry0.FINDSET) = False -> IF (DefaultDim.FINDSET) = True -> IF (NOT TempDimBuf2.FINDFIRST) = True -> IF (GLSetupShortcutDimCode[1] = TempDimBuf2."Dimension Code") = True
    - TempDimBuf2."Dimension Code" := DefaultDim."Dimension Code" (source line 612)
      - Upstream DefaultDim."Dimension Code" has no tracked assignment on this path
    - Unresolved incoming values: GLSetupShortcutDimCode
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf2.FINDSET
- Source: Codeunit408.txt:644
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TempDimBuf2.FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempDimBuf2.FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempDimBuf2.FINDSET
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.AdjustInvLineBuffers

IF condition: ABS(VATAdjustment[VAT::Base]) > GLSetup."Amount Rounding Precision"
- Source: Codeunit444.txt:487
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATAdjustment, VAT, GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAdjustment[VAT::Base] <> 0) OR (VATAdjustment[VAT::Amount] <> 0)
- Source: Codeunit444.txt:490
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(VATAdjustment[VAT::Base]) > GLSetup."Amount Rounding Precision") = False
    - Unresolved incoming values: VATAdjustment, VAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.CheckDim

IF condition: PurchLine.FIND('-')
- Source: Codeunit444.txt:1216
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.CheckOpenPrepaymentLines

IF condition: FIND('-')
- Source: Codeunit444.txt:437
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.CompressInvLineBuffer

IF condition: PurchHeader."Compress Prepayment"
- Source: Codeunit444.txt:1153
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Compress Prepayment [Field 136, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Compress Prepayment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND
- Source: Codeunit444.txt:1161
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Compress Prepayment") = True
    - Unresolved incoming values: FIND
  - Incoming path 2: IF (PurchHeader."Compress Prepayment") = False
    - Unresolved incoming values: FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.CopyCommentLines

IF condition: FIND('-')
- Source: Codeunit444.txt:1278
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToDocType
- Source: Codeunit444.txt:1281
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.GetCalcPmtDiscOnCrMemos

IF condition: PrepmtPmtTermsCode = ''
- Source: Codeunit444.txt:1530
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PrepmtPmtTermsCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.GetPrepmtAccNo

IF condition: (GenBusPostingGroup <> GenPostingSetup."Gen. Bus. Posting Group") OR          (GenProdPostingGroup <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: Codeunit444.txt:590
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenBusPostingGroup, GenPostingSetup."Gen. Bus. Posting Group", GenProdPostingGroup, GenPostingSetup."Gen. Prod. Posting Group"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.GetPurchLinesToDeduct

IF condition: PurchLine.FINDSET
- Source: Codeunit444.txt:1408
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.InsertExtendedText

IF condition: TempExtTextLine.FIND('-')
- Source: Codeunit444.txt:1304
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.InsertPurchCrMemoHeader

IF condition: ("Prepmt. Payment Terms Code" <> '') AND NOT CalcPmtDiscOnCrMemos
- Source: Codeunit444.txt:1507
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcPmtDiscOnCrMemos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.InsertPurchCrMemoLine

IF condition: PurchHeader."Prices Including VAT"
- Source: Codeunit444.txt:1596
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.InsertPurchInvLine

IF condition: PurchHeader."Prices Including VAT"
- Source: Codeunit444.txt:1554
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.UpdatePurchaseDocument

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit444.txt:1436
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.FINDSET(TRUE)
- Source: Codeunit444.txt:1440
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine.FINDSET(TRUE)
- Source: Codeunit444.txt:1456
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True -> IF (PurchLine.FINDSET(TRUE)) = True
  - Incoming path 2: IF (DocumentType = DocumentType::Invoice) = True -> IF (PurchLine.FINDSET(TRUE)) = False
  - Incoming path 3: IF (DocumentType = DocumentType::Invoice) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Codeunit444.txt:1459
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True -> IF (PurchLine.FINDSET(TRUE)) = True -> IF (PurchLine.FINDSET(TRUE)) = True
  - Incoming path 2: IF (DocumentType = DocumentType::Invoice) = True -> IF (PurchLine.FINDSET(TRUE)) = False -> IF (PurchLine.FINDSET(TRUE)) = True
  - Incoming path 3: IF (DocumentType = DocumentType::Invoice) = False -> IF (PurchLine.FINDSET(TRUE)) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 23.CheckBlockedVendOnDocs

IF condition: Vend2.Blocked = Vend2.Blocked::All
- Source: Table23.txt:1076
- Table field references:
  - Vend2 -> Table 23 (Vendor).Blocked [Field 39, Option]
- Option member: Blocked::All - unverified; allowed values: [, Payment, All]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Vend2.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 296 — Reminder Line | DELETE | 1 | 0 |
| Table 303 — Finance Charge Memo Line | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 37 — Sales Line | DELETE | 1 | 0 |
| Table 39 — Purchase Line | DELETE | 2 | 0 |
| Table 5902 — Service Line | DELETE | 1 | 0 |
| Table 224 — Order Address | DELETEALL | 1 | 0 |
| Table 280 — Extended Text Line | DELETEALL | 1 | 0 |
| Table 288 — Vendor Bank Account | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 3 | 0 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | DELETEALL | 2 | 0 |
| Table 39 — Purchase Line | DELETEALL | 2 | 0 |
| Table 43 — Purch. Comment Line | DELETEALL | 2 | 0 |
| Table 460 — Purchase Prepayment % | DELETEALL | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | DELETEALL | 2 | 0 |
| Table 480 — Dimension Set Entry | DELETEALL | 1 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | DELETEALL | 1 | 1 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5765 — Warehouse Request | DELETEALL | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | DELETEALL | 3 | 0 |
| Table 7012 — Purchase Price | DELETEALL | 1 | 0 |
| Table 7014 — Purchase Line Discount | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 1 | 0 |
| Table 99 — Item Vendor | DELETEALL | 1 | 0 |
| Table 110 — Sales Shipment Header | INSERT | 1 | 0 |
| Table 111 — Sales Shipment Line | INSERT | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | INSERT | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | INSERT | 2 | 0 |
| Table 122 — Purch. Inv. Header | INSERT | 4 | 0 |
| Table 123 — Purch. Inv. Line | INSERT | 5 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | INSERT | 4 | 0 |
| Table 125 — Purch. Cr. Memo Line | INSERT | 5 | 0 |
| Table 17 — G/L Entry | INSERT | 1 | 0 |
| Table 21 — Cust. Ledger Entry | INSERT | 1 | 0 |
| Table 25 — Vendor Ledger Entry | INSERT | 1 | 0 |
| Table 254 — VAT Entry | INSERT | 4 | 0 |
| Table 271 — Bank Account Ledger Entry | INSERT | 1 | 0 |
| Table 272 — Check Ledger Entry | INSERT | 1 | 0 |
| Table 280 — Extended Text Line | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 3 | 0 |
| Table 296 — Reminder Line | INSERT | 1 | 0 |
| Table 303 — Finance Charge Memo Line | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 1 | 0 |
| Table 352 — Default Dimension | INSERT | 1 | 0 |
| Table 37 — Sales Line | INSERT | 1 | 0 |
| Table 38 — Purchase Header | INSERT | 2 | 0 |
| Table 39 — Purchase Line | INSERT | 8 | 0 |
| Table 43 — Purch. Comment Line | INSERT | 2 | 0 |
| Table 44 — Sales Comment Line | INSERT | 1 | 0 |
| Table 45 — G/L Register | INSERT | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | INSERT | 1 | 0 |
| Table 480 — Dimension Set Entry | INSERT | 2 | 0 |
| Table 50028 — G/L Entry Comment Line | INSERT | 1 | 1 |
| Table 5637 — FA G/L Posting Buffer | INSERT | 1 | 0 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 6507 — Item Entry Relation | INSERT | 3 | 0 |
| Table 6508 — Value Entry Relation | INSERT | 1 | 0 |
| Table 6650 — Return Shipment Header | INSERT | 2 | 0 |
| Table 6651 — Return Shipment Line | INSERT | 2 | 0 |
| Table 122 — Purch. Inv. Header | MODIFY | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | MODIFY | 1 | 0 |
| Table 17 — G/L Entry | MODIFY | 1 | 1 |
| Table 21 — Cust. Ledger Entry | MODIFY | 3 | 0 |
| Table 25 — Vendor Ledger Entry | MODIFY | 3 | 0 |
| Table 254 — VAT Entry | MODIFY | 1 | 0 |
| Table 272 — Check Ledger Entry | MODIFY | 1 | 0 |
| Table 290 — VAT Amount Line | MODIFY | 5 | 0 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 336 — Tracking Specification | MODIFY | 1 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 2 | 0 |
| Table 37 — Sales Line | MODIFY | 5 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | MODIFY | 1 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | MODIFY | 1 | 0 |
| Table 39 — Purchase Line | MODIFY | 12 | 0 |
| Table 413 — IC Partner | MODIFY | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | MODIFY | 1 | 0 |
| Table 45 — G/L Register | MODIFY | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | MODIFY | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | MODIFY | 4 | 0 |
| Table 6651 — Return Shipment Line | MODIFY | 1 | 0 |
| Table 7012 — Purchase Price | MODIFY | 1 | 0 |
| Table 5940 — Service Item | MODIFYALL | 1 | 0 |
| Table 1003 — Job Planning Line | READ | 9 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 1108 — Cost Accounting Setup | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 1 | 0 |
| Table 112 — Sales Invoice Header | READ | 1 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 1 | 1 |
| Table 121 — Purch. Rcpt. Line | READ | 18 | 0 |
| Table 122 — Purch. Inv. Header | READ | 4 | 0 |
| Table 14 — Location | READ | 7 | 1 |
| Table 15 — G/L Account | READ | 19 | 0 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 17 — G/L Entry | READ | 5 | 1 |
| Table 18 — Customer | READ | 7 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 30 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 224 — Order Address | READ | 1 | 0 |
| Table 23 — Vendor | READ | 15 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 24 — Vendor Invoice Disc. | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 5 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 52 | 0 |
| Table 252 — General Posting Setup | READ | 10 | 0 |
| Table 254 — VAT Entry | READ | 54 | 0 |
| Table 27 — Item | READ | 14 | 0 |
| Table 270 — Bank Account | READ | 1 | 0 |
| Table 272 — Check Ledger Entry | READ | 11 | 0 |
| Table 277 — Bank Account Posting Group | READ | 1 | 0 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 288 — Vendor Bank Account | READ | 4 | 0 |
| Table 290 — VAT Amount Line | READ | 10 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 5 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 15 | 1 |
| Table 313 — Inventory Setup | READ | 3 | 1 |
| Table 319 — Tax Area Line | READ | 12 | 0 |
| Table 32 — Item Ledger Entry | READ | 13 | 0 |
| Table 320 — Tax Jurisdiction | READ | 8 | 0 |
| Table 322 — Tax Detail | READ | 27 | 0 |
| Table 325 — VAT Posting Setup | READ | 20 | 0 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 14 | 0 |
| Table 339 — Item Application Entry | READ | 6 | 0 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 6 | 0 |
| Table 37 — Sales Line | READ | 24 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 14 | 0 |
| Table 38 — Purchase Header | READ | 14 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 14 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | READ | 14 | 0 |
| Table 39 — Purchase Line | READ | 241 | 1 |
| Table 4 — Currency | READ | 17 | 0 |
| Table 410 — IC G/L Account | READ | 3 | 0 |
| Table 413 — IC Partner | READ | 13 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 6 | 0 |
| Table 43 — Purch. Comment Line | READ | 14 | 0 |
| Table 436 — IC Inbox Purchase Header | READ | 6 | 0 |
| Table 44 — Sales Comment Line | READ | 4 | 0 |
| Table 45 — G/L Register | READ | 1 | 0 |
| Table 454 — Approval Entry | READ | 5 | 0 |
| Table 460 — Purchase Prepayment % | READ | 2 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | READ | 12 | 0 |
| Table 480 — Dimension Set Entry | READ | 39 | 1 |
| Table 50 — Accounting Period | READ | 6 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | READ | 12 | 1 |
| Table 5050 — Contact | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 13 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 2 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 4 | 0 |
| Table 5603 — FA Setup | READ | 2 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 2 | 1 |
| Table 5717 — Item Cross Reference | READ | 15 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5747 — Transfer Receipt Line | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 5 | 0 |
| Table 5769 — Warehouse Setup | READ | 3 | 1 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 61 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 8 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5940 — Service Item | READ | 1 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6651 — Return Shipment Line | READ | 13 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7012 — Purchase Price | READ | 6 | 0 |
| Table 7014 — Purchase Line Discount | READ | 2 | 0 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 7316 — Warehouse Receipt Header | READ | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 26 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 14 | 0 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 91 — User Setup | READ | 3 | 1 |
| Table 92 — Customer Posting Group | READ | 3 | 0 |
| Table 93 — Vendor Posting Group | READ | 6 | 0 |
| Table 97 — Comment Line | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 8 | 0 |
| Table 99 — Item Vendor | READ | 3 | 0 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 2 | 0 |
| Table 113 — Sales Invoice Line | REF | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 1 | 0 |
| Table 122 — Purch. Inv. Header | REF | 3 | 0 |
| Table 123 — Purch. Inv. Line | REF | 4 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 3 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 4 | 0 |
| Table 15 — G/L Account | REF | 8 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 16 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 23 — Vendor | REF | 12 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 1 | 0 |
| Table 38 — Purchase Header | REF | 2 | 0 |
| Table 39 — Purchase Line | REF | 21 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 4 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5600 — Fixed Asset | REF | 3 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 9 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 99000754 — Work Center | REF | 9 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 1001 — Job Task | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 8 | 0 |
| Table 15 — G/L Account | RELATION | 13 | 0 |
| Table 167 — Job | RELATION | 4 | 0 |
| Table 18 — Customer | RELATION | 2 | 1 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 23 — Vendor | RELATION | 6 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 3 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 2 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 13 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 1 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 288 — Vendor Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 4 | 0 |
| Table 321 — Tax Group | RELATION | 4 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 3 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 11 | 0 |
| Table 349 — Dimension Value | RELATION | 11 | 0 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 2 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 5 | 0 |
| Table 413 — IC Partner | RELATION | 2 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 0 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | RELATION | 1 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 2 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5626 — Maintenance | RELATION | 1 | 0 |
| Table 5628 — Insurance | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 2 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 2 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 99000754 — Work Center | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 290 — VAT Amount Line | SOURCE | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 2 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 2 | 0 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 352 — Default Dimension | VALIDATE | 5 | 0 |
| Table 37 — Sales Line | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 10 | 0 |
| Table 1003 — Job Planning Line | VAR | 3 | 0 |
| Table 1053 — Line Fee Note on Report Hist. | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 3 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 3 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 1 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 1 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 11 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 8 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 8 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 3 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 5 | 0 |
| Table 15 — G/L Account | VAR | 13 | 0 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 17 — G/L Entry | VAR | 25 | 0 |
| Table 18 — Customer | VAR | 7 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 14 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 224 — Order Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 17 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 24 — Vendor Invoice Disc. | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 4 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 19 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 5 | 0 |
| Table 253 — G/L Entry - VAT Entry Link | VAR | 2 | 0 |
| Table 254 — VAT Entry | VAR | 23 | 0 |
| Table 27 — Item | VAR | 11 | 0 |
| Table 270 — Bank Account | VAR | 1 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 3 | 0 |
| Table 272 — Check Ledger Entry | VAR | 3 | 0 |
| Table 277 — Bank Account Posting Group | VAR | 1 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 288 — Vendor Bank Account | VAR | 2 | 0 |
| Table 290 — VAT Amount Line | VAR | 15 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 3 — Payment Terms | VAR | 2 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 5 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 10 | 1 |
| Table 313 — Inventory Setup | VAR | 3 | 1 |
| Table 318 — Tax Area | VAR | 1 | 0 |
| Table 319 — Tax Area Line | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 4 | 0 |
| Table 320 — Tax Jurisdiction | VAR | 8 | 0 |
| Table 322 — Tax Detail | VAR | 4 | 0 |
| Table 325 — VAT Posting Setup | VAR | 19 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 8 | 0 |
| Table 336 — Tracking Specification | VAR | 7 | 0 |
| Table 337 — Reservation Entry | VAR | 7 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 4 | 0 |
| Table 37 — Sales Line | VAR | 9 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 11 | 0 |
| Table 38 — Purchase Header | VAR | 56 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 11 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 382 — CV Ledger Entry Buffer | VAR | 50 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 35 | 0 |
| Table 39 — Purchase Line | VAR | 138 | 0 |
| Table 4 — Currency | VAR | 30 | 0 |
| Table 410 — IC G/L Account | VAR | 3 | 0 |
| Table 413 — IC Partner | VAR | 6 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 6 | 0 |
| Table 436 — IC Inbox Purchase Header | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 3 | 0 |
| Table 45 — G/L Register | VAR | 4 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 460 — Purchase Prepayment % | VAR | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | VAR | 30 | 0 |
| Table 480 — Dimension Set Entry | VAR | 3 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 3 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | VAR | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 3 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 0 |
| Table 5603 — FA Setup | VAR | 2 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5637 — FA G/L Posting Buffer | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 1 |
| Table 5717 — Item Cross Reference | VAR | 5 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5747 — Transfer Receipt Line | VAR | 2 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 3 | 1 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 9 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 5 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 6507 — Item Entry Relation | VAR | 4 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 4 | 0 |
| Table 6651 — Return Shipment Line | VAR | 5 | 0 |
| Table 6661 — Return Receipt Line | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7012 — Purchase Price | VAR | 2 | 0 |
| Table 7014 — Purchase Line Discount | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 7311 — Warehouse Journal Line | VAR | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 1 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 780 — Certificate of Supply | VAR | 2 | 0 |
| Table 80 — Gen. Journal Template | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 112 | 0 |
| Table 83 — Item Journal Line | VAR | 8 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 2 | 1 |
| Table 92 — Customer Posting Group | VAR | 7 | 0 |
| Table 93 — Vendor Posting Group | VAR | 10 | 0 |
| Table 97 — Comment Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 8 | 0 |
| Table 99 — Item Vendor | VAR | 3 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 1 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 2 | 0 |
| Table 122 — Purch. Inv. Header | WRITE | 5 | 0 |
| Table 123 — Purch. Inv. Line | WRITE | 5 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | WRITE | 5 | 0 |
| Table 125 — Purch. Cr. Memo Line | WRITE | 5 | 0 |
| Table 17 — G/L Entry | WRITE | 2 | 1 |
| Table 21 — Cust. Ledger Entry | WRITE | 4 | 0 |
| Table 224 — Order Address | WRITE | 1 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 4 | 0 |
| Table 254 — VAT Entry | WRITE | 5 | 0 |
| Table 271 — Bank Account Ledger Entry | WRITE | 1 | 0 |
| Table 272 — Check Ledger Entry | WRITE | 2 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 288 — Vendor Bank Account | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 11 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 1 | 0 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 36 — Sales Header | WRITE | 2 | 0 |
| Table 37 — Sales Line | WRITE | 7 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | WRITE | 1 | 0 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | WRITE | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 24 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 4 | 0 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
| Table 45 — G/L Register | WRITE | 2 | 0 |
| Table 460 — Purchase Prepayment % | WRITE | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | WRITE | 4 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 3 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | WRITE | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | WRITE | 1 | 1 |
| Table 5637 — FA G/L Posting Buffer | WRITE | 1 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5765 — Warehouse Request | WRITE | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 7 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 3 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6650 — Return Shipment Header | WRITE | 2 | 0 |
| Table 6651 — Return Shipment Line | WRITE | 3 | 0 |
| Table 7012 — Purchase Price | WRITE | 2 | 0 |
| Table 7014 — Purchase Line Discount | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 1 | 0 |
| Table 99 — Item Vendor | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 444.AmountToLCY | STANDARD_UNCHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 444.Code | STANDARD_UNCHANGED | Codeunit 12.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 444.Code | STANDARD_UNCHANGED | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 444.Code | STANDARD_UNCHANGED | Table 23.CheckBlockedVendOnDocs | MODIFIED_STANDARD |
| Codeunit 444.CreateDimensions | STANDARD_UNCHANGED | Codeunit 408.GetDefaultDimID | MODIFIED_STANDARD |
| Codeunit 90.CreatePrepmtLines | MODIFIED_STANDARD | Codeunit 378.PrepmtGetAnyExtText | STANDARD_UNCHANGED |
| Codeunit 90.GetCurrency | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 90.InvoiceRounding | MODIFIED_STANDARD | Table 4.InvoiceRoundingDirection | STANDARD_UNCHANGED |
| Codeunit 90.RoundAmount | CHANGED | Codeunit 90.IncrAmount | MODIFIED_STANDARD |
| Codeunit 90.RoundAmount | CHANGED | Codeunit 90.Increment | MODIFIED_STANDARD |
| Codeunit 90.RoundAmount | CHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 90.RoundAmount | CHANGED | Table 330.VATExchangeAmtFCYToLCY | ADDED |
| Codeunit 90.SumPurchLines2 | MODIFIED_STANDARD | Codeunit 90.RoundAmount | CHANGED |
| Page 403.GetVATSpecification | MODIFIED_STANDARD | Page 9401.GetTempVATAmountLine | STANDARD_UNCHANGED |
| Page 403.RefreshOnAfterGetRecord | MODIFIED_STANDARD | Codeunit 444.GetPurchLines | STANDARD_UNCHANGED |
| Page 403.RefreshOnAfterGetRecord | MODIFIED_STANDARD | Codeunit 444.SumPrepmt | STANDARD_UNCHANGED |
| Page 403.UpdateHeaderInfo | MODIFIED_STANDARD | Table 290.GetTotalAmountInclVAT | STANDARD_UNCHANGED |
| Page 403.UpdateHeaderInfo | MODIFIED_STANDARD | Table 290.GetTotalInvDiscAmount | STANDARD_UNCHANGED |
| Page 403.UpdateHeaderInfo | MODIFIED_STANDARD | Table 290.GetTotalVATAmount | STANDARD_UNCHANGED |
| Page 403.UpdateInvDiscAmount | MODIFIED_STANDARD | Page 9401.SetTempVATAmountLine | STANDARD_UNCHANGED |
| Page 403.UpdatePrepmtAmount | MODIFIED_STANDARD | Codeunit 444.GetPurchLines | STANDARD_UNCHANGED |
| Page 403.UpdatePrepmtAmount | MODIFIED_STANDARD | Codeunit 444.SumPrepmt | STANDARD_UNCHANGED |
| Page 403.UpdatePrepmtAmount | MODIFIED_STANDARD | Codeunit 444.UpdatePrepmtAmountOnPurchLines | STANDARD_UNCHANGED |
| Page 403.VATLinesDrillDown | MODIFIED_STANDARD | Page 9401.GetTempVATAmountLine | STANDARD_UNCHANGED |
| Page 403.VATLinesDrillDown | MODIFIED_STANDARD | Page 9401.InitGlobals | STANDARD_UNCHANGED |
| Page 403.VATLinesDrillDown | MODIFIED_STANDARD | Page 9401.SetTempVATAmountLine | STANDARD_UNCHANGED |
| Table 330.VATExchangeAmtFCYToLCY | ADDED | Table 330.FindCurrency | MODIFIED_STANDARD |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.ReverseCalculateTax | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.VATRoundingDirection | STANDARD_UNCHANGED |
| Table 39.GetOverheadRateFCY | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Table 39.GetPurchHeader | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 39.InitOutstandingAmount | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 39.UpdateVATOnLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |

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

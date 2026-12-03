# NAV Business Process: Page 403

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 403`
- Maximum call depth: `2`
- Procedures discovered: `50`
- CALL edges: `81`
- Procedures with condition analysis: `50`
- Table metadata loaded: `95`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 50 |
| Call edges | 81 |
| Tables referenced | 125 |
| Unresolved call targets | 0 |
| Table usage READ | 707 |
| Table usage REF | 78 |
| Table usage RELATION | 106 |
| Table usage SOURCE | 3 |
| Table usage VAR | 501 |
| Table usage WRITE | 99 |
| Source effect error | 12 |
| Source effect exit | 32 |
| Source effect record_calculation | 3 |
| Source effect record_filter | 36 |
| Source effect record_lookup | 14 |
| Source effect record_validation | 12 |
| Source effect record_write | 34 |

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
  - Evidence: `AllObjects.txt:3124792-3124794` — `ERROR(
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
  - Evidence: `AllObjects.txt:3124762` — `EXIT('2,1,' + FieldCaption);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124764` — `EXIT('2,0,' + FieldCaption);`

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
  - Evidence: `AllObjects.txt:3124800` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124801` — `EXIT(ROUND(Numerator / Denominator * 10000,1));`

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
  - Evidence: `AllObjects.txt:3124513` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124523-3124524` — `FOR i := 1 TO 3 DO BEGIN
        TempPurchLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124550` — `TempPurchLine.DELETEALL;`
- **record_calculation** — IF (Vend.GET("Pay-to Vendor No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124566` — `Vend.CALCFIELDS("Balance (LCY)")`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124570` — `TempVATAmountLine1.MODIFYALL(Modified,FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124571` — `TempVATAmountLine2.MODIFYALL(Modified,FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124572` — `TempVATAmountLine3.MODIFYALL(Modified,FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124573` — `TempVATAmountLine4.MODIFYALL(Modified,FALSE);`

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
  - Evidence: `AllObjects.txt:3124657` — `EXIT;`
- **error** — IF (InvoicedLineExists) THEN → IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124661` — `ERROR('');`
- **error** — IF (InvDiscBaseAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124669` — `ERROR(Text003,TempVATAmountLine2.FIELDCAPTION("Inv. Disc. Base Amount"));`
- **error** — IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124672-3124675` — `ERROR(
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
  - Evidence: `AllObjects.txt:3124783` — `VendInvDisc.SETRANGE(Code,InvDiscCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3124784` — `EXIT(VendInvDisc.FINDFIRST);`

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
| Table 312 | READ | 1 |
| Table 39 | READ | 4 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (FromPurchLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819358` — `ToPurchLine.INSERT;`
- **record_lookup** — IF (FromPurchLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819361` — `PurchSetup.GET;`
- **record_calculation** — IF (FromPurchLine.FIND('-')) THEN → IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819365` — `ToPurchLine.CALCSUMS("Prepmt. Amt. Incl. VAT");`
- **record_lookup** — IF (FromPurchLine.FIND('-')) THEN → IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819367` — `ToPurchLine.FINDLAST;`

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
  - Evidence: `AllObjects.txt:2819758` — `ERROR(Text017,FIELDCAPTION("Prepayment %"));`
- **error** — IF (TotalLineAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819760` — `ERROR(Text013,NewTotalPrepmtAmount);`
- **error** — IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819762` — `ERROR(Text016,TotalPrepmtAmtInv,TotalLineAmount);`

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
| Table 290 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3417260` — `NewVATAmountLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3417264` — `NewVATAmountLine.INSERT;`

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
  - Evidence: `AllObjects.txt:3417281` — `Currency.GET(CurrencyCode);`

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
  - Evidence: `AllObjects.txt:3417250` — `TempVATAmountLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3417254` — `TempVATAmountLine.INSERT;`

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
  - Evidence: `AllObjects.txt:63639` — `EXIT("Amount Including VAT");`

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
  - Evidence: `AllObjects.txt:63606` — `EXIT("Invoice Discount Amount");`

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
  - Evidence: `AllObjects.txt:63600` — `EXIT("VAT Amount");`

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
  - Evidence: `AllObjects.txt:69830` — `EXIT(Amount);`
- **exit** — IF ("Relational Currency Code" = '') ELSE → CASE (FixExchangeRateAmt) = "Fix Exchange Rate Amount"::Both → CASE ("Fix Exchange Rate Amount") = "Fix Exchange Rate Amount"::Both (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69884` — `EXIT(Amount);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:69891` — `EXIT(Amount);`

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
| Table 290 | READ | 2 |
| Table 4 | READ | 1 |
| Table 290 | WRITE | 6 |

**Source-level effects by branch**

- **record_lookup** — IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27275` — `Currency.GET(PurchHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27277` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NOT VATAmountLine.GET(
                   "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27302` — `VATAmountLine.INSERT;`
- **record_write** — CASE (QtyType) = QtyType::General (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27317` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Invoicing (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27363` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Shipping (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27387` — `VATAmountLine.MODIFY;`
- **record_write** — IF (RoundingLineInserted AND (TotalVATAmount <> 0)) THEN → IF (VATAmountLine.GET(PurchLine."VAT Identifier",PurchLine."VAT Calculation Type",
             PurchLine."Tax Group Code",PurchLine."Use Tax",PurchLine."Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27523` — `VATAmountLine.MODIFY;`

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
  - Evidence: `AllObjects.txt:27120` — `EXIT;`
- **record_lookup** — IF (PurchHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27124` — `Currency.GET(PurchHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27126` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27133-27135` — `REPEAT
            IF NOT ZeroAmountLine(QtyType) THEN BEGIN
              VATAmountLine.GET("VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0);`
- **record_write** — IF (VATAmountLine.Modified) THEN → IF (NOT TempVATAmountLineRemainder.GET(
                     "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27142` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — IF (VATAmountLine.Modified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27256` — `TempVATAmountLineRemainder.MODIFY;`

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
  - Evidence: `AllObjects.txt:2797710` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797719` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797720` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797730` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797731` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797733` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797735` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797737` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797739` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797740` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797758` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797775-2797778` — `ERROR(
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
  - Evidence: `AllObjects.txt:2797804` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797813` — `TaxAreaLine.SETCURRENTKEY("Tax Area","Calculation Order");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797814` — `TaxAreaLine.SETRANGE("Tax Area",TaxAreaCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797828` — `TaxDetail.RESET;`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797829` — `TaxDetail.SETRANGE("Tax Jurisdiction Code",TaxAreaLine."Tax Jurisdiction Code");`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797831` — `TaxDetail.SETFILTER("Tax Group Code",'%1',TaxGroupCode)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (TaxGroupCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797833` — `TaxDetail.SETFILTER("Tax Group Code",'%1|%2','',TaxGroupCode);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797835` — `TaxDetail.SETFILTER("Effective Date",'<=%1',WORKDATE)`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN → IF (Date = 0D) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797837` — `TaxDetail.SETFILTER("Effective Date",'<=%1',Date);`
- **record_filter** — IF (TaxAreaLine.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797838` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Sales Tax");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797930` — `TaxDetail.SETRANGE("Tax Type",TaxDetail."Tax Type"::"Excise Tax");`
- **error** — IF (TaxOnTaxCalculated AND CalculationOrderViolation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797950-2797953` — `ERROR(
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
  - Evidence: `AllObjects.txt:2819397-2819398` — `WITH PurchHeader DO BEGIN
        TempPrepmtInvLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819399` — `TempPrepmtInvLineBuf.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819400` — `PurchSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819402` — `PurchLine.SETRANGE("System-Created Entry",FALSE);`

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
| Table 290 | READ | 1 |
| Table 290 | WRITE | 3 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819165` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NewAmount <> 0) THEN → IF (NOT VATAmountLine.GET(
                   "Prepayment VAT Identifier",
                   "Prepmt. VAT Calc. Type","Prepayment Tax Group Code",
                   FALSE,NewAmount >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819192` — `VATAmountLine.INSERT;`
- **record_write** — IF (NewAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819200` — `VATAmountLine.MODIFY;`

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
  - Evidence: `AllObjects.txt:2819513` — `Currency.TESTFIELD("Invoice Rounding Precision");`
- **exit** — IF (InvoiceRoundingAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819524` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819545` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2819065-2819070` — `VATAmountLine.GET(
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
  - Evidence: `AllObjects.txt:2819081` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — IF (PrepmtAmt <> 0) THEN → IF (VATAmountLine.Modified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2819148` — `TempVATAmountLineRemainder.MODIFY;`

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
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.MergePurchLines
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
- Call path: Page 403.RefreshOnAfterGetRecord → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2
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
  - Evidence: `AllObjects.txt:27792` — `EXIT(QtyHandled);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27794` — `EXIT(QtyToHandle);`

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
  - Evidence: `AllObjects.txt:27884` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:27889` — `EXIT(LineAmount - LineDiscAmount);`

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
  - Evidence: `AllObjects.txt:28138` — `VendorPostingGroup.GET(Vendor."Vendor Posting Group");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:28140` — `EXIT(VendorPostingGroup."Invoice Rounding Account");`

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
| Table 5805 | READ | 12 |
| Table 5805 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26899` — `ERROR(Text032,FIELDCAPTION("Quantity Invoiced"),FIELDCAPTION("Qty. Assigned"),FIELDCAPTION("Qty. to Assign"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26901` — `ItemChargeAssgntPurch.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26902` — `ItemChargeAssgntPurch.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26903` — `ItemChargeAssgntPurch.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26904` — `ItemChargeAssgntPurch.SETRANGE("Document Line No.","Line No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26905` — `ItemChargeAssgntPurch.CALCSUMS("Qty. to Assign");`
- **record_filter** — IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26908` — `ItemChargeAssgntPurch.SETFILTER("Qty. Assigned",'<>0');`
- **error** — IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) THEN → IF (ItemChargeAssgntPurch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26910-26911` — `ERROR(Text022,
            FIELDCAPTION("Unit Cost"));`
- **record_filter** — IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26912` — `ItemChargeAssgntPurch.SETRANGE("Qty. Assigned");`
- **record_filter** — IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26916` — `ItemChargeAssgntPurch.SETFILTER("Qty. Assigned",'<>0');`
- **error** — IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) THEN → IF (ItemChargeAssgntPurch.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26918-26919` — `ERROR(Text022,
            FIELDCAPTION(Quantity));`
- **record_filter** — IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26920` — `ItemChargeAssgntPurch.SETRANGE("Qty. Assigned");`
- **record_write** — IF (ItemChargeAssgntPurch.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26945` — `ItemChargeAssgntPurch.MODIFY;`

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
  - Evidence: `AllObjects.txt:26350` — `PurchHeader.TESTFIELD("Currency Factor");`
- **record_validation** — IF (PurchHeader."Currency Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26370` — `Currency.TESTFIELD("Unit-Amount Rounding Precision");`
- **record_validation** — IF (JobTaskIsSet AND NOT UpdateFromVAT AND NOT "Prepayment Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26377` — `JobJnlLine.VALIDATE("Unit Cost (LCY)","Unit Cost (LCY)");`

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
  - Evidence: `AllObjects.txt:28091` — `EXIT(TRUE);`
- **exit** — IF (Quantity = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:28093` — `EXIT(TRUE);`
- **exit** — IF ("Direct Unit Cost" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:28095` — `EXIT(TRUE);`
- **exit** — IF (QtyType = QtyType::Invoicing) THEN → IF ("Qty. to Invoice" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:28098` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:28099` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:386` — `GLSetup.GET;`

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
  - Evidence: `AllObjects.txt:415` — `EXIT('=');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Up (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:417` — `EXIT('>');`
- **exit** — CASE ("VAT Rounding Type") = "VAT Rounding Type"::Down (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:419` — `EXIT('<');`

---

## 4. Condition-to-data lineage

### Page 403.CheckAllowInvDisc

IF condition: NOT AllowInvDisc
- Source: AllObjects.txt:3124791
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AllowInvDisc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.GetCaptionClass

IF condition: "Prices Including VAT" XOR ReverseCaption
- Source: AllObjects.txt:3124761
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReverseCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.GetVATSpecification

CASE condition: QtyType
- Source: AllObjects.txt:3124614
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine1.GetAnyLineModified
- Source: AllObjects.txt:3124618
- Table field references:
  - TempVATAmountLine1.GetAnyLineModified: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE QtyType IN (QtyType::General)
    - Unresolved incoming values: TempVATAmountLine1.GetAnyLineModified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine2.GetAnyLineModified
- Source: AllObjects.txt:3124624
- Table field references:
  - TempVATAmountLine2.GetAnyLineModified: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE QtyType IN (QtyType::Invoicing)
    - Unresolved incoming values: TempVATAmountLine2.GetAnyLineModified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.Pct

IF condition: Denominator = 0
- Source: AllObjects.txt:3124799
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Denominator
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.RefreshOnAfterGetRecord

IF condition: PrevNo = "No."
- Source: AllObjects.txt:3124512
- Table field references:
  - Rec -> Table 38 (Purchase Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PrevNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: i
- Source: AllObjects.txt:3124529
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: AllObjects.txt:3124541
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrevNo = "No.") = True -> CASE i IN (1)
  - Incoming path 2: IF (PrevNo = "No.") = True -> CASE i IN (2)
  - Incoming path 3: IF (PrevNo = "No.") = True -> CASE i IN (3)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: AllObjects.txt:3124559
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrevNo = "No.") = True -> CASE i IN (1) -> IF ("Prices Including VAT") = True
  - Incoming path 2: IF (PrevNo = "No.") = True -> CASE i IN (2) -> IF ("Prices Including VAT") = True
  - Incoming path 3: IF (PrevNo = "No.") = True -> CASE i IN (3) -> IF ("Prices Including VAT") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vend.GET("Pay-to Vendor No.")
- Source: AllObjects.txt:3124565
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
- Source: AllObjects.txt:3124588
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: AllObjects.txt:3124596
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prices Including VAT") = True
  - Incoming path 2: IF ("Prices Including VAT") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: AllObjects.txt:3124600
- Table field references:
  - Rec -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True
  - Incoming path 2: IF ("Prices Including VAT") = False -> IF ("Prices Including VAT") = True
  - Incoming path 3: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Date" = 0D
- Source: AllObjects.txt:3124601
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
- Source: AllObjects.txt:3124656
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ModifiedIndexNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoicedLineExists
- Source: AllObjects.txt:3124659
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True
    - Unresolved incoming values: InvoicedLineExists
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False
    - Unresolved incoming values: InvoicedLineExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(UpdateInvDiscountQst,FALSE)
- Source: AllObjects.txt:3124660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True
    - Unresolved incoming values: UpdateInvDiscountQst
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True
    - Unresolved incoming values: UpdateInvDiscountQst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifiedIndexNo = 1
- Source: AllObjects.txt:3124663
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
- Source: AllObjects.txt:3124668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 3124664)
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 3124664)
  - Incoming path 3: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 3124664)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1
- Source: AllObjects.txt:3124671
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
- Source: AllObjects.txt:3124681
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 3124677)
      - Upstream TotalPurchLine has no tracked assignment on this path
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 3124677)
      - Upstream TotalPurchLine has no tracked assignment on this path
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 3: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 3124677)
      - Upstream TotalPurchLine has no tracked assignment on this path
    - Unresolved incoming values: ModifiedIndexNo
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PartialInvoicing
- Source: AllObjects.txt:3124686
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 3124677)
      - Upstream TotalPurchLine has no tracked assignment on this path
  - Incoming path 2: IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 3124677)
      - Upstream TotalPurchLine has no tracked assignment on this path
  - Incoming path 3: IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalPurchLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True
    - PartialInvoicing := (TotalPurchLine[1]."Line Amount" <> TotalPurchLine[2]."Line Amount") (source line 3124677)
      - Upstream TotalPurchLine has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifiedIndexNo = 1
- Source: AllObjects.txt:3124687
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
- Source: AllObjects.txt:3124702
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
- Source: AllObjects.txt:3124703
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
- Source: AllObjects.txt:3124705
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine2.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 3124704)
  - Incoming path 2: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine2.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 3124704)
  - Incoming path 3: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine2.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 3124704)
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvDiscBaseAmount = 0
- Source: AllObjects.txt:3124714
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = False
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 3124713)
  - Incoming path 2: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = False
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 3124713)
  - Incoming path 3: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = False
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 3124713)
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifiedIndexNo = 1
- Source: AllObjects.txt:3124727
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
- Source: AllObjects.txt:3124751
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.UpdateTotalAmount

IF condition: "Prices Including VAT"
- Source: AllObjects.txt:3124637
- Table field references:
  - Rec -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 403.UpdateVATOnPurchLines

IF condition: TempVATAmountLine1.GetAnyLineModified
- Source: AllObjects.txt:3124772
- Table field references:
  - TempVATAmountLine1.GetAnyLineModified: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempVATAmountLine1.GetAnyLineModified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine2.GetAnyLineModified
- Source: AllObjects.txt:3124774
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
- Source: AllObjects.txt:2819355
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Invoice Rounding"
- Source: AllObjects.txt:2819362
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchLine.FIND('-')) = True
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InitInvoiceRoundingLine(PurchHeader,TotalAmt,InvRoundingPurchLine)
- Source: AllObjects.txt:2819368
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchLine.FIND('-')) = True -> IF (PurchSetup."Invoice Rounding") = True
    - TotalAmt := ToPurchLine."Prepmt. Amt. Incl. VAT" (source line 2819366)
      - Upstream ToPurchLine."Prepmt. Amt. Incl. VAT" has no tracked assignment on this path
    - Unresolved incoming values: PurchHeader, InvRoundingPurchLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType <> DocumentType::"Credit Memo"
- Source: AllObjects.txt:2819374
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchLine.FIND('-')) = True -> IF (PurchSetup."Invoice Rounding") = True -> IF (InitInvoiceRoundingLine(PurchHeader,TotalAmt,InvRoundingPurchLine)) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (FromPurchLine.FIND('-')) = True -> IF (PurchSetup."Invoice Rounding") = True -> IF (InitInvoiceRoundingLine(PurchHeader,TotalAmt,InvRoundingPurchLine)) = False
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.SumPrepmt

IF condition: PrepmtInvBuf.FIND('-')
- Source: AllObjects.txt:2819329
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtInvBuf."VAT %" <> PrevVATPct
- Source: AllObjects.txt:2819333
- Table field references:
  - PrepmtInvBuf -> Table 461 (Prepayment Inv. Line Buffer).VAT % [Field 16, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtInvBuf.FIND('-')) = True
    - Unresolved incoming values: PrepmtInvBuf."VAT %", PrevVATPct
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DifVATPct OR (PrepmtInvBuf."VAT %" = 0)
- Source: AllObjects.txt:2819339
- Table field references:
  - PrepmtInvBuf -> Table 461 (Prepayment Inv. Line Buffer).VAT % [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtInvBuf.FIND('-')) = True -> IF (PrepmtInvBuf."VAT %" <> PrevVATPct) = True
    - DifVATPct := TRUE (source line 2819334)
    - Unresolved incoming values: PrepmtInvBuf."VAT %"
  - Incoming path 2: IF (PrepmtInvBuf.FIND('-')) = True -> IF (PrepmtInvBuf."VAT %" <> PrevVATPct) = False
    - Unresolved incoming values: DifVATPct, PrepmtInvBuf."VAT %"
  - Incoming path 3: IF (PrepmtInvBuf.FIND('-')) = False
    - Unresolved incoming values: DifVATPct, PrepmtInvBuf."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.UpdatePrepmtAmountOnPurchLines

IF condition: FIND('-')
- Source: AllObjects.txt:2819751
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalLineAmount = 0
- Source: AllObjects.txt:2819759
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: TotalLineAmount
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: TotalLineAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])
- Source: AllObjects.txt:2819761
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
- Source: AllObjects.txt:2819763
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (TotalLineAmount = 0) = True -> IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) = True
  - Incoming path 2: IF (FIND('-')) = False -> IF (TotalLineAmount = 0) = True -> IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) = True
  - Incoming path 3: IF (FIND('-')) = True -> IF (TotalLineAmount = 0) = False -> IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) = True
  - 5 additional incoming paths omitted.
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

### Page 9401.GetTempVATAmountLine

IF condition: TempVATAmountLine.FIND('-')
- Source: AllObjects.txt:3417261
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 9401.InitGlobals

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:3417278
- Assignment provenance: path_specific; symbolic only, not evaluated
    - CurrencyCode := NewCurrencyCode (source line 3417270)
      - Upstream NewCurrencyCode has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 9401.SetTempVATAmountLine

IF condition: NewVATAmountLine.FIND('-')
- Source: AllObjects.txt:3417251
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.ExchangeAmtFCYToLCY

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:69829
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69832
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - Unresolved incoming values: UseAdjmtAmounts
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: UseAdjmtAmounts
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Relational Currency Code" = ''
- Source: AllObjects.txt:69841
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Fix Exchange Rate Amount" = "Fix Exchange Rate Amount"::Both
- Source: AllObjects.txt:69842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 2: IF (CurrencyCode = '') = False -> IF (NOT UseAdjmtAmounts) = True -> IF ("Relational Currency Code" = '') = True
  - Incoming path 3: IF (CurrencyCode = '') = True -> IF (NOT UseAdjmtAmounts) = False -> IF ("Relational Currency Code" = '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UseAdjmtAmounts
- Source: AllObjects.txt:69852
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
- Source: AllObjects.txt:69861
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Fix Exchange Rate Amount"
- Source: AllObjects.txt:69871
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.CalcVATAmountLines

IF condition: PurchHeader."Currency Code" = ''
- Source: AllObjects.txt:27272
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:27282
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calculation Type"::"Sales Tax"]
- Source: AllObjects.txt:27287
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code","Use Tax","Line Amount" >= 0)
- Source: AllObjects.txt:27291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: AllObjects.txt:27304
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: AllObjects.txt:27309
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: AllObjects.txt:27315
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:27321
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Receipt No." = ''
- Source: AllObjects.txt:27324
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Return Shipment No." = ''
- Source: AllObjects.txt:27334
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: AllObjects.txt:27350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = False
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Shipment No." = '') = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount
- Source: AllObjects.txt:27353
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
- Source: AllObjects.txt:27361
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Receipt No." = '') = False -> IF ("Allow Invoice Disc.") = True -> IF (PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 3: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Shipment No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (PurchHeader."Invoice Discount Calculation" <> PurchHeader."Invoice Discount Calculation"::Amount) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:27367
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: AllObjects.txt:27378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: AllObjects.txt:27385
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False -> IF ("Allow Invoice Disc.") = True
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: AllObjects.txt:27404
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
- Source: AllObjects.txt:27405
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: AllObjects.txt:27421
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: AllObjects.txt:27442
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: AllObjects.txt:27452
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: AllObjects.txt:27459
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: AllObjects.txt:27471
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Includes Prepayment"
- Source: AllObjects.txt:27474
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T… -> IF (Positive) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Use Tax"
- Source: AllObjects.txt:27492
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: AllObjects.txt:27499
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax") -> IF ("Use Tax") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: AllObjects.txt:27510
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
- Source: AllObjects.txt:27516
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 27511)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 27511
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 27511)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 27511
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 27511)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 27511
    - Unresolved incoming values: RoundingLineInserted
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.GET(PurchLine."VAT Identifier",PurchLine."VAT Calculation Type",              PurchLine."Tax Group Code",PurchLine."Use Tax",PurchLine."Line Amount" >= 0)
- Source: AllObjects.txt:27517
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
- Source: AllObjects.txt:27119
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" = ''
- Source: AllObjects.txt:27121
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True
    - Unresolved incoming values: PurchHeader."Currency Code"
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:27132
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
- Source: AllObjects.txt:27136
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
- Source: AllObjects.txt:27137
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: AllObjects.txt:27145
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
- Source: AllObjects.txt:27151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)
- Source: AllObjects.txt:27152
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Inv. Disc. Base Amount [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 27146)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - Incoming path 2: IF (PurchHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 27146)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - Incoming path 3: IF (PurchHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 27146)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: AllObjects.txt:27155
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
- Source: AllObjects.txt:27171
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
- Source: AllObjects.txt:27178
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
- Source: AllObjects.txt:27179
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
- Source: AllObjects.txt:27180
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
- Source: AllObjects.txt:27205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (PurchHeader."Prices Including VAT") = False
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine."VAT Base" = 0
- Source: AllObjects.txt:27215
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
- Source: AllObjects.txt:27225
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
- Source: AllObjects.txt:27232
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 27146)
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 27146)
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 27146)
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: AllObjects.txt:27238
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
- Source: AllObjects.txt:27244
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
- Source: AllObjects.txt:27248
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
- Source: AllObjects.txt:2797707
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Amount, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: AllObjects.txt:2797712
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: AllObjects.txt:2797721
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: AllObjects.txt:2797732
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
- Source: AllObjects.txt:2797736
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
- Source: AllObjects.txt:2797741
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
- Source: AllObjects.txt:2797743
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
- Source: AllObjects.txt:2797747
- Table field references:
  - TaxDetail -> Table 322 (Tax Detail).Maximum Amount/Qty. [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 2797744)
      - Depends on Amount assigned Amount / ExchangeFactor at line 2797717
      - Depends on TaxAmount assigned 0 at line 2797705
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 2: IF (ExchangeRate = 0) = True -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 2797744)
      - Depends on Amount assigned Amount / ExchangeFactor at line 2797717
      - Depends on TaxAmount assigned 0 at line 2797705
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - Incoming path 3: IF (ExchangeRate = 0) = False -> IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = True -> IF (TaxDetail."Calculate Tax on Tax") = True
    - TaxBaseAmount := Amount + TaxAmount (source line 2797744)
      - Depends on Amount assigned Amount / ExchangeFactor at line 2797717
      - Depends on TaxAmount assigned 0 at line 2797705
    - Unresolved incoming values: TaxDetail."Maximum Amount/Qty."
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail.FINDLAST
- Source: AllObjects.txt:2797759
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
- Source: AllObjects.txt:2797760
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
- Source: AllObjects.txt:2797774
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
- Source: AllObjects.txt:2797801
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Amount := TotalAmount (source line 2797799)
      - Upstream TotalAmount has no tracked assignment on this path
    - Unresolved incoming values: TaxLiable, TaxAreaCode, TaxGroupCode, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExchangeRate = 0
- Source: AllObjects.txt:2797806
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True
    - Unresolved incoming values: ExchangeRate
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False
    - Unresolved incoming values: ExchangeRate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxAreaLine.FIND('+')
- Source: AllObjects.txt:2797819
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = True
  - Incoming path 2: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = False -> IF (ExchangeRate = 0) = True
  - Incoming path 3: IF (NOT TaxLiable OR (TaxAreaCode = '') OR (TaxGroupCode = '') OR          ((Amount = 0) AND (Quantity …) = True -> IF (ExchangeRate = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxGroupCode = ''
- Source: AllObjects.txt:2797830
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
- Source: AllObjects.txt:2797834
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
- Source: AllObjects.txt:2797839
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
- Source: AllObjects.txt:2797844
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
- Source: AllObjects.txt:2797852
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
- Source: AllObjects.txt:2797860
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
- Source: AllObjects.txt:2797869
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 2797865)
  - Incoming path 2: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 2797865)
  - Incoming path 3: IF (TaxAreaLine.FIND('+')) = True -> IF (TaxGroupCode = '') = True -> IF (Date = 0D) = True -> IF (TaxDetail.FINDLAST) = False -> IF (TaxDetail."Calculate Tax on Tax") = True -> IF (ABS(TaxDetail."Maximum Amount/Qty.") < MaxTaxAmount) = True
    - Found := TRUE (source line 2797865)
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TaxDetail."Calculate Tax on Tax"
- Source: AllObjects.txt:2797916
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
- Source: AllObjects.txt:2797931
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
- Source: AllObjects.txt:2797932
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
- Source: AllObjects.txt:2797949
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
- Source: AllObjects.txt:2797960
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
- Source: AllObjects.txt:2797961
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
- Source: AllObjects.txt:2797973
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TaxOnTaxCalculated AND CalculationOrderViolation) = True -> CASE  -> IF (ABS(TotalAmount) < MaxTaxAmount) = True -> IF (TotalAmount = 0) = True -> CASE  -> CASE 
    - Found := TRUE (source line 2797968)
  - Incoming path 2: CASE  -> CASE 
    - Found := TRUE (source line 2797968)
  - Incoming path 3: CASE  -> CASE 
    - Found := TRUE (source line 2797968)
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalAmount = 0
- Source: AllObjects.txt:2797974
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
- Source: AllObjects.txt:2819584
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.BuildInvLineBuffer

IF condition: PurchLine.FIND('-')
- Source: AllObjects.txt:2819403
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateLines
- Source: AllObjects.txt:2819407
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine.FIND('-')) = True
    - Unresolved incoming values: UpdateLines
  - Incoming path 2: IF (PurchLine.FIND('-')) = False
    - Unresolved incoming values: UpdateLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchSetup."Invoice Rounding"
- Source: AllObjects.txt:2819410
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
- Source: AllObjects.txt:2819415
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
- Source: AllObjects.txt:2819416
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
- Source: AllObjects.txt:2819169
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewAmount <> 0
- Source: AllObjects.txt:2819172
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: NewAmount
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: NewAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Invoice
- Source: AllObjects.txt:2819173
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calculation Type"::"Sales Tax"]
- Source: AllObjects.txt:2819175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. VAT Calc. Type","Prepayment Tax Group Code",                    FALSE,NewAmount >= 0)
- Source: AllObjects.txt:2819179
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - NewAmount := "Prepmt. Line Amount" (source line 2819174)
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - NewAmount := "Prepmt. Line Amount" (source line 2819174)
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - Unresolved incoming values: NewAmount
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Invoice
- Source: AllObjects.txt:2819196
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
- Source: AllObjects.txt:2819214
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
- Source: AllObjects.txt:2819215
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: AllObjects.txt:2819231
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: AllObjects.txt:2819259
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (PurchHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: AllObjects.txt:2819266
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: AllObjects.txt:2819278
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: AllObjects.txt:2819302
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (PurchHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.InitInvoiceRoundingLine

IF condition: InvoiceRoundingAmount = 0
- Source: AllObjects.txt:2819523
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvoiceRoundingAmount := -ROUND(           TotalAmount -           ROUND(             TotalAmount,             Currency."Invoice Rounding Precision",             Currency.InvoiceRoundingDirection),           Currency."Amount Rounding Precision") (source line 2819514)
      - Upstream TotalAmount has no tracked assignment on this path
      - Upstream Currency."Invoice Rounding Precision" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: AllObjects.txt:2819533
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
- Source: AllObjects.txt:2818850
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VAT
- Source: AllObjects.txt:2818856
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchHeader."Currency Code" <> '') = True
    - Unresolved incoming values: VAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtInvLineBuf."VAT Base Amount" <> 0
- Source: AllObjects.txt:2818861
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
- Source: AllObjects.txt:2819061
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtAmt <> 0
- Source: AllObjects.txt:2819064
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: PrepmtAmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.Modified
- Source: AllObjects.txt:2819071
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Modified [Field 12, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 2: IF (FIND('-')) = False -> IF (PrepmtAmt <> 0) = True
    - Unresolved incoming values: VATAmountLine.Modified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",                      "Prepmt. VAT Calc. Type",                      "Prepayment Tax Group Code",                      FALSE,                      PrepmtA…
- Source: AllObjects.txt:2819072
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 2: IF (FIND('-')) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True
    - Unresolved incoming values: PrepmtAmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: AllObjects.txt:2819084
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
- Source: AllObjects.txt:2819085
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
- Source: AllObjects.txt:2819104
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 2: IF (FIND('-')) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (PurchHeader."Prices Including VAT") = False
  - Incoming path 3: IF (FIND('-')) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (PurchHeader."Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine."VAT Base" = 0
- Source: AllObjects.txt:2819114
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
- Source: AllObjects.txt:2819129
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
- Source: AllObjects.txt:2819132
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

### Table 330.FindCurrency

IF condition: (CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)
- Source: AllObjects.txt:69969
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode2, CacheNo, CurrencyCode, Date2, Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: AllObjects.txt:69972
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)) = False
    - Unresolved incoming values: Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.CalcInvDiscToInvoice

IF condition: Quantity = 0
- Source: AllObjects.txt:26227
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldInvDiscAmtToInv <> "Inv. Disc. Amount to Invoice"
- Source: AllObjects.txt:26236
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True
    - Unresolved incoming values: OldInvDiscAmtToInv
  - Incoming path 2: IF (Quantity = 0) = False
    - Unresolved incoming values: OldInvDiscAmtToInv
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetAbsMin

IF condition: ABS(QtyHandled) < ABS(QtyToHandle)
- Source: AllObjects.txt:27791
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyHandled, QtyToHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetLineAmountToHandle

IF condition: "Line Discount %" = 100
- Source: AllObjects.txt:27883
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.GetVPGInvRoundAcc

IF condition: PurchSetup."Invoice Rounding"
- Source: AllObjects.txt:28136
- Table field references:
  - PurchSetup -> Table 312 (Purchases & Payables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchSetup."Invoice Rounding"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor.GET(PurchHeader."Pay-to Vendor No.")
- Source: AllObjects.txt:28137
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Pay-to Vendor No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchSetup."Invoice Rounding") = True
    - Unresolved incoming values: PurchHeader."Pay-to Vendor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.InitOutstanding

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: AllObjects.txt:26086
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.UpdateItemChargeAssgnt

IF condition: ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))
- Source: AllObjects.txt:26898
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")
- Source: AllObjects.txt:26907
- Table field references:
  - xRec.Unit Cost: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True
    - Unresolved incoming values: CurrFieldNo, xRec."Unit Cost"
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False
    - Unresolved incoming values: CurrFieldNo, xRec."Unit Cost"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntPurch.FINDFIRST
- Source: AllObjects.txt:26909
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND ("Unit Cost" <> xRec."Unit Cost")) = True
    - Unresolved incoming values: ItemChargeAssgntPurch.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)
- Source: AllObjects.txt:26915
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
- Source: AllObjects.txt:26917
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
- Source: AllObjects.txt:26923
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
- Source: AllObjects.txt:26928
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
- Source: AllObjects.txt:26930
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
- Source: AllObjects.txt:26931
- Table field references:
  - ItemChargeAssgntPurch -> Table 5805 (Item Charge Assignment (Purch)).Unit Cost [Field 10, Decimal]
  - Currency -> Table 4 (Currency).Unit-Amount Rounding Precision [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 26929)
    - Unresolved incoming values: ItemChargeAssgntPurch."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - Incoming path 2: IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 26929)
    - Unresolved incoming values: ItemChargeAssgntPurch."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - Incoming path 3: IF (ItemChargeAssgntPurch.FINDFIRST) = False -> IF ((CurrFieldNo <> 0) AND (Quantity <> xRec.Quantity)) = True -> IF (ItemChargeAssgntPurch.FINDFIRST) = True -> IF (ItemChargeAssgntPurch.FINDSET) = True -> IF (PurchHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 26929)
    - Unresolved incoming values: ItemChargeAssgntPurch."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtyToAssign > 0
- Source: AllObjects.txt:26938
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
- Source: AllObjects.txt:26330
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: AllObjects.txt:26337
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True
  - Incoming path 2: IF (Quantity = 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Prices Including VAT"
- Source: AllObjects.txt:26340
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
  - Incoming path 2: IF (Quantity = 0) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: PurchHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Currency Code" <> ''
- Source: AllObjects.txt:26349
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
- Source: AllObjects.txt:26358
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
- Source: AllObjects.txt:26360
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
- Source: AllObjects.txt:26361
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
- Source: AllObjects.txt:26369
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
- Source: AllObjects.txt:26375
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
- Source: AllObjects.txt:28090
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity = 0
- Source: AllObjects.txt:28092
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Type = Type::" ") = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Direct Unit Cost" = 0
- Source: AllObjects.txt:28094
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: AllObjects.txt:28096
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
- Source: AllObjects.txt:28097
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True -> IF ("Direct Unit Cost" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True -> IF ("Direct Unit Cost" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False -> IF ("Direct Unit Cost" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.Initialize

IF condition: CurrencyCode <> ''
- Source: AllObjects.txt:471
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.InitRoundingPrecision

IF condition: GLSetup."Amount Rounding Precision" <> 0
- Source: AllObjects.txt:387
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLSetup."Unit-Amount Rounding Precision" <> 0
- Source: AllObjects.txt:391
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
- Source: AllObjects.txt:413
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 9 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 18 | 0 |
| Table 122 — Purch. Inv. Header | READ | 4 | 0 |
| Table 14 — Location | READ | 7 | 1 |
| Table 15 — G/L Account | READ | 8 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 17 — G/L Entry | READ | 4 | 1 |
| Table 18 — Customer | READ | 2 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 3 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 23 — Vendor | READ | 10 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 24 — Vendor Invoice Disc. | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 5 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 16 | 0 |
| Table 252 — General Posting Setup | READ | 4 | 0 |
| Table 27 — Item | READ | 10 | 0 |
| Table 290 — VAT Amount Line | READ | 10 | 0 |
| Table 3 — Payment Terms | READ | 1 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 0 |
| Table 312 — Purchases & Payables Setup | READ | 8 | 0 |
| Table 313 — Inventory Setup | READ | 2 | 0 |
| Table 319 — Tax Area Line | READ | 12 | 0 |
| Table 32 — Item Ledger Entry | READ | 13 | 0 |
| Table 322 — Tax Detail | READ | 27 | 0 |
| Table 325 — VAT Posting Setup | READ | 7 | 0 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 14 | 0 |
| Table 339 — Item Application Entry | READ | 6 | 0 |
| Table 36 — Sales Header | READ | 5 | 0 |
| Table 37 — Sales Line | READ | 16 | 0 |
| Table 38 — Purchase Header | READ | 11 | 0 |
| Table 39 — Purchase Line | READ | 222 | 1 |
| Table 4 — Currency | READ | 11 | 0 |
| Table 410 — IC G/L Account | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 4 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 6 | 0 |
| Table 43 — Purch. Comment Line | READ | 14 | 0 |
| Table 436 — IC Inbox Purchase Header | READ | 6 | 0 |
| Table 44 — Sales Comment Line | READ | 4 | 0 |
| Table 454 — Approval Entry | READ | 5 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | READ | 12 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 4 | 0 |
| Table 5603 — FA Setup | READ | 2 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 2 | 1 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5747 — Transfer Receipt Line | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 5 | 0 |
| Table 5769 — Warehouse Setup | READ | 2 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 61 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6651 — Return Shipment Line | READ | 13 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 26 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 14 | 0 |
| Table 93 — Vendor Posting Group | READ | 3 | 0 |
| Table 98 — General Ledger Setup | READ | 5 | 0 |
| Table 99 — Item Vendor | READ | 2 | 0 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 1 | 0 |
| Table 122 — Purch. Inv. Header | REF | 3 | 0 |
| Table 123 — Purch. Inv. Line | REF | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 2 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 15 — G/L Account | REF | 1 | 0 |
| Table 167 — Job | REF | 9 | 0 |
| Table 23 — Vendor | REF | 4 | 0 |
| Table 37 — Sales Line | REF | 1 | 0 |
| Table 38 — Purchase Header | REF | 2 | 0 |
| Table 39 — Purchase Line | REF | 21 | 0 |
| Table 5071 — Campaign | REF | 2 | 0 |
| Table 5714 — Responsibility Center | REF | 8 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 99000754 — Work Center | REF | 8 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 7 | 0 |
| Table 15 — G/L Account | RELATION | 12 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 23 — Vendor | RELATION | 3 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 13 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 321 — Tax Group | RELATION | 3 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 5 | 0 |
| Table 349 — Dimension Value | RELATION | 5 | 0 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 2 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 3 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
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
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 2 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 99000754 — Work Center | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 290 — VAT Amount Line | SOURCE | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 2 | 0 |
| Table 1003 — Job Planning Line | VAR | 3 | 0 |
| Table 110 — Sales Shipment Header | VAR | 3 | 0 |
| Table 111 — Sales Shipment Line | VAR | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 11 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 8 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 8 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 3 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 5 | 0 |
| Table 15 — G/L Account | VAR | 7 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 17 — G/L Entry | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 6 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 24 — Vendor Invoice Disc. | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 4 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 5 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 3 | 0 |
| Table 27 — Item | VAR | 8 | 0 |
| Table 290 — VAT Amount Line | VAR | 15 | 0 |
| Table 3 — Payment Terms | VAR | 1 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 6 | 0 |
| Table 313 — Inventory Setup | VAR | 2 | 0 |
| Table 318 — Tax Area | VAR | 1 | 0 |
| Table 319 — Tax Area Line | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 4 | 0 |
| Table 322 — Tax Detail | VAR | 2 | 0 |
| Table 325 — VAT Posting Setup | VAR | 5 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 6 | 0 |
| Table 336 — Tracking Specification | VAR | 7 | 0 |
| Table 337 — Reservation Entry | VAR | 7 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 37 — Sales Line | VAR | 4 | 0 |
| Table 38 — Purchase Header | VAR | 53 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 131 | 0 |
| Table 4 — Currency | VAR | 18 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 3 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 6 | 0 |
| Table 436 — IC Inbox Purchase Header | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 3 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | VAR | 25 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 0 |
| Table 5603 — FA Setup | VAR | 2 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 1 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5747 — Transfer Receipt Line | VAR | 2 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 9 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 6507 — Item Entry Relation | VAR | 4 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 4 | 0 |
| Table 6651 — Return Shipment Line | VAR | 5 | 0 |
| Table 6661 — Return Receipt Line | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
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
| Table 81 — Gen. Journal Line | VAR | 5 | 0 |
| Table 83 — Item Journal Line | VAR | 8 | 0 |
| Table 93 — Vendor Posting Group | VAR | 3 | 0 |
| Table 98 — General Ledger Setup | VAR | 5 | 0 |
| Table 99 — Item Vendor | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 1 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 2 | 0 |
| Table 122 — Purch. Inv. Header | WRITE | 5 | 0 |
| Table 123 — Purch. Inv. Line | WRITE | 5 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | WRITE | 5 | 0 |
| Table 125 — Purch. Cr. Memo Line | WRITE | 5 | 0 |
| Table 17 — G/L Entry | WRITE | 1 | 1 |
| Table 290 — VAT Amount Line | WRITE | 11 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 1 | 0 |
| Table 36 — Sales Header | WRITE | 2 | 0 |
| Table 37 — Sales Line | WRITE | 5 | 0 |
| Table 39 — Purchase Line | WRITE | 22 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 4 | 0 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | WRITE | 4 | 0 |
| Table 5765 — Warehouse Request | WRITE | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 7 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 3 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6650 — Return Shipment Header | WRITE | 2 | 0 |
| Table 6651 — Return Shipment Line | WRITE | 3 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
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
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.ReverseCalculateTax | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.VATRoundingDirection | STANDARD_UNCHANGED |
| Table 39.UpdateVATOnLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |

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

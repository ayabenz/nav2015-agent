# NAV Business Process: Page 402

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 402`
- Maximum call depth: `5`
- Procedures discovered: `114`
- CALL edges: `188`
- Procedures with condition analysis: `114`
- Table metadata loaded: `241`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 114 |
| Call edges | 188 |
| Tables referenced | 232 |
| Unresolved call targets | 0 |
| Table usage DELETE | 8 |
| Table usage DELETEALL | 31 |
| Table usage INSERT | 76 |
| Table usage MODIFY | 83 |
| Table usage MODIFYALL | 3 |
| Table usage READ | 1571 |
| Table usage REF | 142 |
| Table usage RELATION | 178 |
| Table usage SOURCE | 5 |
| Table usage VALIDATE | 22 |
| Table usage VAR | 1218 |
| Table usage WRITE | 201 |
| Source effect commit | 2 |
| Source effect error | 14 |
| Source effect exit | 82 |
| Source effect record_calculation | 4 |
| Source effect record_filter | 77 |
| Source effect record_lookup | 47 |
| Source effect record_validation | 19 |
| Source effect record_write | 67 |

## 3. Procedure call paths

### Page 402.CheckAllowInvDisc

- Depth: 0
- Call path: Page 402.CheckAllowInvDisc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (NOT AllowInvDisc) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page402.txt:976` — `ERROR(Text005,"Invoice Disc. Code");`

---

### Page 402.CustInvDiscRecExists

- Depth: 0
- Call path: Page 402.CustInvDiscRecExists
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
  - Evidence: `Page402.txt:969` — `CustInvDisc.SETRANGE(Code,InvDiscCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page402.txt:970` — `EXIT(CustInvDisc.FINDFIRST);`

---

### Page 402.GetCaptionClass

- Depth: 0
- Call path: Page 402.GetCaptionClass
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Prices Including VAT" XOR ReverseCaption) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page402.txt:949` — `EXIT('2,1,' + FieldCaption);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page402.txt:950` — `EXIT('2,0,' + FieldCaption);`

---

### Page 402.GetVATSpecification

- Depth: 0
- Call path: Page 402.GetVATSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 402.Pct

- Depth: 0
- Call path: Page 402.Pct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Denominator = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page402.txt:982` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page402.txt:983` — `EXIT(ROUND(Numerator / Denominator * 10000,1));`

---

### Page 402.RefreshOnAfterGetRecord

- Depth: 0
- Call path: Page 402.RefreshOnAfterGetRecord
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (PrevNo = "No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page402.txt:671` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page402.txt:681-682` — `FOR i := 1 TO 3 DO BEGIN
        TempSalesLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page402.txt:716` — `TempSalesLine.DELETEALL;`
- **record_calculation** — IF (Cust.GET("Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page402.txt:732` — `Cust.CALCFIELDS("Balance (LCY)")`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page402.txt:747` — `TempVATAmountLine1.MODIFYALL(Modified,FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page402.txt:748` — `TempVATAmountLine2.MODIFYALL(Modified,FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page402.txt:749` — `TempVATAmountLine3.MODIFYALL(Modified,FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page402.txt:750` — `TempVATAmountLine4.MODIFYALL(Modified,FALSE);`

---

### Page 402.TotalAmount21OnAfterValidate

- Depth: 0
- Call path: Page 402.TotalAmount21OnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 402.UpdateHeaderInfo

- Depth: 0
- Call path: Page 402.UpdateHeaderInfo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 402.UpdateInvDiscAmount

- Depth: 0
- Call path: Page 402.UpdateInvDiscAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (NOT (ModifiedIndexNo IN [1,2])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page402.txt:843` — `EXIT;`
- **error** — IF (InvoicedLineExists) THEN → IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page402.txt:847` — `ERROR('');`
- **error** — IF (InvDiscBaseAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page402.txt:855` — `ERROR(Text003,TempVATAmountLine2.FIELDCAPTION("Inv. Disc. Base Amount"));`
- **error** — IF (TotalSalesLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page402.txt:858-861` — `ERROR(
          Text004,
          TotalSalesLine[ModifiedIndexNo].FIELDCAPTION("Inv. Discount Amount"),
          TempVATAmountLine2.FIELDCAPTION("Inv. Disc. Base Amount"));`

---

### Page 402.UpdatePrepmtAmount

- Depth: 0
- Call path: Page 402.UpdatePrepmtAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 402.UpdateTotalAmount

- Depth: 0
- Call path: Page 402.UpdateTotalAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 402.UpdateVATOnSalesLines

- Depth: 0
- Call path: Page 402.UpdateVATOnSalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 402.VATLinesDrillDown

- Depth: 0
- Call path: Page 402.VATLinesDrillDown
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.GetSalesLines

- Depth: 1
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 311 | READ | 1 |
| Table 37 | READ | 4 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (FromSalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1259` — `ToSalesLine.INSERT;`
- **record_lookup** — IF (FromSalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1262` — `SalesSetup.GET;`
- **record_calculation** — IF (FromSalesLine.FIND('-')) THEN → IF (SalesSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1266` — `ToSalesLine.CALCSUMS("Prepmt. Amt. Incl. VAT");`
- **record_lookup** — IF (FromSalesLine.FIND('-')) THEN → IF (SalesSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1268` — `ToSalesLine.FINDLAST;`

---

### Codeunit 442.SumPrepmt

- Depth: 1
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 461 | READ | 2 |

---

### Codeunit 442.UpdatePrepmtAmountOnSaleslines

- Depth: 1
- Call path: Page 402.UpdatePrepmtAmount → Codeunit 442.UpdatePrepmtAmountOnSaleslines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1412` — `ERROR(Text017,FIELDCAPTION("Prepayment %"));`
- **error** — IF (TotalLineAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1414` — `ERROR(Text013,NewTotalPrepmtAmount);`
- **error** — IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1416` — `ERROR(Text016,TotalPrepmtAmtInv,TotalLineAmount);`

---

### Codeunit 80.CalcInsentifTambahanLineAmt

- Depth: 1
- Call path: Page 402 → Codeunit 80.CalcInsentifTambahanLineAmt
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 1 |
| Table 37 | READ | 6 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7290` — `SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7291` — `SalesLine.SETRANGE(SalesLine."Document Type", TempSlsHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7292` — `SalesLine.SETFILTER(SalesLine."Document No.", TempSlsHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7294` — `SalesLine.SETFILTER(SalesLine.Type, '<>%1', SalesLine.Type::" ");`
- **record_lookup** — IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7300-7301` — `REPEAT
          SalesLine."Insentif Tambahan Line Amount" := TempSlsHeader."Insentif Tambahan Amount" / SalesLine.COUNT;`
- **record_write** — IF (SalesLine.Quantity <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:7329` — `SalesLine.MODIFY;`

---

### Codeunit 80.GetSalesLines

- Depth: 1
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.SumSalesLinesTemp

- Depth: 1
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.SumSalesLinesTemp
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 9401.GetTempVATAmountLine

- Depth: 1
- Call path: Page 402.GetVATSpecification → Page 9401.GetTempVATAmountLine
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
- Call path: Page 402.VATLinesDrillDown → Page 9401.InitGlobals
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
- Call path: Page 402.UpdateInvDiscAmount → Page 9401.SetTempVATAmountLine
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
- Call path: Page 402.UpdateHeaderInfo → Table 290.GetTotalAmountInclVAT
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
- Call path: Page 402.UpdateHeaderInfo → Table 290.GetTotalInvDiscAmount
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
- Call path: Page 402.UpdateHeaderInfo → Table 290.GetTotalVATAmount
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
- Call path: Page 402.UpdateHeaderInfo → Table 330.ExchangeAmtFCYToLCY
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

### Table 37.CalcVATAmountLines

- Depth: 1
- Call path: Page 402.RefreshOnAfterGetRecord → Table 37.CalcVATAmountLines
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

- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3976` — `Currency.GET(SalesHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3978` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NOT VATAmountLine.GET(
                   "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4002` — `VATAmountLine.INSERT;`
- **record_write** — CASE (QtyType) = QtyType::General (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4017` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Invoicing (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4067` — `VATAmountLine.MODIFY;`
- **record_write** — CASE (QtyType) = QtyType::Shipping (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4091` — `VATAmountLine.MODIFY;`
- **record_write** — IF (RoundingLineInserted AND (TotalVATAmount <> 0)) THEN → IF (VATAmountLine.GET(SalesLine."VAT Identifier",SalesLine."VAT Calculation Type",
             SalesLine."Tax Group Code",FALSE,SalesLine."Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4221` — `VATAmountLine.MODIFY;`

---

### Table 37.UpdateVATOnLines

- Depth: 1
- Call path: Page 402.UpdateVATOnSalesLines → Table 37.UpdateVATOnLines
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
  - Evidence: `Table37.txt:3830` — `EXIT;`
- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3834` — `Currency.GET(SalesHeader."Currency Code");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3836` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3843-3845` — `REPEAT
            IF NOT ZeroAmountLine(QtyType) THEN BEGIN
              VATAmountLine.GET("VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0);`
- **record_write** — IF (VATAmountLine.Modified) THEN → IF (NOT TempVATAmountLineRemainder.GET(
                     "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3852` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — IF (VATAmountLine.Modified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3957` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 398.CalculateTax

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Table 37.CalcVATAmountLines → Codeunit 398.CalculateTax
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
- Call path: Page 402.RefreshOnAfterGetRecord → Table 37.CalcVATAmountLines → Codeunit 398.ReverseCalculateTax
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

### Codeunit 442.ApplyFilter

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.BuildInvLineBuffer

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt → Codeunit 442.BuildInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 37 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:536-537` — `WITH SalesHeader DO BEGIN
        TempPrepmtInvLineBuf.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:538` — `TempPrepmtInvLineBuf.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:539` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:541` — `SalesLine.SETRANGE("System-Created Entry",FALSE);`
- **record_validation** — IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:543-546` — `REPEAT
            IF PrepmtAmount(SalesLine,DocumentType) <> 0 THEN BEGIN
              IF SalesLine.Quantity < 0 THEN
                SalesLine.FIELDERROR(Quantity,STRSUBSTNO(Text018,FIELDCAPTION("Prepayment %")));`
- **record_validation** — IF (SalesLine."Unit Price" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:548` — `SalesLine.FIELDERROR("Unit Price",STRSUBSTNO(Text018,FIELDCAPTION("Prepayment %")));`

---

### Codeunit 442.CalcVATAmountLines

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.CalcVATAmountLines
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
  - Evidence: `Codeunit442.txt:1065` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NewAmount <> 0) THEN → IF (NOT VATAmountLine.GET(
                   "Prepayment VAT Identifier",
                   "Prepmt. VAT Calc. Type","Prepayment Tax Group Code",
                   FALSE,NewAmount >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1092` — `VATAmountLine.INSERT;`
- **record_write** — IF (NewAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1100` — `VATAmountLine.MODIFY;`

---

### Codeunit 442.InitInvoiceRoundingLine

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.InitInvoiceRoundingLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:817` — `Currency.TESTFIELD("Invoice Rounding Precision");`
- **exit** — IF (InvoiceRoundingAmount = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:828` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:850` — `EXIT(TRUE);`

---

### Codeunit 442.RoundAmounts

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt → Codeunit 442.RoundAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.UpdateVATOnLines

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.UpdateVATOnLines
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
  - Evidence: `Codeunit442.txt:964-969` — `VATAmountLine.GET(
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
  - Evidence: `Codeunit442.txt:980` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — IF (PrepmtAmt <> 0) THEN → IF (VATAmountLine.Modified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1048` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 80.CreatePrepaymentLines

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 2 |
| Table 37 | MODIFY | 1 |
| Table 15 | READ | 1 |
| Table 252 | READ | 1 |
| Table 37 | READ | 3 |
| Table 113 | REF | 1 |
| Table 37 | VALIDATE | 7 |
| Table 37 | WRITE | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5420` — `EXIT;`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5466` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
                 ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5467` — `GenPostingSetup.TESTFIELD("Sales Prepayments Account");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5469` — `GLAcc.GET(GenPostingSetup."Sales Prepayments Account");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5472` — `TempPrepmtSalesLine.SETRANGE("No.",GLAcc."No.");`
- **record_filter** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5473` — `TempPrepmtSalesLine.SETRANGE("Dimension Set ID","Dimension Set ID");`
- **record_lookup** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5474` — `TempLineFound := TempPrepmtSalesLine.FINDFIRST;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5481-5482` — `TempPrepmtSalesLine.VALIDATE(
                  "Unit Price",TempPrepmtSalesLine."Unit Price" + "Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5483` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",VATDifference - "Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5487` — `TempPrepmtSalesLine.MODIFY;`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE → IF (CompleteFunctionality) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5495` — `TempPrepmtSalesLine.VALIDATE(Type,TempPrepmtSalesLine.Type::"G/L Account")`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5498` — `TempPrepmtSalesLine.VALIDATE("No.",GenPostingSetup."Sales Prepayments Account");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5500` — `TempPrepmtSalesLine.VALIDATE(Quantity,-1);`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5504` — `TempPrepmtSalesLine.VALIDATE("Unit Price","Prepmt Amt to Deduct");`
- **record_validation** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5505` — `TempPrepmtSalesLine.VALIDATE("VAT Difference",-"Prepmt VAT Diff. to Deduct");`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5514` — `TempPrepmtSalesLine.INSERT;`
- **record_write** — IF ("Prepmt Amt to Deduct" <> 0) THEN → IF (TempLineFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5527` — `TempPrepmtSalesLine.INSERT;`

---

### Codeunit 80.MergeSaleslines

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.MergeSaleslines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 2 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5851` — `MergedSalesline.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5860` — `MergedSalesline.INSERT;`

---

### Codeunit 80.SumSalesLines2

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 311 | READ | 1 |
| Table 37 | READ | 4 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3899` — `TempVATAmountLineRemainder.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3903` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3905` — `OldSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3906` — `OldSalesLine.SETRANGE("Document No.","No.");`
- **record_write** — IF (InsertSalesLine) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3947` — `NewSalesLine.INSERT;`

---

### Table 330.FindCurrency

- Depth: 2
- Call path: Page 402.UpdateHeaderInfo → Table 330.ExchangeAmtFCYToLCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.CalcInvDiscToInvoice

- Depth: 2
- Call path: Page 402.UpdateVATOnSalesLines → Table 37.UpdateVATOnLines → Table 37.CalcInvDiscToInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.GetAbsMin

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Table 37.CalcVATAmountLines → Table 37.GetAbsMin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ABS(QtyHandled) < ABS(QtyToHandle)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4610` — `EXIT(QtyHandled);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4612` — `EXIT(QtyToHandle);`

---

### Table 37.GetCPGInvRoundAcc

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Table 37.CalcVATAmountLines → Table 37.GetCPGInvRoundAcc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 5105 | READ | 1 |
| Table 92 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesSetup."Invoice Rounding") THEN → IF (Cust.GET(SalesHeader."Bill-to Customer No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4234` — `CustPostingGroup.GET(Cust."Customer Posting Group")`
- **record_lookup** — IF (SalesSetup."Invoice Rounding") THEN → IF (Cust.GET(SalesHeader."Bill-to Customer No.")) ELSE → IF (CustTemplate.GET(SalesHeader."Sell-to Customer Template Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4237` — `CustPostingGroup.GET(CustTemplate."Customer Posting Group");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4239` — `EXIT(CustPostingGroup."Invoice Rounding Account");`

---

### Table 37.GetLineAmountToHandle

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Table 37.CalcVATAmountLines → Table 37.GetLineAmountToHandle
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Line Discount %" = 100) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4700` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4705` — `EXIT(LineAmount - LineDiscAmount);`

---

### Table 37.InitOutstanding

- Depth: 2
- Call path: Page 402.UpdateVATOnSalesLines → Table 37.UpdateVATOnLines → Table 37.InitOutstanding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.UpdateItemChargeAssgnt

- Depth: 2
- Call path: Page 402.UpdateVATOnSalesLines → Table 37.UpdateVATOnLines → Table 37.UpdateItemChargeAssgnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5809 | MODIFY | 1 |
| Table 5809 | READ | 9 |
| Table 5809 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3707` — `ERROR(Text055,FIELDCAPTION("Quantity Invoiced"),FIELDCAPTION("Qty. Assigned"),FIELDCAPTION("Qty. to Assign"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3709` — `ItemChargeAssgntSales.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3710` — `ItemChargeAssgntSales.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3711` — `ItemChargeAssgntSales.SETRANGE("Document No.","Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3712` — `ItemChargeAssgntSales.SETRANGE("Document Line No.","Line No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:3713` — `ItemChargeAssgntSales.CALCSUMS("Qty. to Assign");`
- **record_filter** — IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3716` — `ItemChargeAssgntSales.SETFILTER("Qty. Assigned",'<>0');`
- **error** — IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) THEN → IF (NOT ItemChargeAssgntSales.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3718-3719` — `ERROR(Text026,
            FIELDCAPTION(Amount));`
- **record_filter** — IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3720` — `ItemChargeAssgntSales.SETRANGE("Qty. Assigned");`
- **record_write** — IF (ItemChargeAssgntSales.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3750` — `ItemChargeAssgntSales.MODIFY;`

---

### Table 37.ZeroAmountLine

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Table 37.CalcVATAmountLines → Table 37.ZeroAmountLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF (Type = Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4830` — `EXIT(TRUE);`
- **exit** — IF (Quantity = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4832` — `EXIT(TRUE);`
- **exit** — IF ("Unit Price" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4834` — `EXIT(TRUE);`
- **exit** — IF (QtyType = QtyType::Invoicing) THEN → IF ("Qty. to Invoice" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4837` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4838` — `EXIT(FALSE);`

---

### Table 4.Initialize

- Depth: 2
- Call path: Page 402.UpdatePrepmtAmount → Codeunit 442.UpdatePrepmtAmountOnSaleslines → Table 4.Initialize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.InitRoundingPrecision

- Depth: 2
- Call path: Page 402.RefreshOnAfterGetRecord → Table 37.CalcVATAmountLines → Table 4.InitRoundingPrecision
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
- Call path: Page 402.RefreshOnAfterGetRecord → Table 37.CalcVATAmountLines → Table 4.VATRoundingDirection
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
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 378.PrepmtGetAnyExtText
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

### Codeunit 442.AmountToLCY

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt → Codeunit 442.RoundAmounts → Codeunit 442.AmountToLCY
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:522-526` — `WITH SalesHeader DO
        EXIT(
          ROUND(
            CurrExchRate.ExchangeAmtFCYToLCY("Posting Date","Currency Code",TotalAmt,"Currency Factor")) -
          PrevTotalAmt);`

---

### Codeunit 442.FillInvLineBuffer

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt → Codeunit 442.BuildInvLineBuffer → Codeunit 442.FillInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.GetInvRoundingAccNo

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.InitInvoiceRoundingLine → Codeunit 442.GetInvRoundingAccNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 92 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:706` — `CustPostingGr.GET(CustomerPostingGroup);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:707` — `CustPostingGr.TESTFIELD("Invoice Rounding Account");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:708` — `GLAcc.GET(CustPostingGr."Invoice Rounding Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:709` — `EXIT(CustPostingGr."Invoice Rounding Account");`

---

### Codeunit 442.InsertInvoiceRounding

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt → Codeunit 442.BuildInvLineBuffer → Codeunit 442.InsertInvoiceRounding
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:807` — `EXIT(TRUE);`

---

### Codeunit 442.Invoice

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.PrepmtAmount

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.CalcVATAmountLines → Codeunit 442.PrepmtAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1325-1328` — `WITH SalesLine DO
        CASE DocumentType OF
          DocumentType::Statistic:
            EXIT("Prepmt. Line Amount");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1329-1330` — `DocumentType::Invoice:
            EXIT("Prepmt. Line Amount" - "Prepmt. Amt. Inv.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1332` — `EXIT("Prepmt. Amt. Inv." - "Prepmt Amt Deducted");`

---

### Codeunit 442.PrepmtVATDiffAmount

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.CalcVATAmountLines → Codeunit 442.PrepmtVATDiffAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1494-1497` — `WITH SalesLine DO
        CASE DocumentType OF
          DocumentType::Statistic:
            EXIT("Prepayment VAT Difference");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1498-1499` — `DocumentType::Invoice:
            EXIT("Prepayment VAT Difference");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1501` — `EXIT("Prepmt VAT Diff. to Deduct");`

---

### Codeunit 5836.CalcSalesLineCostLCY

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.DivideAmount

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.DivideAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3542` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3552` — `TempVATAmountLine.GET("VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0);`
- **record_write** — IF (NOT TempVATAmountLineRemainder.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3558` — `TempVATAmountLineRemainder.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3644` — `TempVATAmountLineRemainder.MODIFY;`

---

### Codeunit 80.DividePrepmtAmountLCY

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.DividePrepmtAmountLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.GetCurrency

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.GetCurrency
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
  - Evidence: `Codeunit80.txt:3534` — `Currency.GET("Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3535` — `Currency.TESTFIELD("Amount Rounding Precision");`

---

### Codeunit 80.GetGLSetup

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.GetGLSetup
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
  - Evidence: `Codeunit80.txt:6175` — `GLSetup.GET;`

---

### Codeunit 80.GetSalesLineAdjCostLCY

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.GetSalesLineAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — CASE (TRUE) = "Shipment No." <> '',"Return Receipt No." <> '' (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3969` — `EXIT(AdjCostLCY);`
- **exit** — CASE (TRUE) = QtyType = QtyType::General (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3971` — `EXIT(ROUND("Outstanding Quantity" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] → IF ("Qty. to Invoice" > "Qty. to Ship") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3975` — `EXIT(ROUND("Qty. to Ship" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::Order,"Document Type"::Invoice] (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3976` — `EXIT(ROUND("Qty. to Invoice" * "Unit Cost (LCY)"));`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] → IF ("Qty. to Invoice" > "Return Qty. to Receive") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3981` — `EXIT(ROUND("Return Qty. to Receive" * "Unit Cost (LCY)") + AdjCostLCY);`
- **exit** — CASE (TRUE) = "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"] (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3982` — `EXIT(ROUND("Qty. to Invoice" * "Unit Cost (LCY)"));`

---

### Codeunit 80.InsertedPrepmtVATBaseToDeduct

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.InsertedPrepmtVATBaseToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5564` — `EXIT(PrepmtVATBaseToDeduct);`

---

### Codeunit 80.InvoiceRounding

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.InvoiceRounding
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
  - Evidence: `Codeunit80.txt:3759` — `Currency.TESTFIELD("Invoice Rounding Precision");`
- **record_lookup** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3769` — `CustPostingGr.GET(SalesHeader."Customer Posting Group");`
- **record_validation** — IF (InvoiceRoundingAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:3770` — `CustPostingGr.TESTFIELD("Invoice Rounding Account");`

---

### Codeunit 80.MAX

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.MAX
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (number1 > number2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6304` — `EXIT(number1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6305` — `EXIT(number2);`

---

### Codeunit 80.RoundAmount

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.TestGetShipmentPPmtAmtToDeduct

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.TestGetShipmentPPmtAmtToDeduct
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
  - Evidence: `Codeunit80.txt:5989` — `SalesLine2.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5990` — `SalesLine2.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5991` — `SalesLine2.SETFILTER(Quantity,'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5992` — `SalesLine2.SETFILTER("Qty. to Invoice",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5993` — `SalesLine2.SETFILTER("Shipment No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5994` — `SalesLine2.SETFILTER("Prepmt Amt to Deduct",'<>0');`
- **exit** — IF (SalesLine2.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5996` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5997` — `SalesLine2.SETRANGE("Prepmt Amt to Deduct");`
- **record_lookup** — IF (SalesLine2.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6000-6002` — `REPEAT
          IF SalesShptLine.GET(SalesLine2."Shipment No.",SalesLine2."Shipment Line No.") THEN BEGIN
            TempSalesLine3 := SalesLine2;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6003` — `TempSalesLine3.INSERT;`
- **record_write** — IF (NOT TempTotalSalesLine.GET(SalesLine2."Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6012` — `TempTotalSalesLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6017` — `TempTotalSalesLine.MODIFY;`
- **record_lookup** — IF (TempSalesLine3.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6022-6028` — `REPEAT
          IF TempSalesShptLine.GET(TempSalesLine3."Shipment No.",TempSalesLine3."Shipment Line No.") THEN BEGIN
            IF SalesLine2.GET(TempSalesLine3."Document Type"::Order,TempSalesShptLine."Order No.",TempSalesShptLine."Order Line No.") THEN
              IF TempTotalSalesLine.GET(
                   TempSalesLine3."Document Type"::Order,TempSalesShptLine."Order No.",TempSalesShptLine."Order Line No.")
              THEN BEGIN
                MaxAmtToDeduct := SalesLine2."Prepmt. Amt. Inv." - SalesLine2."Prepmt Amt Deducted";`
- **error** — IF (TempTotalSalesLine."Prepmt Amt to Deduct" > MaxAmtToDeduct) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6031` — `ERROR(STRSUBSTNO(Text050,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`
- **error** — IF ((TempTotalSalesLine."Qty. to Invoice" = SalesLine2.Quantity - SalesLine2."Quantity Invoiced") AND
                   (TempTotalSalesLine."Prepmt Amt to Deduct" <> MaxAmtToDeduct)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6036` — `ERROR(STRSUBSTNO(Text051,SalesLine2.FIELDCAPTION("Prepmt Amt to Deduct"),MaxAmtToDeduct));`

---

### Table 37.GetSalesHeader

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Table 37.CalcVATAmountLines → Table 37.GetLineAmountToHandle → Table 37.GetSalesHeader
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

### Table 37.GetSalesSetup

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Table 37.CalcVATAmountLines → Table 37.GetCPGInvRoundAcc → Table 37.GetSalesSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT SalesSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3540` — `SalesSetup.GET;`

---

### Table 37.InitOutstandingAmount

- Depth: 3
- Call path: Page 402.UpdateVATOnSalesLines → Table 37.UpdateVATOnLines → Table 37.InitOutstanding → Table 37.InitOutstandingAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.SetHasBeenShown

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Table 37.SetHasBeenShown
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.InvoiceRoundingDirection

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.InitInvoiceRoundingLine → Table 4.InvoiceRoundingDirection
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
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt → Codeunit 442.RoundAmounts → Table 461.IncrAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 461.InsertInvLineBuffer

- Depth: 3
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt → Codeunit 442.BuildInvLineBuffer → Table 461.InsertInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 378.ReadLines

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 378.PrepmtGetAnyExtText → Codeunit 378.ReadLines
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

### Codeunit 442.Code

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 461 | DELETEALL | 1 |
| Table 113 | INSERT | 1 |
| Table 115 | INSERT | 1 |
| Table 461 | MODIFY | 1 |
| Table 18 | READ | 2 |
| Table 21 | READ | 2 |
| Table 242 | READ | 1 |
| Table 311 | READ | 1 |
| Table 461 | READ | 8 |
| Table 98 | READ | 1 |
| Table 112 | REF | 1 |
| Table 113 | REF | 1 |
| Table 114 | REF | 1 |
| Table 115 | REF | 1 |
| Table 113 | WRITE | 1 |
| Table 115 | WRITE | 1 |
| Table 461 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:97` — `GLSetup.GET;`
- **error** — IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:108` — `ERROR(Text001);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:113` — `Cust.GET("Sell-to Customer No.");`
- **record_lookup** — IF ("Bill-to Customer No." <> "Sell-to Customer No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:116` — `Cust.GET("Bill-to Customer No.");`
- **commit** — CASE (DocumentType) = DocumentType::Invoice → IF ("Prepayment No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:131` — `COMMIT;`
- **commit** — CASE (DocumentType) = DocumentType::"Credit Memo" → IF ("Prepmt. Cr. Memo No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:144` — `COMMIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:159` — `SalesSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:160` — `SourceCodeSetup.GET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:203` — `PrepmtInvBuffer.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:208` — `PrepmtInvBuffer.FIND('-');`
- **record_write** — CASE (DocumentType) = DocumentType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:250` — `SalesInvLine.INSERT;`
- **record_write** — CASE (DocumentType) = DocumentType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:286` — `SalesCrMemoLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:298` — `PrepmtInvBuffer.SETRANGE(Adjustment,FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:299` — `PrepmtInvBuffer.FINDSET(TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:309` — `PrepmtInvBuffer.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:312` — `PrepmtInvBuffer.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:313` — `PrepmtInvBuffer.SETCURRENTKEY(Adjustment);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:314` — `PrepmtInvBuffer.FIND('+');`
- **record_lookup** — IF ("Bal. Account No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:419` — `CustLedgEntry.FINDLAST;`
- **record_calculation** — IF ("Bal. Account No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:446` — `CustLedgEntry.CALCFIELDS(Amount);`

---

### Codeunit 442.CreateDimensions

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt → Codeunit 442.BuildInvLineBuffer → Codeunit 442.InsertInvoiceRounding → Codeunit 442.CreateDimensions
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
| Table 18 | REF | 1 |
| Table 5714 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1440` — `SourceCodeSetup.GET;`

---

### Codeunit 442.FillInvLineBufKey

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt → Codeunit 442.BuildInvLineBuffer → Codeunit 442.FillInvLineBuffer → Codeunit 442.FillInvLineBufKey
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcSalesLineRcptAdjCostLCY

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY → Codeunit 5836.CalcSalesLineRcptAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcSalesLineShptAdjCostLCY

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY → Codeunit 5836.CalcSalesLineShptAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.AdjustInvLineWith100PctPrepmt

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.TestGetShipmentPPmtAmtToDeduct → Codeunit 80.AdjustInvLineWith100PctPrepmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 1 |
| Table 37 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesInvoiceLine."Prepayment %" = 100) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6049` — `SalesOrderLine.FIND;`
- **record_write** — IF (SalesInvoiceLine."Prepayment %" = 100) THEN → IF (TempTotalSalesLine."Qty. to Invoice" = SalesOrderLine.Quantity - SalesOrderLine."Quantity Invoiced") THEN → IF (DiffAmtToDeduct <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:6057` — `SalesInvoiceLine.MODIFY;`

---

### Codeunit 80.GetLineDataFromOrder

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.InsertedPrepmtVATBaseToDeduct → Codeunit 80.GetLineDataFromOrder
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
  - Evidence: `Codeunit80.txt:5698-5699` — `WITH SalesLine DO BEGIN
        SalesShptLine.GET("Shipment No.","Shipment Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5700` — `SalesOrderLine.GET("Document Type"::Order,SalesShptLine."Order No.",SalesShptLine."Order Line No.");`

---

### Codeunit 80.GetPrepmtDiffToLineAmount

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.DivideAmount → Codeunit 80.GetPrepmtDiffToLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5836-5839` — `WITH TempPrepmtDeductLCYSalesLine DO
        IF SalesLine."Prepayment %" = 100 THEN
          IF GET(SalesLine."Document Type",SalesLine."Document No.",SalesLine."Line No.") THEN
            EXIT("Prepmt Amt to Deduct" - "Line Amount");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5840` — `EXIT(0);`

---

### Codeunit 80.GetQtyToInvoice

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.InsertedPrepmtVATBaseToDeduct → Codeunit 80.GetQtyToInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Qty. to Invoice" > AllowedQtyToInvoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5688` — `EXIT(AllowedQtyToInvoice);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5689` — `EXIT("Qty. to Invoice");`

---

### Codeunit 80.IncrAmount

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount → Codeunit 80.IncrAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.Increment

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount → Codeunit 80.Increment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.UpdatePrepmtAmountInvBuf

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.DividePrepmtAmountLCY → Codeunit 80.UpdatePrepmtAmountInvBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.VATExchangeAmtFCYToLCY

- Depth: 4
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount → Table 330.VATExchangeAmtFCYToLCY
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
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 11.DateNotAllowed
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
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 12.RunWithCheck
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
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 396.GetNextNo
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
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt → Codeunit 442.BuildInvLineBuffer → Codeunit 442.InsertInvoiceRounding → Codeunit 442.CreateDimensions → Codeunit 408.GetDefaultDimID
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

### Codeunit 442.AdjustInvLineBuffers

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.AdjustInvLineBuffers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.CheckDim

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.CheckDim
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1299` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1300` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1301` — `SalesLine.SETFILTER(Type,'<>%1',SalesLine.Type::" ");`

---

### Codeunit 442.CheckOpenPrepaymentLines

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.CheckOpenPrepaymentLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:486-488` — `REPEAT
            IF PrepmtAmount(SalesLine,DocumentType) <> 0 THEN
              EXIT(TRUE);`

---

### Codeunit 442.CompressInvLineBuffer

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.CompressInvLineBuffer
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

- **exit** — IF (SalesHeader."Compress Prepayment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:858` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:860-861` — `WITH PrepmtInvBuffer2 DO BEGIN
        PrepmtInvBuffer.FIND('-');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:872` — `PrepmtInvBuffer.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:877` — `PrepmtInvBuffer.INSERT;`

---

### Codeunit 442.CopyCommentLines

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.CopyCommentLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 44 | INSERT | 1 |
| Table 112 | REF | 1 |
| Table 114 | REF | 1 |
| Table 44 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:902` — `SalesCommentLine2.INSERT;`

---

### Codeunit 442.GetCalcPmtDiscOnCrMemos

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.GetCalcPmtDiscOnCrMemos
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
  - Evidence: `Codeunit442.txt:1606` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1607` — `PaymentTerms.GET(PrepmtPmtTermsCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1608` — `EXIT(PaymentTerms."Calc. Pmt. Disc. on Cr. Memos");`

---

### Codeunit 442.GetPrepmtAccNo

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.SumPrepmt → Codeunit 442.BuildInvLineBuffer → Codeunit 442.FillInvLineBuffer → Codeunit 442.FillInvLineBufKey → Codeunit 442.GetPrepmtAccNo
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
  - Evidence: `Codeunit442.txt:684` — `GenPostingSetup.GET(GenBusPostingGroup,GenProdPostingGroup);`
- **record_validation** — IF ((GenBusPostingGroup <> GenPostingSetup."Gen. Bus. Posting Group") OR
         (GenProdPostingGroup <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:685` — `GenPostingSetup.TESTFIELD("Sales Prepayments Account");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:687` — `EXIT(GenPostingSetup."Sales Prepayments Account");`

---

### Codeunit 442.GetSalesLinesToDeduct

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.GetSalesLinesToDeduct
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 37 | READ | 2 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1475` — `SalesLines.INSERT;`

---

### Codeunit 442.InsertExtendedText

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.InsertExtendedText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 113 | INSERT | 1 |
| Table 115 | INSERT | 1 |
| Table 113 | REF | 1 |
| Table 115 | REF | 1 |
| Table 113 | WRITE | 1 |
| Table 115 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (TempExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:925` — `SalesInvLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:932` — `SalesCrMemoLine.INSERT;`

---

### Codeunit 442.InsertSalesCrMemoHeader

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.InsertSalesCrMemoHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 114 | INSERT | 1 |
| Table 114 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1597` — `SalesCrMemoHeader.INSERT;`

---

### Codeunit 442.InsertSalesInvHeader

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.InsertSalesInvHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | INSERT | 1 |
| Table 112 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1570` — `SalesInvHeader.INSERT;`

---

### Codeunit 442.PrepmtDocTypeToDocType

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.PrepmtDocTypeToDocType
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE (DocumentType) = DocumentType::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1459` — `EXIT(2);`
- **exit** — CASE (DocumentType) = DocumentType::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1461` — `EXIT(3);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1463` — `EXIT(2);`

---

### Codeunit 442.RunGenJnlPostLine

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.RunGenJnlPostLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.UpdateSalesDocument

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.UpdateSalesDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 2 |
| Table 37 | READ | 8 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1507-1508` — `WITH SalesHeader DO BEGIN
        SalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1509` — `SalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1510` — `SalesLine.SETRANGE("Document No.","No.");`
- **record_filter** — IF (DocumentType = DocumentType::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1514` — `SalesLine.SETFILTER("Prepmt. Line Amount",'<>0');`
- **record_write** — IF (DocumentType = DocumentType::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1524` — `SalesLine.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1530` — `SalesLine.SETFILTER("Prepmt. Amt. Inv.",'<>0');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1546` — `SalesLine.MODIFY;`

---

### Codeunit 442.ValidatePaymentMethod

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.ValidatePaymentMethod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 289 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (SalesHeader."Payment Method Code" <> '') THEN → IF (PaymentMethod.GET(SalesHeader."Payment Method Code")) THEN → IF (PaymentMethod."Payment Processor" = PaymentMethod."Payment Processor"::"Dynamics Online") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1487` — `PaymentMethod.FIELDERROR("Payment Processor");`

---

### Codeunit 5836.CalcReturnRcptLineCostLCY

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY → Codeunit 5836.CalcSalesLineRcptAdjCostLCY → Codeunit 5836.CalcReturnRcptLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:768-770` — `WITH ReturnRcptLine DO BEGIN
        IF (Quantity = 0) OR (Type = Type::"Charge (Item)") THEN
          EXIT(0);`
- **exit** — IF (Type = Type::Item) THEN → IF (ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:775` — `EXIT(0);`

---

### Codeunit 5836.CalcSalesShptLineCostLCY

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY → Codeunit 5836.CalcSalesLineShptAdjCostLCY → Codeunit 5836.CalcSalesShptLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:746-748` — `WITH SalesShptLine DO BEGIN
        IF (Quantity = 0) OR (Type = Type::"Charge (Item)") THEN
          EXIT(0);`
- **exit** — IF (Type = Type::Item) THEN → IF (ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:753` — `EXIT(0);`

---

### Codeunit 80.CalcRoundedAmount

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.DividePrepmtAmountLCY → Codeunit 80.UpdatePrepmtAmountInvBuf → Codeunit 80.CalcRoundedAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5785` — `EXIT(AmountRnded);`

---

### Table 18.CheckBlockedCustOnDocs

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Table 18.CheckBlockedCustOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 461.ReverseAmounts

- Depth: 5
- Call path: Page 402.RefreshOnAfterGetRecord → Codeunit 442.GetSalesLines → Codeunit 442.ApplyFilter → Codeunit 442.Invoice → Codeunit 442.Code → Table 461.ReverseAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Page 402.CheckAllowInvDisc

IF condition: NOT AllowInvDisc
- Source: Page402.txt:975
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AllowInvDisc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 402.GetCaptionClass

IF condition: "Prices Including VAT" XOR ReverseCaption
- Source: Page402.txt:948
- Table field references:
  - Rec -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReverseCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 402.GetVATSpecification

CASE condition: QtyType
- Source: Page402.txt:801
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 402.Pct

IF condition: Denominator = 0
- Source: Page402.txt:981
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Denominator
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 402.RefreshOnAfterGetRecord

IF condition: PrevNo = "No."
- Source: Page402.txt:670
- Table field references:
  - Rec -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PrevNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: i
- Source: Page402.txt:687
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i = 3
- Source: Page402.txt:700
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrevNo = "No.") = True -> CASE i IN (1)
    - Unresolved incoming values: i
  - Incoming path 2: IF (PrevNo = "No.") = True -> CASE i IN (2)
    - Unresolved incoming values: i
  - Incoming path 3: IF (PrevNo = "No.") = True -> CASE i IN (3)
    - Unresolved incoming values: i
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLineLCY[i].Amount <> 0
- Source: Page402.txt:704
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrevNo = "No.") = True -> CASE i IN (1) -> IF (i = 3) = True
    - Unresolved incoming values: TotalSalesLineLCY, i
  - Incoming path 2: IF (PrevNo = "No.") = True -> CASE i IN (2) -> IF (i = 3) = True
    - Unresolved incoming values: TotalSalesLineLCY, i
  - Incoming path 3: IF (PrevNo = "No.") = True -> CASE i IN (3) -> IF (i = 3) = True
    - Unresolved incoming values: TotalSalesLineLCY, i
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Page402.txt:707
- Table field references:
  - Rec -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrevNo = "No.") = True -> CASE i IN (1) -> IF (i = 3) = True -> IF (TotalSalesLineLCY[i].Amount <> 0) = True
  - Incoming path 2: IF (PrevNo = "No.") = True -> CASE i IN (2) -> IF (i = 3) = True -> IF (TotalSalesLineLCY[i].Amount <> 0) = True
  - Incoming path 3: IF (PrevNo = "No.") = True -> CASE i IN (3) -> IF (i = 3) = True -> IF (TotalSalesLineLCY[i].Amount <> 0) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Page402.txt:725
- Table field references:
  - Rec -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrevNo = "No.") = True -> CASE i IN (1) -> IF (i = 3) = True -> IF (TotalSalesLineLCY[i].Amount <> 0) = True -> IF ("Prices Including VAT") = True
  - Incoming path 2: IF (PrevNo = "No.") = True -> CASE i IN (2) -> IF (i = 3) = True -> IF (TotalSalesLineLCY[i].Amount <> 0) = True -> IF ("Prices Including VAT") = True
  - Incoming path 3: IF (PrevNo = "No.") = True -> CASE i IN (3) -> IF (i = 3) = True -> IF (TotalSalesLineLCY[i].Amount <> 0) = True -> IF ("Prices Including VAT") = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET("Bill-to Customer No.")
- Source: Page402.txt:731
- Table field references:
  - Rec -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrevNo = "No.") = True -> CASE i IN (1) -> IF (i = 3) = True -> IF (TotalSalesLineLCY[i].Amount <> 0) = True -> IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True
  - Incoming path 2: IF (PrevNo = "No.") = True -> CASE i IN (2) -> IF (i = 3) = True -> IF (TotalSalesLineLCY[i].Amount <> 0) = True -> IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True
  - Incoming path 3: IF (PrevNo = "No.") = True -> CASE i IN (3) -> IF (i = 3) = True -> IF (TotalSalesLineLCY[i].Amount <> 0) = True -> IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Page402.txt:736
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 402.UpdateHeaderInfo

IF condition: "Prices Including VAT"
- Source: Page402.txt:764
- Table field references:
  - Rec -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Page402.txt:772
- Table field references:
  - Rec -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prices Including VAT") = True
  - Incoming path 2: IF ("Prices Including VAT") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Page402.txt:776
- Table field references:
  - Rec -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True
  - Incoming path 2: IF ("Prices Including VAT") = False -> IF ("Prices Including VAT") = True
  - Incoming path 3: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Date" = 0D
- Source: Page402.txt:777
- Table field references:
  - Rec -> Table 36 (Sales Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Prices Including VAT") = False -> IF ("Prices Including VAT") = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = False -> IF ("Currency Code" <> '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLineLCY[IndexNo].Amount = 0
- Source: Page402.txt:787
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True -> IF ("Currency Code" <> '') = True -> IF ("Posting Date" = 0D) = True
    - Unresolved incoming values: TotalSalesLineLCY, IndexNo
  - Incoming path 2: IF ("Prices Including VAT") = False -> IF ("Prices Including VAT") = True -> IF ("Currency Code" <> '') = True -> IF ("Posting Date" = 0D) = True
    - Unresolved incoming values: TotalSalesLineLCY, IndexNo
  - Incoming path 3: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = False -> IF ("Currency Code" <> '') = True -> IF ("Posting Date" = 0D) = True
    - Unresolved incoming values: TotalSalesLineLCY, IndexNo
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLineLCY[IndexNo].Amount = 0
- Source: Page402.txt:793
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = True -> IF ("Currency Code" <> '') = True -> IF ("Posting Date" = 0D) = True -> IF (TotalSalesLineLCY[IndexNo].Amount = 0) = True
    - Unresolved incoming values: TotalSalesLineLCY, IndexNo
  - Incoming path 2: IF ("Prices Including VAT") = False -> IF ("Prices Including VAT") = True -> IF ("Currency Code" <> '') = True -> IF ("Posting Date" = 0D) = True -> IF (TotalSalesLineLCY[IndexNo].Amount = 0) = True
    - Unresolved incoming values: TotalSalesLineLCY, IndexNo
  - Incoming path 3: IF ("Prices Including VAT") = True -> IF ("Prices Including VAT") = False -> IF ("Currency Code" <> '') = True -> IF ("Posting Date" = 0D) = True -> IF (TotalSalesLineLCY[IndexNo].Amount = 0) = True
    - Unresolved incoming values: TotalSalesLineLCY, IndexNo
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 402.UpdateInvDiscAmount

IF condition: NOT (ModifiedIndexNo IN [1,2])
- Source: Page402.txt:842
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ModifiedIndexNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvoicedLineExists
- Source: Page402.txt:845
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True
    - Unresolved incoming values: InvoicedLineExists
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False
    - Unresolved incoming values: InvoicedLineExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(UpdateInvDiscountQst,FALSE)
- Source: Page402.txt:846
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True
    - Unresolved incoming values: UpdateInvDiscountQst
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True
    - Unresolved incoming values: UpdateInvDiscountQst
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifiedIndexNo = 1
- Source: Page402.txt:849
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
- Source: Page402.txt:854
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 850)
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 850)
  - Incoming path 3: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 850)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1
- Source: Page402.txt:857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True
    - Unresolved incoming values: TotalSalesLine, ModifiedIndexNo, InvDiscBaseAmount
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True
    - Unresolved incoming values: TotalSalesLine, ModifiedIndexNo, InvDiscBaseAmount
  - Incoming path 3: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True
    - Unresolved incoming values: TotalSalesLine, ModifiedIndexNo, InvDiscBaseAmount
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ModifiedIndexNo = 2) AND PartialInvoicing
- Source: Page402.txt:867
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalSalesLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True
    - PartialInvoicing := (TotalSalesLine[1]."Line Amount" <> TotalSalesLine[2]."Line Amount") (source line 863)
      - Upstream TotalSalesLine has no tracked assignment on this path
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 2: IF (NOT (ModifiedIndexNo IN [1,2])) = False -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalSalesLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True
    - PartialInvoicing := (TotalSalesLine[1]."Line Amount" <> TotalSalesLine[2]."Line Amount") (source line 863)
      - Upstream TotalSalesLine has no tracked assignment on this path
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 3: IF (NOT (ModifiedIndexNo IN [1,2])) = True -> IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalSalesLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True
    - PartialInvoicing := (TotalSalesLine[1]."Line Amount" <> TotalSalesLine[2]."Line Amount") (source line 863)
      - Upstream TotalSalesLine has no tracked assignment on this path
    - Unresolved incoming values: ModifiedIndexNo
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PartialInvoicing
- Source: Page402.txt:872
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalSalesLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True
    - PartialInvoicing := (TotalSalesLine[1]."Line Amount" <> TotalSalesLine[2]."Line Amount") (source line 863)
      - Upstream TotalSalesLine has no tracked assignment on this path
  - Incoming path 2: IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalSalesLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True
    - PartialInvoicing := (TotalSalesLine[1]."Line Amount" <> TotalSalesLine[2]."Line Amount") (source line 863)
      - Upstream TotalSalesLine has no tracked assignment on this path
  - Incoming path 3: IF (InvoicedLineExists) = True -> IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalSalesLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True
    - PartialInvoicing := (TotalSalesLine[1]."Line Amount" <> TotalSalesLine[2]."Line Amount") (source line 863)
      - Upstream TotalSalesLine has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifiedIndexNo = 1
- Source: Page402.txt:873
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalSalesLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True -> IF (NOT PartialInvoicing) = True
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 2: IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = True -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalSalesLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True -> IF (NOT PartialInvoicing) = True
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 3: IF (NOT CONFIRM(UpdateInvDiscountQst,FALSE)) = False -> IF (ModifiedIndexNo = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> IF (TotalSalesLine[ModifiedIndexNo]."Inv. Discount Amount" / InvDiscBaseAmount > 1) = True -> IF ((ModifiedIndexNo = 2) AND PartialInvoicing) = True -> IF (NOT PartialInvoicing) = True
    - Unresolved incoming values: ModifiedIndexNo
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (i = 2) AND PartialInvoicing
- Source: Page402.txt:888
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
- Source: Page402.txt:889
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
- Source: Page402.txt:891
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine2.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 890)
  - Incoming path 2: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine2.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 890)
  - Incoming path 3: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True
    - InvDiscBaseAmount := TempVATAmountLine2.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 890)
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvDiscBaseAmount = 0
- Source: Page402.txt:900
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = False
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 899)
  - Incoming path 2: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = False
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 899)
  - Incoming path 3: CASE  -> CASE  -> IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = False
    - InvDiscBaseAmount := TempVATAmountLine1.GetTotalInvDiscBaseAmount(FALSE,"Currency Code") (source line 899)
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifiedIndexNo = 1
- Source: Page402.txt:913
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 2: IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ModifiedIndexNo
  - Incoming path 3: IF ((i = 2) AND PartialInvoicing) = True -> IF (IndexNo[i] = 1) = True -> IF (InvDiscBaseAmount = 0) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: ModifiedIndexNo
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 402.UpdatePrepmtAmount

IF condition: "Prices Including VAT"
- Source: Page402.txt:938
- Table field references:
  - Rec -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 402.UpdateTotalAmount

IF condition: "Prices Including VAT"
- Source: Page402.txt:822
- Table field references:
  - Rec -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 402.UpdateVATOnSalesLines

IF condition: TempVATAmountLine1.GetAnyLineModified
- Source: Page402.txt:958
- Table field references:
  - TempVATAmountLine1.GetAnyLineModified: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempVATAmountLine1.GetAnyLineModified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine2.GetAnyLineModified
- Source: Page402.txt:960
- Table field references:
  - TempVATAmountLine2.GetAnyLineModified: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempVATAmountLine1.GetAnyLineModified) = True
    - Unresolved incoming values: TempVATAmountLine2.GetAnyLineModified
  - Incoming path 2: IF (TempVATAmountLine1.GetAnyLineModified) = False
    - Unresolved incoming values: TempVATAmountLine2.GetAnyLineModified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.GetSalesLines

IF condition: FromSalesLine.FIND('-')
- Source: Codeunit442.txt:1256
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Invoice Rounding"
- Source: Codeunit442.txt:1263
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesLine.FIND('-')) = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InitInvoiceRoundingLine(SalesHeader,TotalAmt,InvRoundingSalesLine)
- Source: Codeunit442.txt:1269
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesLine.FIND('-')) = True -> IF (SalesSetup."Invoice Rounding") = True
    - TotalAmt := ToSalesLine."Prepmt. Amt. Incl. VAT" (source line 1267)
      - Upstream ToSalesLine."Prepmt. Amt. Incl. VAT" has no tracked assignment on this path
    - Unresolved incoming values: SalesHeader, InvRoundingSalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType <> DocumentType::"Credit Memo"
- Source: Codeunit442.txt:1275
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesLine.FIND('-')) = True -> IF (SalesSetup."Invoice Rounding") = True -> IF (InitInvoiceRoundingLine(SalesHeader,TotalAmt,InvRoundingSalesLine)) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (FromSalesLine.FIND('-')) = True -> IF (SalesSetup."Invoice Rounding") = True -> IF (InitInvoiceRoundingLine(SalesHeader,TotalAmt,InvRoundingSalesLine)) = False
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.SumPrepmt

IF condition: PrepmtInvBuf.FIND('-')
- Source: Codeunit442.txt:1229
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtInvBuf."VAT %" <> PrevVATPct
- Source: Codeunit442.txt:1233
- Table field references:
  - PrepmtInvBuf -> Table 461 (Prepayment Inv. Line Buffer).VAT % [Field 16, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtInvBuf.FIND('-')) = True
    - Unresolved incoming values: PrepmtInvBuf."VAT %", PrevVATPct
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DifVATPct OR (PrepmtInvBuf."VAT %" = 0)
- Source: Codeunit442.txt:1240
- Table field references:
  - PrepmtInvBuf -> Table 461 (Prepayment Inv. Line Buffer).VAT % [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtInvBuf.FIND('-')) = True -> IF (PrepmtInvBuf."VAT %" <> PrevVATPct) = True
    - DifVATPct := TRUE (source line 1234)
    - Unresolved incoming values: PrepmtInvBuf."VAT %"
  - Incoming path 2: IF (PrepmtInvBuf.FIND('-')) = True -> IF (PrepmtInvBuf."VAT %" <> PrevVATPct) = False
    - Unresolved incoming values: DifVATPct, PrepmtInvBuf."VAT %"
  - Incoming path 3: IF (PrepmtInvBuf.FIND('-')) = False
    - Unresolved incoming values: DifVATPct, PrepmtInvBuf."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.UpdatePrepmtAmountOnSaleslines

IF condition: FIND('-')
- Source: Codeunit442.txt:1405
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalLineAmount = 0
- Source: Codeunit442.txt:1413
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: TotalLineAmount
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: TotalLineAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])
- Source: Codeunit442.txt:1415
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
- Source: Codeunit442.txt:1417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (TotalLineAmount = 0) = True -> IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) = True
  - Incoming path 2: IF (FIND('-')) = False -> IF (TotalLineAmount = 0) = True -> IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) = True
  - Incoming path 3: IF (FIND('-')) = True -> IF (TotalLineAmount = 0) = False -> IF (NOT (NewTotalPrepmtAmount IN [TotalPrepmtAmtInv ..TotalLineAmount])) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CalcInsentifTambahanLineAmt

IF condition: SalesLine.FIND('-')
- Source: Codeunit80.txt:7299
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.Quantity <> 0
- Source: Codeunit80.txt:7304
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: SalesLine.Quantity
  - Incoming path 2: IF (SalesLine.FIND('-')) = False
    - Unresolved incoming values: SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLines

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit80.txt:3844
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLinesTemp

IF condition: TotalSalesLineLCY.Amount = 0
- Source: Codeunit80.txt:3878
- Table field references:
  - TotalSalesLineLCY -> Table 37 (Sales Line).Amount [Field 29, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TotalSalesLineLCY.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalSalesLine."VAT %" = 0
- Source: Codeunit80.txt:3883
- Table field references:
  - TotalSalesLine -> Table 37 (Sales Line).VAT % [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TotalSalesLineLCY.Amount = 0) = True
    - Unresolved incoming values: TotalSalesLine."VAT %"
  - Incoming path 2: IF (TotalSalesLineLCY.Amount = 0) = False
    - Unresolved incoming values: TotalSalesLine."VAT %"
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

### Table 37.CalcVATAmountLines

IF condition: SalesHeader."Currency Code" = ''
- Source: Table37.txt:3973
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Table37.txt:3983
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calculation Type"::"Sales Tax"]
- Source: Table37.txt:3988
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)
- Source: Table37.txt:3992
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: Table37.txt:4004
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table37.txt:4009
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table37.txt:4015
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::General) -> IF ("Allow Invoice Disc.") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Table37.txt:4021
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Shipment No." = ''
- Source: Table37.txt:4025
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Return Receipt No." = ''
- Source: Table37.txt:4037
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND …
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table37.txt:4054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = False
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Receipt No." = '') = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount
- Source: Table37.txt:4057
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Invoice Discount Calculation [Field 121, Option]
- Option member: Invoice Discount Calculation::Amount - unverified; allowed values: None, %, Amoun
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = True -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation"
  - Incoming path 2: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = False -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation"
  - Incoming path 3: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Receipt No." = '') = True -> IF ("Allow Invoice Disc.") = True
    - Unresolved incoming values: SalesHeader."Invoice Discount Calculation"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table37.txt:4065
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice]) AND                … -> IF ("Shipment No." = '') = False -> IF ("Allow Invoice Disc.") = True -> IF (SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount) = True
  - Incoming path 3: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Invoicing) -> CASE TRUE IN (("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) AND … -> IF ("Return Receipt No." = '') = True -> IF ("Allow Invoice Disc.") = True -> IF (SalesHeader."Invoice Discount Calculation" <> SalesHeader."Invoice Discount Calculation"::Amount) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table37.txt:4071
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table37.txt:4082
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment Line"
- Source: Table37.txt:4089
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = True
  - Incoming path 2: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = False -> IF ("Allow Invoice Disc.") = True
  - Incoming path 3: IF (FINDSET) = False -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType IN (QtyType::Shipping) -> IF ("Document Type" IN                        ["Document Type"::"Return Order","Document Type"::"Credit…) = True -> IF ("Allow Invoice Disc.") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table37.txt:4108
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE 
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE 
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Table37.txt:4109
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Table37.txt:4125
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Table37.txt:4153
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Table37.txt:4160
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Table37.txt:4172
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Includes Prepayment"
- Source: Table37.txt:4175
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T… -> IF (Positive) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Table37.txt:4197
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = False -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = False -> CASE QtyType unmatched -> CASE  -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted
- Source: Table37.txt:4208
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE  -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE QtyType IN (QtyType::Invoicing) -> CASE  -> IF (SalesHeader."Prices Including VAT") = True -> CASE  -> CASE 
    - Unresolved incoming values: RoundingLineInserted
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RoundingLineInserted AND (TotalVATAmount <> 0)
- Source: Table37.txt:4214
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4209)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4209
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 2: CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4209)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4209
    - Unresolved incoming values: RoundingLineInserted
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE 
    - TotalVATAmount := TotalVATAmount - "VAT Amount" (source line 4209)
      - Depends on TotalVATAmount assigned TotalVATAmount - "VAT Amount" at line 4209
    - Unresolved incoming values: RoundingLineInserted
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.GET(SalesLine."VAT Identifier",SalesLine."VAT Calculation Type",              SalesLine."Tax Group Code",FALSE,SalesLine."Line Amount" >= 0)
- Source: Table37.txt:4215
- Table field references:
  - SalesLine -> Table 37 (Sales Line).VAT Identifier [Field 106, Code10]
  - SalesLine -> Table 37 (Sales Line).VAT Calculation Type [Field 77, Option]
  - SalesLine -> Table 37 (Sales Line).Tax Group Code [Field 87, Code10]
  - SalesLine -> Table 37 (Sales Line).Line Amount [Field 103, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: SalesLine."VAT Identifier", SalesLine."VAT Calculation Type", SalesLine."Tax Group Code", SalesLine."Line Amount"
  - Incoming path 2: CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: SalesLine."VAT Identifier", SalesLine."VAT Calculation Type", SalesLine."Tax Group Code", SalesLine."Line Amount"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF ("VAT Calculation Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calcu…) = True -> IF (NOT VATAmountLine.GET(                    "VAT Identifier","VAT Calculation Type","Tax Group Code",…) = True -> CASE  -> IF (RoundingLineInserted AND (TotalVATAmount <> 0)) = True
    - Unresolved incoming values: SalesLine."VAT Identifier", SalesLine."VAT Calculation Type", SalesLine."Tax Group Code", SalesLine."Line Amount"
  - 119 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.UpdateVATOnLines

IF condition: QtyType = QtyType::Shipping
- Source: Table37.txt:3829
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" = ''
- Source: Table37.txt:3831
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Table37.txt:3842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.Modified
- Source: Table37.txt:3846
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Modified [Field 12, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","Tax Group Code",FALSE,"Line Amount" >= 0)
- Source: Table37.txt:3847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table37.txt:3855
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True
    - Unresolved incoming values: QtyType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table37.txt:3861
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - Incoming path 2: IF (QtyType = QtyType::Shipping) = False -> IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - Incoming path 3: IF (QtyType = QtyType::Shipping) = True -> IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)
- Source: Table37.txt:3862
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Inv. Disc. Base Amount [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3856)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = True -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3856)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - Incoming path 3: IF (SalesHeader."Currency Code" = '') = False -> IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True
    - LineAmountToInvoice := "Line Amount" (source line 3856)
    - Unresolved incoming values: VATAmountLine."Inv. Disc. Base Amount"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table37.txt:3876
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (FINDSET) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "VAT Identifier","VAT Calculation Type","T…) = True -> IF (QtyType = QtyType::General) = True -> IF ("Allow Invoice Disc.") = True -> IF ((VATAmountLine."Inv. Disc. Base Amount" = 0) OR (LineAmountToInvoice = 0)) = True
    - Unresolved incoming values: QtyType
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table37.txt:3884
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 2: CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 3: CASE 
    - Unresolved incoming values: QtyType
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table37.txt:3885
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                        ("Line Amount" = 0)
- Source: Table37.txt:3886
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - VATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Table37.txt:3911
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine."VAT Base" = 0
- Source: Table37.txt:3921
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0
- Source: Table37.txt:3931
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
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineAmountToInvoice = 0
- Source: Table37.txt:3938
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3856)
  - Incoming path 2: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3856)
  - Incoming path 3: CASE  -> IF (QtyType = QtyType::General) = False -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = True -> CASE 
    - LineAmountToInvoice := "Line Amount" (source line 3856)
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::General
- Source: Table37.txt:3943
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (QtyType = QtyType::General) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyType
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type = Type::"Charge (Item)"
- Source: Table37.txt:3949
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 2: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - Incoming path 3: IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount" = 0) OR                     …) = True -> CASE  -> CASE  -> CASE  -> IF (QtyType = QtyType::General) = True -> CASE 
    - Unresolved incoming values: Type
  - 77 additional incoming paths omitted.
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

### Codeunit 442.ApplyFilter

IF condition: DocumentType IN [DocumentType::Invoice,DocumentType::Statistic]
- Source: Codeunit442.txt:1316
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.BuildInvLineBuffer

IF condition: SalesLine.FIND('-')
- Source: Codeunit442.txt:542
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Unit Price" < 0
- Source: Codeunit442.txt:547
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Unit Price [Field 22, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True
    - Unresolved incoming values: SalesLine."Unit Price"
  - Incoming path 2: IF (SalesLine.FIND('-')) = False
    - Unresolved incoming values: SalesLine."Unit Price"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateLines
- Source: Codeunit442.txt:551
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = True
    - Unresolved incoming values: UpdateLines
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (SalesLine."Unit Price" < 0) = True
    - Unresolved incoming values: UpdateLines
  - Incoming path 3: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = False
    - Unresolved incoming values: UpdateLines
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Invoice Rounding"
- Source: Codeunit442.txt:554
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = False -> IF (UpdateLines) = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Invoice Rounding"
- Source: Codeunit442.txt:559
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = False -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertInvoiceRounding(                SalesHeader,PrepmtInvBuf2,TotalPrepmtInvLineBuffer,SalesLine."Line No.")
- Source: Codeunit442.txt:560
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesHeader, PrepmtInvBuf2, TotalPrepmtInvLineBuffer, SalesLine."Line No."
  - Incoming path 2: IF (SalesLine.FIND('-')) = False -> IF (SalesLine."Unit Price" < 0) = True -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesHeader, PrepmtInvBuf2, TotalPrepmtInvLineBuffer, SalesLine."Line No."
  - Incoming path 3: IF (SalesLine.FIND('-')) = True -> IF (SalesLine."Unit Price" < 0) = False -> IF (UpdateLines) = True -> IF (SalesSetup."Invoice Rounding") = True -> IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesHeader, PrepmtInvBuf2, TotalPrepmtInvLineBuffer, SalesLine."Line No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CalcVATAmountLines

IF condition: FIND('-')
- Source: Codeunit442.txt:1069
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewAmount <> 0
- Source: Codeunit442.txt:1072
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: NewAmount
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: NewAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit442.txt:1073
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Calculation Type"::"Sales Tax"]
- Source: Codeunit442.txt:1075
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. VAT Calc. Type","Prepayment Tax Group Code",                    FALSE,NewAmount >= 0)
- Source: Codeunit442.txt:1079
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - NewAmount := "Prepmt. Line Amount" (source line 1074)
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - NewAmount := "Prepmt. Line Amount" (source line 1074)
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True
    - Unresolved incoming values: NewAmount
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit442.txt:1096
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True
    - Unresolved incoming values: DocumentType
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Codeunit442.txt:1114
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (FIND('-')) = False -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = True -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (FIND('-')) = True -> IF (NewAmount <> 0) = True -> IF (DocumentType = DocumentType::Invoice) = False -> IF ("Prepmt. VAT Calc. Type" IN                  ["VAT Calculation Type"::"Reverse Charge VAT","VAT Cal…) = True -> IF (NOT VATAmountLine.GET(                    "Prepayment VAT Identifier",                    "Prepmt. …) = True -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Codeunit442.txt:1115
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit442.txt:1131
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (SalesHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Codeunit442.txt:1159
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (SalesHeader."Prices Including VAT") = True -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "VAT Calculation Type"
- Source: Codeunit442.txt:1166
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit442.txt:1178
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Normal VAT",                 "VAT Calculation T…
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Base" = 0
- Source: Codeunit442.txt:1202
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = False -> IF (NewAmount <> 0) = False -> IF (SalesHeader."Prices Including VAT") = False -> CASE "VAT Calculation Type" IN ("VAT Calculation Type"::"Sales Tax")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.InitInvoiceRoundingLine

IF condition: InvoiceRoundingAmount = 0
- Source: Codeunit442.txt:827
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvoiceRoundingAmount := -ROUND(           TotalAmount -           ROUND(             TotalAmount,             Currency."Invoice Rounding Precision",             Currency.InvoiceRoundingDirection),           Currency."Amount Rounding Precision") (source line 818)
      - Upstream TotalAmount has no tracked assignment on this path
      - Upstream Currency."Invoice Rounding Precision" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Codeunit442.txt:838
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount = 0) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (InvoiceRoundingAmount = 0) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.RoundAmounts

IF condition: SalesHeader."Currency Code" <> ''
- Source: Codeunit442.txt:499
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VAT
- Source: Codeunit442.txt:505
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: VAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtInvLineBuf."VAT Base Amount" <> 0
- Source: Codeunit442.txt:510
- Table field references:
  - PrepmtInvLineBuf -> Table 461 (Prepayment Inv. Line Buffer).VAT Base Amount [Field 11, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" <> '') = True -> IF (VAT) = True
    - Unresolved incoming values: PrepmtInvLineBuf."VAT Base Amount"
  - Incoming path 2: IF (SalesHeader."Currency Code" <> '') = True -> IF (VAT) = False
    - Unresolved incoming values: PrepmtInvLineBuf."VAT Base Amount"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.UpdateVATOnLines

IF condition: FINDSET
- Source: Codeunit442.txt:960
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtAmt <> 0
- Source: Codeunit442.txt:963
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 2: IF (FINDSET) = False
    - Unresolved incoming values: PrepmtAmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine.Modified
- Source: Codeunit442.txt:970
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Modified [Field 12, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True
    - Unresolved incoming values: VATAmountLine.Modified
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True
    - Unresolved incoming values: VATAmountLine.Modified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",                      "Prepmt. VAT Calc. Type",                      "Prepayment Tax Group Code",                      FALSE,                      PrepmtA…
- Source: Codeunit442.txt:971
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True
    - Unresolved incoming values: PrepmtAmt
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Codeunit442.txt:983
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtAmt = 0
- Source: Codeunit442.txt:984
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: PrepmtAmt
  - Incoming path 3: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: PrepmtAmt
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Codeunit442.txt:1003
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 3: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (SalesHeader."Prices Including VAT") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATAmountLine."VAT Base" = 0
- Source: Codeunit442.txt:1013
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).VAT Base [Field 2, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - Incoming path 3: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False
    - Unresolved incoming values: VATAmountLine."VAT Base"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0
- Source: Codeunit442.txt:1028
- Table field references:
  - VATAmountLine -> Table 290 (VAT Amount Line).Line Amount [Field 6, Decimal]
  - VATAmountLine -> Table 290 (VAT Amount Line).Invoice Discount Amount [Field 8, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 2: IF (FINDSET) = False -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - Incoming path 3: IF (FINDSET) = True -> IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True
    - Unresolved incoming values: VATAmountLine."Line Amount", VATAmountLine."Invoice Discount Amount"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtAmtToInvTotal = 0
- Source: Codeunit442.txt:1031
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = False
    - Unresolved incoming values: PrepmtAmtToInvTotal
  - Incoming path 2: IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = False
    - Unresolved incoming values: PrepmtAmtToInvTotal
  - Incoming path 3: IF (PrepmtAmt <> 0) = True -> IF (VATAmountLine.Modified) = True -> IF (NOT TempVATAmountLineRemainder.GET(                      "Prepayment VAT Identifier",              …) = False -> IF (SalesHeader."Prices Including VAT") = True -> IF (PrepmtAmt = 0) = True -> IF ((VATAmountLine."Line Amount" - VATAmountLine."Invoice Discount Amount") = 0) = False
    - Unresolved incoming values: PrepmtAmtToInvTotal
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.CreatePrepaymentLines

IF condition: NOT FIND('+')
- Source: Codeunit80.txt:5419
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit80.txt:5425
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" <> 100
- Source: Codeunit80.txt:5434
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True
  - Incoming path 2: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit80.txt:5435
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrePmtTestRun
- Source: Codeunit80.txt:5457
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
- Source: Codeunit80.txt:5462
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 2: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True
  - Incoming path 3: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: Codeunit80.txt:5463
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
- Source: Codeunit80.txt:5471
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
- Source: Codeunit80.txt:5476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt Amt to Deduct" <> 0) AND                     ("Prepmt Amt to Deduct" > ROUND(Frac… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF ("Prepayment %" <> 100) = True -> CASE TRUE IN (("Prepmt. Amt. Inv." <> 0) AND                     (ROUND((1 - Fraction) * "Line Amount",C… -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF ("Prepayment %" <> 100) = True -> CASE TRUE unmatched -> IF (NOT PrePmtTestRun) = True -> IF ("Prepmt Amt to Deduct" <> 0) = True -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR                  ("Gen.…) = True -> IF (SalesHeader."Compress Prepayment") = True
    - TempLineFound := TempPrepmtSalesLine.FINDFIRST (source line 5474)
      - Upstream TempPrepmtSalesLine.FINDFIRST has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment %" < TempPrepmtSalesLine."Prepayment %"
- Source: Codeunit80.txt:5485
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
- Source: Codeunit80.txt:5494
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
- Source: Codeunit80.txt:5519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('+')) = True -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: IF (NOT FIND('+')) = False -> IF (FIND('-')) = True -> IF ("Prepayment %" <> 100) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.MergeSaleslines

IF condition: FIND('-')
- Source: Codeunit80.txt:5848
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit80.txt:5857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.SumSalesLines2

IF condition: OldSalesLine.FINDSET
- Source: Codeunit80.txt:3908
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldSalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: QtyType
- Source: Codeunit80.txt:3912
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit80.txt:3919
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = False -> CASE QtyType IN (QtyType::Shipping)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLineQty <> 0
- Source: Codeunit80.txt:3927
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
- Source: Codeunit80.txt:3928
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
- Source: Codeunit80.txt:3929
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
- Source: Codeunit80.txt:3932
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
- Source: Codeunit80.txt:3936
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
- Source: Codeunit80.txt:3945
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
- Source: Codeunit80.txt:3949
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
- Source: Codeunit80.txt:3954
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldSalesLine.FINDSET) = True -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 2: IF (OldSalesLine.FINDSET) = True -> CASE QtyType IN (QtyType::Shipping) -> CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - Incoming path 3: CASE  -> IF (RoundingLineInserted) = False
    - LastLineRetrieved := OldSalesLine.NEXT = 0 (source line 3953)
      - Upstream OldSalesLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
  - 87 additional incoming paths omitted.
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

### Table 37.CalcInvDiscToInvoice

IF condition: Quantity = 0
- Source: Table37.txt:4248
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldInvDiscAmtToInv <> "Inv. Disc. Amount to Invoice"
- Source: Table37.txt:4257
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity = 0) = True
    - Unresolved incoming values: OldInvDiscAmtToInv
  - Incoming path 2: IF (Quantity = 0) = False
    - Unresolved incoming values: OldInvDiscAmtToInv
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetAbsMin

IF condition: ABS(QtyHandled) < ABS(QtyToHandle)
- Source: Table37.txt:4609
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyHandled, QtyToHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetCPGInvRoundAcc

IF condition: SalesSetup."Invoice Rounding"
- Source: Table37.txt:4232
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Invoice Rounding [Field 7, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Invoice Rounding"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET(SalesHeader."Bill-to Customer No.")
- Source: Table37.txt:4233
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Bill-to Customer No. [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Invoice Rounding") = True
    - Unresolved incoming values: SalesHeader."Bill-to Customer No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustTemplate.GET(SalesHeader."Sell-to Customer Template Code")
- Source: Table37.txt:4236
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Sell-to Customer Template Code [Field 5051, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Invoice Rounding") = True -> IF (Cust.GET(SalesHeader."Bill-to Customer No.")) = False
    - Unresolved incoming values: SalesHeader."Sell-to Customer Template Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetLineAmountToHandle

IF condition: "Line Discount %" = 100
- Source: Table37.txt:4699
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.InitOutstanding

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Table37.txt:2787
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.UpdateItemChargeAssgnt

IF condition: ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))
- Source: Table37.txt:3706
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CurrFieldNo <> 0) AND (Amount <> xRec.Amount)
- Source: Table37.txt:3715
- Table field references:
  - xRec.Amount: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True
    - Unresolved incoming values: CurrFieldNo, Amount, xRec.Amount
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False
    - Unresolved incoming values: CurrFieldNo, Amount, xRec.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemChargeAssgntSales.ISEMPTY
- Source: Table37.txt:3717
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True
    - Unresolved incoming values: ItemChargeAssgntSales.ISEMPTY
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True
    - Unresolved incoming values: ItemChargeAssgntSales.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntSales.FINDSET
- Source: Table37.txt:3723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True
    - Unresolved incoming values: ItemChargeAssgntSales.FINDSET
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True
    - Unresolved incoming values: ItemChargeAssgntSales.FINDSET
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = False
    - Unresolved incoming values: ItemChargeAssgntSales.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table37.txt:3725
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Table37.txt:3733
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Prices Including VAT [Field 35, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: SalesHeader."Prices Including VAT"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> 0
- Source: Table37.txt:3735
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = False -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF (ABS("Quantity Invoiced") > ABS(("Qty. Assigned" + "Qty. to Assign"))) = True -> IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: Quantity
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemChargeAssgntSales."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount") / Quantity / ShareOfVAT,                  Currency."Unit-Amount Rounding Precision")
- Source: Table37.txt:3736
- Table field references:
  - ItemChargeAssgntSales -> Table 5809 (Item Charge Assignment (Sales)).Unit Cost [Field 10, Decimal]
  - Currency -> Table 4 (Currency).Unit-Amount Rounding Precision [Field 14, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3734)
    - Unresolved incoming values: ItemChargeAssgntSales."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - Incoming path 2: IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3734)
    - Unresolved incoming values: ItemChargeAssgntSales."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - Incoming path 3: IF ((CurrFieldNo <> 0) AND (Amount <> xRec.Amount)) = True -> IF (NOT ItemChargeAssgntSales.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True
    - ShareOfVAT := 1 + "VAT %" / 100 (source line 3734)
    - Unresolved incoming values: ItemChargeAssgntSales."Unit Cost", Quantity, Currency."Unit-Amount Rounding Precision"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TotalQtyToAssign > 0
- Source: Table37.txt:3743
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntSales."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - Incoming path 2: IF (NOT ItemChargeAssgntSales.ISEMPTY) = True -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntSales."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - Incoming path 3: IF (NOT ItemChargeAssgntSales.ISEMPTY) = False -> IF (ItemChargeAssgntSales.FINDSET) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (SalesHeader."Prices Including VAT") = True -> IF (Quantity <> 0) = True -> IF (ItemChargeAssgntSales."Unit Cost" <> ROUND(                  ("Line Amount" - "Inv. Discount Amount…) = True
    - Unresolved incoming values: TotalQtyToAssign
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.ZeroAmountLine

IF condition: Type = Type::" "
- Source: Table37.txt:4829
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity = 0
- Source: Table37.txt:4831
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Type = Type::" ") = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Unit Price" = 0
- Source: Table37.txt:4833
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Table37.txt:4835
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True -> IF ("Unit Price" = 0) = True
    - Unresolved incoming values: QtyType
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True -> IF ("Unit Price" = 0) = True
    - Unresolved incoming values: QtyType
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False -> IF ("Unit Price" = 0) = True
    - Unresolved incoming values: QtyType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" = 0
- Source: Table37.txt:4836
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::" ") = True -> IF (Quantity = 0) = True -> IF ("Unit Price" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - Incoming path 2: IF (Type = Type::" ") = False -> IF (Quantity = 0) = True -> IF ("Unit Price" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
  - Incoming path 3: IF (Type = Type::" ") = True -> IF (Quantity = 0) = False -> IF ("Unit Price" = 0) = True -> IF (QtyType = QtyType::Invoicing) = True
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

### Codeunit 442.FillInvLineBuffer

IF condition: NOT SalesHeader."Compress Prepayment"
- Source: Codeunit442.txt:740
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Compress Prepayment [Field 132, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.InsertInvoiceRounding

IF condition: InitInvoiceRoundingLine(SalesHeader,TotalPrepmtInvBuf."Amount Incl. VAT",SalesLine)
- Source: Codeunit442.txt:779
- Table field references:
  - TotalPrepmtInvBuf -> Table 461 (Prepayment Inv. Line Buffer).Amount Incl. VAT [Field 22, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader, TotalPrepmtInvBuf."Amount Incl. VAT", SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesLineCostLCY

CASE condition: SalesLine."Document Type"
- Source: Codeunit5836.txt:607
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((SalesLine."Quantity Shipped" <> 0) OR (SalesLine."Shipment No." <> '')) AND              ((QtyType = QtyType::General) OR (SalesLine."Qty. to Invoice" > SalesLine."Qty. to Ship"))
- Source: Codeunit5836.txt:609
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity Shipped [Field 60, Decimal]
  - SalesLine -> Table 37 (Sales Line).Shipment No. [Field 63, Code20]
  - SalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine -> Table 37 (Sales Line).Qty. to Ship [Field 18, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SalesLine."Document Type" IN (SalesLine."Document Type"::Order,SalesLine."Document Type"::Invoice)
    - Unresolved incoming values: SalesLine."Quantity Shipped", SalesLine."Shipment No.", QtyType, SalesLine."Qty. to Invoice", SalesLine."Qty. to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((SalesLine."Return Qty. Received" <> 0) OR (SalesLine."Return Receipt No." <> '')) AND              ((QtyType = QtyType::General) OR (SalesLine."Qty. to Invoice" > SalesLine."Return Qty. to Receive"))
- Source: Codeunit5836.txt:614
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Return Qty. Received [Field 5809, Decimal]
  - SalesLine -> Table 37 (Sales Line).Return Receipt No. [Field 6600, Code20]
  - SalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesLine -> Table 37 (Sales Line).Return Qty. to Receive [Field 5803, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SalesLine."Document Type" IN (SalesLine."Document Type"::"Return Order",SalesLine."Document Type"::…
    - Unresolved incoming values: SalesLine."Return Qty. Received", SalesLine."Return Receipt No.", QtyType, SalesLine."Qty. to Invoice", SalesLine."Return Qty. to Receive"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DivideAmount

IF condition: RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")
- Source: Codeunit80.txt:3541
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RoundingLineInserted, RoundingLineNo, SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax"
- Source: Codeunit80.txt:3553
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempVATAmountLineRemainder.FIND
- Source: Codeunit80.txt:3556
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
- Source: Codeunit80.txt:3561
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
- Source: Codeunit80.txt:3565
- Table field references:
  - TempVATAmountLine -> Table 290 (VAT Amount Line).Inv. Disc. Base Amount [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - Incoming path 2: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - Incoming path 3: IF (RoundingLineInserted AND (RoundingLineNo = SalesLine."Line No.")) = True -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit80.txt:3566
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
- Source: Codeunit80.txt:3580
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
- Source: Codeunit80.txt:3581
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
- Source: Codeunit80.txt:3598
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = True -> IF ((TempVATAmountLine."Line Amount" - TempVATAmountLine."Invoice Discount Amount" = 0) OR             …) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Calculation Type" = "VAT Calculation Type"::"Full VAT"
- Source: Codeunit80.txt:3614
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 2: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = True -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - Incoming path 3: IF ("VAT Calculation Type" = "VAT Calculation Type"::"Sales Tax") = False -> IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line Discount %" <> 100
- Source: Codeunit80.txt:3615
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 2: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - Incoming path 3: IF (NOT TempVATAmountLineRemainder.FIND) = True -> IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = True
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempVATAmountLine."VAT Base" = 0
- Source: Codeunit80.txt:3626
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
- Source: Codeunit80.txt:3634
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 2: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - Incoming path 3: IF (SalesLineQty <> Quantity) = True -> IF ("Allow Invoice Disc." AND (TempVATAmountLine."Inv. Disc. Base Amount" <> 0)) = True -> IF (QtyType = QtyType::Invoicing) = True -> IF (SalesHeader."Prices Including VAT") = False -> IF ("VAT Calculation Type" = "VAT Calculation Type"::"Full VAT") = False -> IF (TempVATAmountLine."VAT Base" = 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.DividePrepmtAmountLCY

IF condition: FINDSET
- Source: Codeunit80.txt:5574
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Codeunit80.txt:6174
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLineAdjCostLCY

CASE condition: TRUE
- Source: Codeunit80.txt:3967
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > "Qty. to Ship"
- Source: Codeunit80.txt:3974
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ("Document Type" IN ["Document Type"::Order,"Document Type"::Invoice])
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > "Return Qty. to Receive"
- Source: Codeunit80.txt:3980
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TRUE IN ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"])
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InsertedPrepmtVATBaseToDeduct

IF condition: "Document Type" = "Document Type"::Order
- Source: Codeunit80.txt:5554
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.InvoiceRounding

IF condition: InvoiceRoundingAmount <> 0
- Source: Codeunit80.txt:3768
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvoiceRoundingAmount := -ROUND(           TotalSalesLine."Amount Including VAT" -           ROUND(             TotalSalesLine."Amount Including VAT",             Currency."Invoice Rounding Precision",             Currency.InvoiceRoundingDirection),           Curr… (source line 3760)
      - Upstream TotalSalesLine."Amount Including VAT" has no tracked assignment on this path
      - Upstream Currency."Invoice Rounding Precision" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UseTempData
- Source: Codeunit80.txt:3775
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True
    - Unresolved incoming values: UseTempData
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]
- Source: Codeunit80.txt:3784
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Prices Including VAT"
- Source: Codeunit80.txt:3788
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
- Source: Codeunit80.txt:3799
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - Incoming path 2: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = False -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = True -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - Incoming path 3: IF (InvoiceRoundingAmount <> 0) = True -> IF (UseTempData) = True -> IF ("Document Type" IN ["Document Type"::"Return Order","Document Type"::"Credit Memo"]) = False -> IF (SalesHeader."Prices Including VAT") = True
    - Unresolved incoming values: UseTempData
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.MAX

IF condition: number1 > number2
- Source: Codeunit80.txt:6303
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: number1, number2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.RoundAmount

IF condition: "Units per Parcel" > 0
- Source: Codeunit80.txt:3658
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Currency Code" <> ''
- Source: Codeunit80.txt:3666
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True
    - Unresolved incoming values: SalesHeader."Currency Code"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Posting Date" = 0D
- Source: Codeunit80.txt:3667
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Posting Date [Field 20, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Posting Date"
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Posting Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type <> Type::" "
- Source: Codeunit80.txt:3682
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
- Source: Codeunit80.txt:3683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoVAT
- Source: Codeunit80.txt:3696
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 2: IF ("Units per Parcel" > 0) = False -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = True -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - Incoming path 3: IF ("Units per Parcel" > 0) = True -> IF (SalesHeader."Currency Code" <> '') = True -> IF (SalesHeader."Posting Date" = 0D) = False -> IF (Type <> Type::" ") = True -> IF (("No." <> '')) = True
    - Unresolved incoming values: NoVAT
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.TestGetShipmentPPmtAmtToDeduct

IF condition: SalesLine2.ISEMPTY
- Source: Codeunit80.txt:5995
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.FINDSET
- Source: Codeunit80.txt:5999
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine2.ISEMPTY) = True
    - Unresolved incoming values: SalesLine2.FINDSET
  - Incoming path 2: IF (SalesLine2.ISEMPTY) = False
    - Unresolved incoming values: SalesLine2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSalesShptLine.INSERT
- Source: Codeunit80.txt:6005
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
- Source: Codeunit80.txt:6007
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
- Source: Codeunit80.txt:6021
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
- Source: Codeunit80.txt:6030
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
- Source: Codeunit80.txt:6033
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

### Table 37.GetSalesSetup

IF condition: NOT SalesSetupRead
- Source: Table37.txt:3539
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetupRead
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

### Codeunit 442.Code

IF condition: GenJnlCheckLine.DateNotAllowed("Posting Date")
- Source: Codeunit442.txt:104
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)
- Source: Codeunit442.txt:107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True
    - Unresolved incoming values: SalesHeader, DocumentType
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False
    - Unresolved incoming values: SalesHeader, DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bill-to Customer No." <> "Sell-to Customer No."
- Source: Codeunit442.txt:115
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True
  - Incoming path 3: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: Codeunit442.txt:121
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepayment No." = ''
- Source: Codeunit442.txt:126
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = False -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = False -> CASE DocumentType IN (DocumentType::Invoice)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt. Cr. Memo No." = ''
- Source: Codeunit442.txt:139
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = False -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = False -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = False -> CASE DocumentType IN (DocumentType::"Credit Memo")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prepmt. Posting Description" <> ''
- Source: Codeunit442.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = True
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = False
  - Incoming path 3: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::"Credit Memo") -> IF ("Prepmt. Cr. Memo No." = '') = True
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Ext. Doc. No. Mandatory"
- Source: Codeunit442.txt:171
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Ext. Doc. No. Mandatory [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = True -> IF ("Prepmt. Posting Description" <> '') = True
    - Unresolved incoming values: SalesSetup."Ext. Doc. No. Mandatory"
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> IF ("Prepayment No." = '') = False -> IF ("Prepmt. Posting Description" <> '') = True
    - Unresolved incoming values: SalesSetup."Ext. Doc. No. Mandatory"
  - Incoming path 3: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::"Credit Memo") -> IF ("Prepmt. Cr. Memo No." = '') = True -> IF ("Prepmt. Posting Description" <> '') = True
    - Unresolved incoming values: SalesSetup."Ext. Doc. No. Mandatory"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: Codeunit442.txt:173
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Copy Comments Order to Invoice"
- Source: Codeunit442.txt:192
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Copy Comments Order to Invoice [Field 27, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::Invoice) -> CASE  -> CASE 
    - Unresolved incoming values: SalesSetup."Copy Comments Order to Invoice"
  - Incoming path 2: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE 
    - Unresolved incoming values: SalesSetup."Copy Comments Order to Invoice"
  - Incoming path 3: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE DocumentType IN (DocumentType::"Credit Memo") -> CASE  -> CASE 
    - Unresolved incoming values: SalesSetup."Copy Comments Order to Invoice"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit442.txt:196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE 
    - Unresolved incoming values: DocumentType
  - Incoming path 2: CASE 
    - Unresolved incoming values: DocumentType
  - Incoming path 3: CASE 
    - Unresolved incoming values: DocumentType
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSalesLines.ISEMPTY
- Source: Codeunit442.txt:198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlCheckLine.DateNotAllowed("Posting Date")) = True -> IF (NOT CheckOpenPrepaymentLines(SalesHeader,DocumentType)) = True -> IF ("Bill-to Customer No." <> "Sell-to Customer No.") = True -> CASE  -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: TempSalesLines.ISEMPTY
  - Incoming path 2: CASE  -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: TempSalesLines.ISEMPTY
  - Incoming path 3: CASE  -> IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: TempSalesLines.ISEMPTY
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PrepmtInvBuffer."Line No." <> 0
- Source: Codeunit442.txt:212
- Table field references:
  - PrepmtInvBuffer -> Table 461 (Prepayment Inv. Line Buffer).Line No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PrepmtInvBuffer."Line No."
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer."Line No."
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer."Line No."
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: Codeunit442.txt:216
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Codeunit442.txt:232
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE DocumentType IN (DocumentType::Invoice)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Codeunit442.txt:268
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE DocumentType IN (DocumentType::"Credit Memo")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Codeunit442.txt:304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PrepmtInvBuffer.Adjustment
- Source: Codeunit442.txt:334
- Table field references:
  - PrepmtInvBuffer -> Table 461 (Prepayment Inv. Line Buffer).Adjustment [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Currency Code" = '') = True -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer.Adjustment
  - Incoming path 2: CASE  -> CASE  -> IF ("Currency Code" = '') = True -> CASE 
    - Unresolved incoming values: PrepmtInvBuffer.Adjustment
  - Incoming path 3: CASE 
    - Unresolved incoming values: PrepmtInvBuffer.Adjustment
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Codeunit442.txt:388
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Currency Code" = '') = True -> CASE  -> IF (NOT PrepmtInvBuffer.Adjustment) = True -> CASE 
  - Incoming path 2: CASE  -> IF (NOT PrepmtInvBuffer.Adjustment) = True -> CASE 
  - Incoming path 3: CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DocumentType = DocumentType::Invoice) OR            CalcPmtDiscOnCrMemos
- Source: Codeunit442.txt:402
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: DocumentType, CalcPmtDiscOnCrMemos
  - Incoming path 2: CASE 
    - Unresolved incoming values: DocumentType, CalcPmtDiscOnCrMemos
  - Incoming path 3: CASE 
    - Unresolved incoming values: DocumentType, CalcPmtDiscOnCrMemos
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." <> ''
- Source: Codeunit442.txt:417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((DocumentType = DocumentType::Invoice) OR            CalcPmtDiscOnCrMemos) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlLineDocType = GenJnlLine."Document Type"::"Credit Memo"
- Source: Codeunit442.txt:430
- Table field references:
  - GenJnlLine -> Table 81 (Gen. Journal Line).Document Type [Field 6, Option]
- Option member: Document Type::Credit Memo - resolved; allowed values: [, Payment, Invoice, Credit Memo, Finance Charge Memo, Reminder, Refund]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((DocumentType = DocumentType::Invoice) OR            CalcPmtDiscOnCrMemos) = True -> CASE  -> IF ("Bal. Account No." <> '') = True
    - Unresolved incoming values: GenJnlLineDocType, GenJnlLine."Document Type"
  - Incoming path 2: CASE  -> IF ("Bal. Account No." <> '') = True
    - Unresolved incoming values: GenJnlLineDocType, GenJnlLine."Document Type"
  - Incoming path 3: CASE  -> IF ("Bal. Account No." <> '') = True
    - Unresolved incoming values: GenJnlLineDocType, GenJnlLine."Document Type"
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account Type" = "Bal. Account Type"::"Bank Account"
- Source: Codeunit442.txt:436
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CustLedgEntry.Amount = 0
- Source: Codeunit442.txt:447
- Table field references:
  - CustLedgEntry -> Table 21 (Cust. Ledger Entry).Amount [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CustLedgEntry.Amount
  - Incoming path 2: CASE 
    - Unresolved incoming values: CustLedgEntry.Amount
  - Incoming path 3: CASE 
    - Unresolved incoming values: CustLedgEntry.Amount
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" = ''
- Source: Codeunit442.txt:454
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (CustLedgEntry.Amount = 0) = True -> CASE 
  - Incoming path 2: CASE  -> IF (CustLedgEntry.Amount = 0) = True -> CASE 
  - Incoming path 3: CASE  -> IF (CustLedgEntry.Amount = 0) = True -> CASE 
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status <> Status::"Pending Prepayment"
- Source: Codeunit442.txt:471
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: CASE 
    - Unresolved incoming values: Status
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesLineRcptAdjCostLCY

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:697
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit5836.txt:704
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (QtyType = QtyType::Invoicing) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit5836.txt:714
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToCalcBase > RtrnQtyRcvdNotInvcdBase
- Source: Codeunit5836.txt:716
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = False -> IF (FINDSET) = False -> CASE TRUE IN (QtyType = QtyType::Invoicing)
    - Unresolved incoming values: RemQtyToCalcBase, RtrnQtyRcvdNotInvcdBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesLineShptAdjCostLCY

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:637
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit5836.txt:643
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (QtyType = QtyType::Invoicing) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit5836.txt:653
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToCalcBase > QtyShippedNotInvcdBase
- Source: Codeunit5836.txt:655
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyType = QtyType::Invoicing) = False -> IF (FINDSET) = False -> CASE TRUE IN (QtyType = QtyType::Invoicing)
    - Unresolved incoming values: RemQtyToCalcBase, QtyShippedNotInvcdBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.AdjustInvLineWith100PctPrepmt

IF condition: SalesInvoiceLine."Prepayment %" = 100
- Source: Codeunit80.txt:6047
- Table field references:
  - SalesInvoiceLine -> Table 37 (Sales Line).Prepayment % [Field 109, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesInvoiceLine."Prepayment %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTotalSalesLine."Qty. to Invoice" = SalesOrderLine.Quantity - SalesOrderLine."Quantity Invoiced"
- Source: Codeunit80.txt:6050
- Table field references:
  - TempTotalSalesLine -> Table 37 (Sales Line).Qty. to Invoice [Field 17, Decimal]
  - SalesOrderLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesOrderLine -> Table 37 (Sales Line).Quantity Invoiced [Field 61, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesInvoiceLine."Prepayment %" = 100) = True
    - Unresolved incoming values: TempTotalSalesLine."Qty. to Invoice", SalesOrderLine.Quantity, SalesOrderLine."Quantity Invoiced"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DiffAmtToDeduct <> 0
- Source: Codeunit80.txt:6053
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesInvoiceLine."Prepayment %" = 100) = True -> IF (TempTotalSalesLine."Qty. to Invoice" = SalesOrderLine.Quantity - SalesOrderLine."Quantity Invoiced") = True
    - DiffAmtToDeduct := SalesOrderLine."Prepmt. Amt. Inv." - SalesOrderLine."Prepmt Amt Deducted" - TempTotalSalesLine."Prepmt Amt to Deduct" (source line 6051)
      - Upstream SalesOrderLine."Prepmt. Amt. Inv." has no tracked assignment on this path
      - Upstream SalesOrderLine."Prepmt Amt Deducted" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetQtyToInvoice

IF condition: SalesHeader.Ship
- Source: Codeunit80.txt:5685
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Ship [Field 57, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader.Ship
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Invoice" > AllowedQtyToInvoice
- Source: Codeunit80.txt:5687
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.Ship) = True
    - AllowedQtyToInvoice := AllowedQtyToInvoice + "Qty. to Ship" (source line 5686)
      - Depends on AllowedQtyToInvoice assigned AllowedQtyToInvoice + "Qty. to Ship" at line 5686
  - Incoming path 2: IF (SalesHeader.Ship) = False
    - Unresolved incoming values: AllowedQtyToInvoice
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.UpdatePrepmtAmountInvBuf

IF condition: FINDSET(TRUE)
- Source: Codeunit80.txt:5600
- Assignment provenance: path_specific; symbolic only, not evaluated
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

### Codeunit 442.AdjustInvLineBuffers

IF condition: ABS(VATAdjustment[VAT::Base]) > GLSetup."Amount Rounding Precision"
- Source: Codeunit442.txt:579
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Amount Rounding Precision [Field 73, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: VATAdjustment, VAT, GLSetup."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (VATAdjustment[VAT::Base] <> 0) OR (VATAdjustment[VAT::Amount] <> 0)
- Source: Codeunit442.txt:582
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(VATAdjustment[VAT::Base]) > GLSetup."Amount Rounding Precision") = False
    - Unresolved incoming values: VATAdjustment, VAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CheckDim

IF condition: SalesLine.FIND('-')
- Source: Codeunit442.txt:1302
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CheckOpenPrepaymentLines

IF condition: FIND('-')
- Source: Codeunit442.txt:485
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CompressInvLineBuffer

IF condition: SalesHeader."Compress Prepayment"
- Source: Codeunit442.txt:857
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Compress Prepayment [Field 132, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Compress Prepayment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND
- Source: Codeunit442.txt:865
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Compress Prepayment") = True
    - Unresolved incoming values: FIND
  - Incoming path 2: IF (SalesHeader."Compress Prepayment") = False
    - Unresolved incoming values: FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CopyCommentLines

IF condition: FIND('-')
- Source: Codeunit442.txt:890
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToDocType
- Source: Codeunit442.txt:893
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.GetCalcPmtDiscOnCrMemos

IF condition: PrepmtPmtTermsCode = ''
- Source: Codeunit442.txt:1605
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PrepmtPmtTermsCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.GetPrepmtAccNo

IF condition: (GenBusPostingGroup <> GenPostingSetup."Gen. Bus. Posting Group") OR          (GenProdPostingGroup <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: Codeunit442.txt:681
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenBusPostingGroup, GenPostingSetup."Gen. Bus. Posting Group", GenProdPostingGroup, GenPostingSetup."Gen. Prod. Posting Group"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.GetSalesLinesToDeduct

IF condition: SalesLine.FINDSET
- Source: Codeunit442.txt:1471
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.InsertExtendedText

IF condition: TempExtTextLine.FIND('-')
- Source: Codeunit442.txt:916
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.InsertSalesCrMemoHeader

IF condition: ("Prepmt. Payment Terms Code" <> '') AND NOT CalcPmtDiscOnCrMemos
- Source: Codeunit442.txt:1582
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcPmtDiscOnCrMemos
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.PrepmtDocTypeToDocType

CASE condition: DocumentType
- Source: Codeunit442.txt:1457
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.UpdateSalesDocument

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit442.txt:1511
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET(TRUE)
- Source: Codeunit442.txt:1515
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET(TRUE)
- Source: Codeunit442.txt:1531
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True -> IF (SalesLine.FINDSET(TRUE)) = True
  - Incoming path 2: IF (DocumentType = DocumentType::Invoice) = True -> IF (SalesLine.FINDSET(TRUE)) = False
  - Incoming path 3: IF (DocumentType = DocumentType::Invoice) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Prices Including VAT"
- Source: Codeunit442.txt:1534
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True -> IF (SalesLine.FINDSET(TRUE)) = True -> IF (SalesLine.FINDSET(TRUE)) = True
  - Incoming path 2: IF (DocumentType = DocumentType::Invoice) = True -> IF (SalesLine.FINDSET(TRUE)) = False -> IF (SalesLine.FINDSET(TRUE)) = True
  - Incoming path 3: IF (DocumentType = DocumentType::Invoice) = False -> IF (SalesLine.FINDSET(TRUE)) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.ValidatePaymentMethod

IF condition: SalesHeader."Payment Method Code" <> ''
- Source: Codeunit442.txt:1484
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Payment Method Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PaymentMethod.GET(SalesHeader."Payment Method Code")
- Source: Codeunit442.txt:1485
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Payment Method Code" <> '') = True
    - Unresolved incoming values: SalesHeader."Payment Method Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PaymentMethod."Payment Processor" = PaymentMethod."Payment Processor"::"Dynamics Online"
- Source: Codeunit442.txt:1486
- Table field references:
  - PaymentMethod -> Table 289 (Payment Method).Payment Processor [Field 5, Option]
- Option member: Payment Processor::Dynamics Online - unverified; allowed values: [, Dynamics Online]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Payment Method Code" <> '') = True -> IF (PaymentMethod.GET(SalesHeader."Payment Method Code")) = True
    - Unresolved incoming values: PaymentMethod."Payment Processor"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcReturnRcptLineCostLCY

IF condition: Type = Type::Item
- Source: Codeunit5836.txt:772
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.ISEMPTY
- Source: Codeunit5836.txt:774
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:778
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = False
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcSalesShptLineCostLCY

IF condition: Type = Type::Item
- Source: Codeunit5836.txt:750
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.ISEMPTY
- Source: Codeunit5836.txt:752
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit5836.txt:756
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = False
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 296 — Reminder Line | DELETE | 1 | 0 |
| Table 303 — Finance Charge Memo Line | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 37 — Sales Line | DELETE | 1 | 0 |
| Table 39 — Purchase Line | DELETE | 1 | 0 |
| Table 5902 — Service Line | DELETE | 1 | 0 |
| Table 904 — Assemble-to-Order Link | DELETE | 1 | 0 |
| Table 97 — Comment Line | DELETE | 1 | 1 |
| Table 172 — Standard Customer Sales Code | DELETEALL | 1 | 0 |
| Table 222 — Ship-to Address | DELETEALL | 1 | 0 |
| Table 280 — Extended Text Line | DELETEALL | 1 | 0 |
| Table 287 — Customer Bank Account | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 3 | 0 |
| Table 32 — Item Ledger Entry | DELETEALL | 1 | 0 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 37 — Sales Line | DELETEALL | 2 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | DELETEALL | 2 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 2 | 0 |
| Table 459 — Sales Prepayment % | DELETEALL | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | DELETEALL | 2 | 0 |
| Table 480 — Dimension Set Entry | DELETEALL | 1 | 0 |
| Table 50010 — External Document Line | DELETEALL | 1 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | DELETEALL | 1 | 1 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5765 — Warehouse Request | DELETEALL | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 3 | 0 |
| Table 7002 — Sales Price | DELETEALL | 1 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 1 | 0 |
| Table 110 — Sales Shipment Header | INSERT | 2 | 0 |
| Table 111 — Sales Shipment Line | INSERT | 2 | 0 |
| Table 112 — Sales Invoice Header | INSERT | 4 | 0 |
| Table 113 — Sales Invoice Line | INSERT | 5 | 0 |
| Table 114 — Sales Cr.Memo Header | INSERT | 4 | 0 |
| Table 115 — Sales Cr.Memo Line | INSERT | 5 | 0 |
| Table 120 — Purch. Rcpt. Header | INSERT | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | INSERT | 1 | 0 |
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
| Table 32 — Item Ledger Entry | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 352 — Default Dimension | INSERT | 1 | 0 |
| Table 36 — Sales Header | INSERT | 3 | 0 |
| Table 37 — Sales Line | INSERT | 8 | 0 |
| Table 39 — Purchase Line | INSERT | 1 | 0 |
| Table 43 — Purch. Comment Line | INSERT | 1 | 0 |
| Table 44 — Sales Comment Line | INSERT | 3 | 1 |
| Table 45 — G/L Register | INSERT | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | INSERT | 1 | 0 |
| Table 480 — Dimension Set Entry | INSERT | 2 | 0 |
| Table 50010 — External Document Line | INSERT | 1 | 1 |
| Table 50016 — Sales Item Customer Register | INSERT | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | INSERT | 1 | 1 |
| Table 5637 — FA G/L Posting Buffer | INSERT | 1 | 0 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 6507 — Item Entry Relation | INSERT | 3 | 0 |
| Table 6508 — Value Entry Relation | INSERT | 1 | 0 |
| Table 6660 — Return Receipt Header | INSERT | 2 | 0 |
| Table 6661 — Return Receipt Line | INSERT | 2 | 0 |
| Table 914 — Posted Assemble-to-Order Link | INSERT | 1 | 0 |
| Table 112 — Sales Invoice Header | MODIFY | 4 | 1 |
| Table 113 — Sales Invoice Line | MODIFY | 4 | 1 |
| Table 114 — Sales Cr.Memo Header | MODIFY | 4 | 1 |
| Table 115 — Sales Cr.Memo Line | MODIFY | 4 | 1 |
| Table 18 — Customer | MODIFY | 5 | 1 |
| Table 21 — Cust. Ledger Entry | MODIFY | 3 | 0 |
| Table 25 — Vendor Ledger Entry | MODIFY | 3 | 0 |
| Table 254 — VAT Entry | MODIFY | 1 | 0 |
| Table 272 — Check Ledger Entry | MODIFY | 1 | 0 |
| Table 290 — VAT Amount Line | MODIFY | 5 | 0 |
| Table 309 — No. Series Line | MODIFY | 3 | 1 |
| Table 336 — Tracking Specification | MODIFY | 1 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 6 | 1 |
| Table 37 — Sales Line | MODIFY | 17 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | MODIFY | 1 | 0 |
| Table 38 — Purchase Header | MODIFY | 2 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | MODIFY | 1 | 0 |
| Table 39 — Purchase Line | MODIFY | 2 | 0 |
| Table 413 — IC Partner | MODIFY | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | MODIFY | 1 | 0 |
| Table 45 — G/L Register | MODIFY | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | MODIFY | 1 | 0 |
| Table 50016 — Sales Item Customer Register | MODIFY | 1 | 1 |
| Table 5092 — Opportunity | MODIFY | 1 | 0 |
| Table 5093 — Opportunity Entry | MODIFY | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 4 | 0 |
| Table 5941 — Service Item Component | MODIFY | 1 | 0 |
| Table 6661 — Return Receipt Line | MODIFY | 1 | 0 |
| Table 900 — Assembly Header | MODIFY | 1 | 0 |
| Table 5940 — Service Item | MODIFYALL | 1 | 0 |
| Table 5965 — Service Contract Header | MODIFYALL | 2 | 0 |
| Table 1003 — Job Planning Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 1108 — Cost Accounting Setup | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 20 | 0 |
| Table 112 — Sales Invoice Header | READ | 9 | 1 |
| Table 113 — Sales Invoice Line | READ | 10 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 4 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 10 | 1 |
| Table 14 — Location | READ | 8 | 0 |
| Table 15 — G/L Account | READ | 18 | 0 |
| Table 156 — Resource | READ | 7 | 1 |
| Table 167 — Job | READ | 2 | 0 |
| Table 17 — G/L Entry | READ | 14 | 1 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 51 | 1 |
| Table 19 — Cust. Invoice Disc. | READ | 2 | 0 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 45 | 0 |
| Table 222 — Ship-to Address | READ | 2 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 23 — Vendor | READ | 7 | 0 |
| Table 230 — Source Code | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 5 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 30 | 0 |
| Table 252 — General Posting Setup | READ | 10 | 0 |
| Table 254 — VAT Entry | READ | 54 | 0 |
| Table 27 — Item | READ | 16 | 1 |
| Table 270 — Bank Account | READ | 1 | 0 |
| Table 272 — Check Ledger Entry | READ | 11 | 0 |
| Table 277 — Bank Account Posting Group | READ | 1 | 0 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 2 | 0 |
| Table 290 — VAT Amount Line | READ | 10 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 308 — No. Series | READ | 15 | 1 |
| Table 309 — No. Series Line | READ | 20 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 16 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 4 | 1 |
| Table 313 — Inventory Setup | READ | 4 | 1 |
| Table 319 — Tax Area Line | READ | 12 | 0 |
| Table 32 — Item Ledger Entry | READ | 52 | 1 |
| Table 320 — Tax Jurisdiction | READ | 8 | 0 |
| Table 322 — Tax Detail | READ | 27 | 0 |
| Table 325 — VAT Posting Setup | READ | 14 | 0 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 336 — Tracking Specification | READ | 3 | 0 |
| Table 337 — Reservation Entry | READ | 16 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 43 | 1 |
| Table 37 — Sales Line | READ | 301 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 14 | 0 |
| Table 38 — Purchase Header | READ | 5 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 14 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | READ | 14 | 0 |
| Table 39 — Purchase Line | READ | 12 | 0 |
| Table 4 — Currency | READ | 17 | 0 |
| Table 409 — SMTP Mail Setup | READ | 1 | 1 |
| Table 410 — IC G/L Account | READ | 3 | 0 |
| Table 413 — IC Partner | READ | 14 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 3 | 0 |
| Table 43 — Purch. Comment Line | READ | 4 | 0 |
| Table 44 — Sales Comment Line | READ | 14 | 0 |
| Table 45 — G/L Register | READ | 1 | 0 |
| Table 454 — Approval Entry | READ | 5 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | READ | 12 | 0 |
| Table 480 — Dimension Set Entry | READ | 39 | 1 |
| Table 50 — Accounting Period | READ | 6 | 0 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | READ | 12 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 5050 — Contact | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 16 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5092 — Opportunity | READ | 5 | 0 |
| Table 5093 — Opportunity Entry | READ | 4 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 6 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 10 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 9 | 0 |
| Table 5600 — Fixed Asset | READ | 2 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5717 — Item Cross Reference | READ | 15 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5765 — Warehouse Request | READ | 5 | 0 |
| Table 5769 — Warehouse Setup | READ | 3 | 1 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 1 |
| Table 5790 — Shipping Agent Services | READ | 3 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 29 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 58 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 6 | 0 |
| Table 5902 — Service Line | READ | 8 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5940 — Service Item | READ | 2 | 0 |
| Table 5941 — Service Item Component | READ | 1 | 0 |
| Table 5965 — Service Contract Header | READ | 8 | 0 |
| Table 6502 — Item Tracking Code | READ | 1 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6661 — Return Receipt Line | READ | 14 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 7316 — Warehouse Receipt Header | READ | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 18 | 1 |
| Table 7320 — Warehouse Shipment Header | READ | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 14 | 0 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 900 — Assembly Header | READ | 3 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 91 — User Setup | READ | 5 | 1 |
| Table 914 — Posted Assemble-to-Order Link | READ | 2 | 0 |
| Table 92 — Customer Posting Group | READ | 13 | 1 |
| Table 93 — Vendor Posting Group | READ | 3 | 0 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 98 — General Ledger Setup | READ | 10 | 1 |
| Table 99000754 — Work Center | READ | 6 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000764 — Routing Line | READ | 7 | 0 |
| Table 110 — Sales Shipment Header | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 4 | 0 |
| Table 113 — Sales Invoice Line | REF | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 4 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 3 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 1 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 4 | 0 |
| Table 15 — G/L Account | REF | 8 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 14 | 0 |
| Table 18 — Customer | REF | 11 | 0 |
| Table 23 — Vendor | REF | 2 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 36 — Sales Header | REF | 2 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 21 | 0 |
| Table 39 — Purchase Line | REF | 2 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 4 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5600 — Fixed Asset | REF | 3 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 7 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 99000754 — Work Center | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 1001 — Job Task | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 8 | 0 |
| Table 15 — G/L Account | RELATION | 13 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 167 — Job | RELATION | 6 | 1 |
| Table 18 — Customer | RELATION | 8 | 0 |
| Table 200 — Work Type | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 5 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 3 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 2 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 20 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 2 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 4 | 0 |
| Table 321 — Tax Group | RELATION | 4 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 3 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 2 | 0 |
| Table 340 — Customer Discount Group | RELATION | 2 | 0 |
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
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 0 |
| Table 560 — VAT Clause | RELATION | 2 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 2 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 2 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 2 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 2 | 0 |
| Table 6635 — Return Reason | RELATION | 1 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 290 — VAT Amount Line | SOURCE | 1 | 0 |
| Table 36 — Sales Header | SOURCE | 2 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 2 | 0 |
| Table 17 — G/L Entry | VALIDATE | 2 | 1 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 352 — Default Dimension | VALIDATE | 5 | 0 |
| Table 37 — Sales Line | VALIDATE | 12 | 0 |
| Table 81 — Gen. Journal Line | VALIDATE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 1053 — Line Fee Note on Report Hist. | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 5 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 17 | 0 |
| Table 112 — Sales Invoice Header | VAR | 14 | 1 |
| Table 113 — Sales Invoice Line | VAR | 7 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 10 | 1 |
| Table 115 — Sales Cr.Memo Line | VAR | 6 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 6 | 0 |
| Table 15 — G/L Account | VAR | 13 | 0 |
| Table 156 — Resource | VAR | 5 | 1 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 17 — G/L Entry | VAR | 27 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 27 | 0 |
| Table 19 — Cust. Invoice Disc. | VAR | 1 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 23 | 0 |
| Table 222 — Ship-to Address | VAR | 2 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 7 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 4 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 14 | 0 |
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
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 2 | 0 |
| Table 290 — VAT Amount Line | VAR | 15 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 3 — Payment Terms | VAR | 2 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 308 — No. Series | VAR | 2 | 1 |
| Table 309 — No. Series Line | VAR | 8 | 1 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 11 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 4 | 1 |
| Table 313 — Inventory Setup | VAR | 3 | 1 |
| Table 318 — Tax Area | VAR | 1 | 0 |
| Table 319 — Tax Area Line | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 27 | 0 |
| Table 320 — Tax Jurisdiction | VAR | 8 | 0 |
| Table 322 — Tax Detail | VAR | 4 | 0 |
| Table 325 — VAT Posting Setup | VAR | 15 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 8 | 0 |
| Table 336 — Tracking Specification | VAR | 9 | 0 |
| Table 337 — Reservation Entry | VAR | 4 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 81 | 0 |
| Table 37 — Sales Line | VAR | 170 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 11 | 0 |
| Table 38 — Purchase Header | VAR | 2 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 11 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 382 — CV Ledger Entry Buffer | VAR | 50 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 35 | 0 |
| Table 39 — Purchase Line | VAR | 8 | 0 |
| Table 4 — Currency | VAR | 28 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 1 |
| Table 410 — IC G/L Account | VAR | 4 | 0 |
| Table 413 — IC Partner | VAR | 6 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 3 | 0 |
| Table 44 — Sales Comment Line | VAR | 7 | 0 |
| Table 45 — G/L Register | VAR | 4 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | VAR | 28 | 0 |
| Table 480 — Dimension Set Entry | VAR | 3 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 4 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | VAR | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 3 | 0 |
| Table 5054 — Contact Business Relation | VAR | 4 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5092 — Opportunity | VAR | 1 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 9 | 0 |
| Table 5407 — Prod. Order Component | VAR | 2 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 5 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5637 — FA G/L Posting Buffer | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 5 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 3 | 1 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 2 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 15 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 9 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 5 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 8 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 5 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 3 | 0 |
| Table 6661 — Return Receipt Line | VAR | 7 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 7316 — Warehouse Receipt Header | VAR | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 1 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 2 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 4 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 780 — Certificate of Supply | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 115 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 7 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 900 — Assembly Header | VAR | 13 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 6 | 0 |
| Table 91 — User Setup | VAR | 3 | 1 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 4 | 0 |
| Table 92 — Customer Posting Group | VAR | 11 | 0 |
| Table 93 — Vendor Posting Group | VAR | 7 | 0 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 8 | 0 |
| Table 99000754 — Work Center | VAR | 6 | 0 |
| Table 99000758 — Machine Center | VAR | 2 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000772 — Production BOM Line | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 2 | 0 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 8 | 0 |
| Table 113 — Sales Invoice Line | WRITE | 9 | 0 |
| Table 114 — Sales Cr.Memo Header | WRITE | 8 | 0 |
| Table 115 — Sales Cr.Memo Line | WRITE | 9 | 0 |
| Table 120 — Purch. Rcpt. Header | WRITE | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | WRITE | 1 | 0 |
| Table 17 — G/L Entry | WRITE | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 21 — Cust. Ledger Entry | WRITE | 4 | 0 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 4 | 0 |
| Table 254 — VAT Entry | WRITE | 5 | 0 |
| Table 271 — Bank Account Ledger Entry | WRITE | 1 | 0 |
| Table 272 — Check Ledger Entry | WRITE | 2 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 11 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 36 — Sales Header | WRITE | 9 | 1 |
| Table 37 — Sales Line | WRITE | 28 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | WRITE | 1 | 0 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | WRITE | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 4 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 1 | 0 |
| Table 44 — Sales Comment Line | WRITE | 5 | 0 |
| Table 45 — G/L Register | WRITE | 2 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | WRITE | 4 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 3 | 0 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | WRITE | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | WRITE | 1 | 1 |
| Table 5092 — Opportunity | WRITE | 1 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 1 | 0 |
| Table 5637 — FA G/L Posting Buffer | WRITE | 1 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5765 — Warehouse Request | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 7 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 3 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6660 — Return Receipt Header | WRITE | 2 | 0 |
| Table 6661 — Return Receipt Line | WRITE | 3 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 1 | 0 |
| Table 904 — Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 442.AmountToLCY | STANDARD_UNCHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 442.Code | STANDARD_UNCHANGED | Codeunit 12.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 442.Code | STANDARD_UNCHANGED | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 442.Code | STANDARD_UNCHANGED | Table 18.CheckBlockedCustOnDocs | MODIFIED_STANDARD |
| Codeunit 442.CreateDimensions | STANDARD_UNCHANGED | Codeunit 408.GetDefaultDimID | MODIFIED_STANDARD |
| Codeunit 442.RunGenJnlPostLine | STANDARD_UNCHANGED | Codeunit 12.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 378.PrepmtGetAnyExtText | STANDARD_UNCHANGED |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.DividePrepmtAmountLCY | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.GetGLSetup | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.InsertedPrepmtVATBaseToDeduct | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Codeunit 80.TestGetShipmentPPmtAmtToDeduct | MODIFIED_STANDARD |
| Codeunit 80.CreatePrepaymentLines | CHANGED | Table 37.SetHasBeenShown | MODIFIED_STANDARD |
| Codeunit 80.GetCurrency | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 80.GetSalesLines | MODIFIED_STANDARD | Codeunit 80.CreatePrepaymentLines | CHANGED |
| Codeunit 80.InvoiceRounding | MODIFIED_STANDARD | Table 4.InvoiceRoundingDirection | STANDARD_UNCHANGED |
| Codeunit 80.RoundAmount | CHANGED | Codeunit 80.IncrAmount | MODIFIED_STANDARD |
| Codeunit 80.RoundAmount | CHANGED | Codeunit 80.Increment | MODIFIED_STANDARD |
| Codeunit 80.RoundAmount | CHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 80.RoundAmount | CHANGED | Table 330.VATExchangeAmtFCYToLCY | ADDED |
| Codeunit 80.SumSalesLines2 | MODIFIED_STANDARD | Codeunit 80.RoundAmount | CHANGED |
| Page 402.GetVATSpecification | MODIFIED_STANDARD | Page 9401.GetTempVATAmountLine | STANDARD_UNCHANGED |
| Page 402.RefreshOnAfterGetRecord | MODIFIED_STANDARD | Codeunit 442.GetSalesLines | STANDARD_UNCHANGED |
| Page 402.RefreshOnAfterGetRecord | MODIFIED_STANDARD | Codeunit 442.SumPrepmt | STANDARD_UNCHANGED |
| Page 402.UpdateHeaderInfo | MODIFIED_STANDARD | Table 290.GetTotalAmountInclVAT | STANDARD_UNCHANGED |
| Page 402.UpdateHeaderInfo | MODIFIED_STANDARD | Table 290.GetTotalInvDiscAmount | STANDARD_UNCHANGED |
| Page 402.UpdateHeaderInfo | MODIFIED_STANDARD | Table 290.GetTotalVATAmount | STANDARD_UNCHANGED |
| Page 402.UpdateInvDiscAmount | MODIFIED_STANDARD | Page 9401.SetTempVATAmountLine | STANDARD_UNCHANGED |
| Page 402.UpdatePrepmtAmount | MODIFIED_STANDARD | Codeunit 442.GetSalesLines | STANDARD_UNCHANGED |
| Page 402.UpdatePrepmtAmount | MODIFIED_STANDARD | Codeunit 442.SumPrepmt | STANDARD_UNCHANGED |
| Page 402.UpdatePrepmtAmount | MODIFIED_STANDARD | Codeunit 442.UpdatePrepmtAmountOnSaleslines | STANDARD_UNCHANGED |
| Page 402.VATLinesDrillDown | MODIFIED_STANDARD | Page 9401.GetTempVATAmountLine | STANDARD_UNCHANGED |
| Page 402.VATLinesDrillDown | MODIFIED_STANDARD | Page 9401.InitGlobals | STANDARD_UNCHANGED |
| Page 402.VATLinesDrillDown | MODIFIED_STANDARD | Page 9401.SetTempVATAmountLine | STANDARD_UNCHANGED |
| Table 330.VATExchangeAmtFCYToLCY | ADDED | Table 330.FindCurrency | MODIFIED_STANDARD |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.ReverseCalculateTax | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.VATRoundingDirection | STANDARD_UNCHANGED |
| Table 37.GetSalesHeader | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 37.InitOutstandingAmount | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 37.UpdateVATOnLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |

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

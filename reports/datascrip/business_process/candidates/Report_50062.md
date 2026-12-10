# NAV Business Process: Report 50062

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50062`
- Maximum call depth: `6`
- Procedures discovered: `178`
- CALL edges: `286`
- Procedures with condition analysis: `178`
- Table metadata loaded: `239`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 178 |
| Call edges | 286 |
| Tables referenced | 230 |
| Unresolved call targets | 0 |
| Table usage READ | 1392 |
| Table usage REF | 150 |
| Table usage RELATION | 157 |
| Table usage SOURCE | 5 |
| Table usage VAR | 1169 |
| Table usage WRITE | 183 |
| Source effect commit | 5 |
| Source effect error | 34 |
| Source effect exit | 134 |
| Source effect message | 1 |
| Source effect object_run | 1 |
| Source effect record_calculation | 9 |
| Source effect record_filter | 101 |
| Source effect record_lookup | 89 |
| Source effect record_validation | 34 |
| Source effect record_write | 85 |

## 3. Procedure call paths

### Report 50062.InitializeRequest

- Depth: 0
- Call path: Report 50062.InitializeRequest
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50062.InsertPurchLineTemp

- Depth: 0
- Call path: Report 50062.InsertPurchLineTemp
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50062.txt:1265` — `PurchLineTemp.INSERT;`

---

### Codeunit 365.Company

- Depth: 1
- Call path: Report 50062 → Codeunit 365.Company
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchHeaderBuyFrom

- Depth: 1
- Call path: Report 50062 → Codeunit 365.PurchHeaderBuyFrom
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchHeaderPayTo

- Depth: 1
- Call path: Report 50062 → Codeunit 365.PurchHeaderPayTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.PurchHeaderShipTo

- Depth: 1
- Call path: Report 50062 → Codeunit 365.PurchHeaderShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.RespCenter

- Depth: 1
- Call path: Report 50062 → Codeunit 365.RespCenter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.BuildInvLineBuffer2

- Depth: 1
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.CalcVATAmountLines

- Depth: 1
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines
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
  - Evidence: `Codeunit444.txt:766` — `VATAmountLine.DELETEALL;`
- **record_write** — IF (NewAmount <> 0) THEN → IF (NOT VATAmountLine.GET(
                   "Prepayment VAT Identifier",
                   "Prepmt. VAT Calc. Type","Prepayment Tax Group Code",
                   FALSE,NewAmount >= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:793` — `VATAmountLine.INSERT;`
- **record_write** — IF (NewAmount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:801` — `VATAmountLine.MODIFY;`

---

### Codeunit 444.GetPurchLines

- Depth: 1
- Call path: Report 50062 → Codeunit 444.GetPurchLines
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
  - Evidence: `Codeunit444.txt:959` — `ToPurchLine.INSERT;`
- **record_lookup** — IF (FromPurchLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:962` — `PurchSetup.GET;`
- **record_calculation** — IF (FromPurchLine.FIND('-')) THEN → IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:966` — `ToPurchLine.CALCSUMS("Prepmt. Amt. Incl. VAT");`
- **record_lookup** — IF (FromPurchLine.FIND('-')) THEN → IF (PurchSetup."Invoice Rounding") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:968` — `ToPurchLine.FINDLAST;`

---

### Codeunit 444.GetPurchLinesToDeduct

- Depth: 1
- Call path: Report 50062 → Codeunit 444.GetPurchLinesToDeduct
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 2 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1412` — `PurchLines.INSERT;`

---

### Codeunit 444.UpdateVATOnLines

- Depth: 1
- Call path: Report 50062 → Codeunit 444.UpdateVATOnLines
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

### Codeunit 5051.FindInteractTmplCode

- Depth: 1
- Call path: Report 50062 → Codeunit 5051.FindInteractTmplCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5122 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:380` — `EXIT(InteractTmplCode);`

---

### Codeunit 5051.LogDocument

- Depth: 1
- Call path: Report 50062 → Codeunit 5051.LogDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5050 | READ | 1 |
| Table 5064 | READ | 1 |
| Table 5103 | READ | 2 |
| Table 18 | REF | 1 |
| Table 23 | REF | 1 |
| Table 5050 | REF | 1 |
| Table 5077 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (InteractTmplCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:265` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:267` — `InteractTmpl.GET(InteractTmplCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:269` — `InteractTmplLanguage.SETRANGE("Interaction Template Code",InteractTmplCode);`
- **error** — IF (InteractTmplLanguage.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:271` — `ERROR(Text003,InteractTmplCode,InteractTmplLanguage."Language Code");`
- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:292` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:295-298` — `DATABASE::Contact:
          BEGIN
            IF NOT Cont.GET(AccountNo) THEN
              EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:295-298` — `DATABASE::Contact:
          BEGIN
            IF NOT Cont.GET(AccountNo) THEN
              EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:310` — `SegLine.VALIDATE("Contact No.",ContNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:316` — `SegLine.INSERT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:317` — `SegLine.VALIDATE("Interaction Template Code",InteractTmpl.Code);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:320` — `SegLine.MODIFY;`

---

### Codeunit 90.GetPurchLines

- Depth: 1
- Call path: Report 50062 → Codeunit 90.GetPurchLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.FindCurrency

- Depth: 1
- Call path: Report 50062 → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 8.GetLanguageID

- Depth: 1
- Call path: Report 50062 → Table 8.GetLanguageID
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (LanguageCode <> '') THEN → IF (GET(LanguageCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table8.txt:55` — `EXIT("Windows Language ID");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table8.txt:57` — `EXIT("Windows Language ID");`

---

### Codeunit 365.FormatAddr

- Depth: 2
- Call path: Report 50062 → Codeunit 365.Company → Codeunit 365.FormatAddr
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 9 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CountryCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:38` — `GLSetup.GET;`
- **record_lookup** — IF (CountryCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:43` — `Country.GET(CountryCode);`

---

### Codeunit 365.Vendor

- Depth: 2
- Call path: Report 50062 → Codeunit 365.PurchHeaderBuyFrom → Codeunit 365.Vendor
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 398.CalculateTax

- Depth: 2
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 398.CalculateTax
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
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 398.ReverseCalculateTax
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
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.ApplyFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.BuildInvLineBuffer

- Depth: 2
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer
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

### Codeunit 444.InitInvoiceRoundingLine

- Depth: 2
- Call path: Report 50062 → Codeunit 444.GetPurchLines → Codeunit 444.InitInvoiceRoundingLine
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

### Codeunit 444.Invoice

- Depth: 2
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.PrepmtAmount

- Depth: 2
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.PrepmtAmount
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

- Depth: 2
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.PrepmtVATDiffAmount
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

### Codeunit 5051.LogInteraction

- Depth: 2
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5065 | READ | 2 |
| Table 5072 | READ | 6 |
| Table 5079 | READ | 1 |
| Table 5123 | READ | 3 |
| Table 5065 | WRITE | 2 |
| Table 5072 | WRITE | 1 |
| Table 5123 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:164` — `CampaignEntry.SETCURRENTKEY("Campaign No.",Date,"Document Type");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:165` — `CampaignEntry.SETRANGE("Document Type",SegLine."Document Type");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:166` — `CampaignEntry.SETRANGE("Campaign No.",SegLine."Campaign No.");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:167` — `CampaignEntry.SETRANGE("Segment No.",SegLine."Segment No.");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN → IF (CampaignEntry.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:171` — `CampaignEntry.RESET;`
- **record_write** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN → IF (CampaignEntry.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:179` — `CampaignEntry.INSERT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:198` — `MarketingSetup.GET;`
- **record_filter** — IF (SegLine."Line No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:209` — `InteractLogEntry.RESET;`
- **record_write** — IF (SegLine."Line No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:220` — `InteractLogEntry.INSERT`
- **record_lookup** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:222` — `InteractLogEntry.GET(SegLine."Line No.");`
- **record_write** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:225` — `InteractLogEntry.MODIFY;`
- **record_filter** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:226` — `InterLogEntryCommentLine.SETRANGE("Entry No.",InteractLogEntry."Entry No.");`
- **record_write** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:227` — `InterLogEntryCommentLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:235` — `InterLogEntryCommentLine.INSERT;`
- **record_write** — IF (Deliver AND (SegLine."Correspondence Type" <> 0) AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:246` — `DeliverySorterTemp.INSERT;`

---

### Codeunit 90.CreatePrepmtLines

- Depth: 2
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines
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
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.MergePurchLines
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
  - Evidence: `Codeunit90.txt:5694` — `MergedPurchLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5703` — `MergedPurchLine.INSERT;`

---

### Codeunit 90.SumPurchLines2

- Depth: 2
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2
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

### Table 4.Initialize

- Depth: 2
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Table 4.Initialize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.VATRoundingDirection

- Depth: 2
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Table 4.VATRoundingDirection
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

### Codeunit 365.GeneratePostCodeCity

- Depth: 3
- Call path: Report 50062 → Codeunit 365.Company → Codeunit 365.FormatAddr → Codeunit 365.GeneratePostCodeCity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 378.PrepmtGetAnyExtText

- Depth: 3
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 378.PrepmtGetAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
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

### Codeunit 444.Code

- Depth: 3
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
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

### Codeunit 444.FillInvLineBuffer

- Depth: 3
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.FillInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.GetInvRoundingAccNo

- Depth: 3
- Call path: Report 50062 → Codeunit 444.GetPurchLines → Codeunit 444.InitInvoiceRoundingLine → Codeunit 444.GetInvRoundingAccNo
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
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.InsertInvoiceRounding
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1104` — `EXIT(TRUE);`

---

### Codeunit 444.RoundAmounts

- Depth: 3
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.RoundAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5051.CopyFieldsToCampaignEntry

- Depth: 3
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.CopyFieldsToCampaignEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5076 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SegLine."Segment No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:467` — `SegHeader.GET(SegLine."Segment No.");`

---

### Codeunit 5051.CopyFieldsToInteractLogEntry

- Depth: 3
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.CopyFieldsToInteractLogEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5051.TestFields

- Depth: 3
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.TestFields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | READ | 1 |
| Table 5050 | READ | 1 |
| Table 5051 | READ | 2 |
| Table 5064 | READ | 1 |
| Table 5071 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:394` — `Cont.GET("Contact No.");`
- **record_lookup** — IF ("Document Type" = "Document Type"::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:397` — `Salesperson.GET("Salesperson Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:400` — `InteractTmpl.GET("Interaction Template Code");`
- **record_lookup** — IF ("Campaign No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:402` — `Campaign.GET("Campaign No.");`
- **record_lookup** — CASE ("Correspondence Type") = "Correspondence Type"::"E-Mail" → IF ("Contact Alt. Address Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:406` — `ContAltAddr.GET("Contact No.","Contact Alt. Address Code");`
- **record_validation** — CASE ("Correspondence Type") = "Correspondence Type"::"E-Mail" → IF ("Contact Alt. Address Code" <> '') THEN → IF (ContAltAddr."E-Mail" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:408` — `Cont.TESTFIELD("E-Mail");`
- **record_validation** — CASE ("Correspondence Type") = "Correspondence Type"::"E-Mail" → IF ("Contact Alt. Address Code" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:410` — `Cont.TESTFIELD("E-Mail");`
- **record_lookup** — CASE ("Correspondence Type") = "Correspondence Type"::Fax → IF ("Contact Alt. Address Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:413` — `ContAltAddr.GET("Contact No.","Contact Alt. Address Code");`
- **record_validation** — CASE ("Correspondence Type") = "Correspondence Type"::Fax → IF ("Contact Alt. Address Code" <> '') THEN → IF (ContAltAddr."Fax No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:415` — `Cont.TESTFIELD("Fax No.");`
- **record_validation** — CASE ("Correspondence Type") = "Correspondence Type"::Fax → IF ("Contact Alt. Address Code" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:417` — `Cont.TESTFIELD("Fax No.");`

---

### Codeunit 5052.Send

- Depth: 3
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5050 | READ | 1 |
| Table 5062 | READ | 3 |
| Table 5065 | READ | 1 |
| Table 5074 | READ | 3 |
| Table 5065 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (DeliverySorter.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:71` — `NoOfAttachments := DeliverySorter.COUNT;`
- **record_validation** — IF (DeliverySorter.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:72-73` — `REPEAT
          DeliverySorter.TESTFIELD("Correspondence Type");`
- **error** — IF (DeliverySorter.FIND('-')) THEN → IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:75` — `ERROR(Text008);`
- **record_write** — IF (DeliverySorter.FIND('-')) THEN → IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:80` — `TempDeliverySorterWord.INSERT;`
- **record_write** — IF (DeliverySorter.FIND('-')) THEN → IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:83` — `TempDeliverySorterOther.INSERT;`
- **record_lookup** — IF (TempDeliverySorterOther.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:97` — `NoOfAttachments := TempDeliverySorterOther.COUNT;`
- **record_lookup** — IF (TempDeliverySorterOther.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:100` — `InteractLogEntry.GET(TempDeliverySorterOther."No.");`
- **record_lookup** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:102` — `Attachment.GET(TempDeliverySorterOther."Attachment No.");`
- **record_validation** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:103` — `Attachment.TESTFIELD("File Extension");`
- **record_calculation** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:104` — `Attachment.CALCFIELDS(Attachment);`
- **record_lookup** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:115` — `Contact.GET(InteractLogEntry."Contact No.");`
- **record_write** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:120` — `InteractLogEntry.MODIFY;`
- **commit** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:121` — `COMMIT;`
- **record_write** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:127` — `InteractLogEntry.MODIFY;`
- **commit** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:128` — `COMMIT;`

---

### Codeunit 90.DivideAmount

- Depth: 3
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.DivideAmount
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
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.DividePrepmtAmountLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.GetCurrency

- Depth: 3
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.GetCurrency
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
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.GetGLSetup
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
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.InsertedPrepmtVATBaseToDeduct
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
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.InvoiceRounding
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
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.MAX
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
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.RoundAmount
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.TestGetRcptPPmtAmtToDeduct

- Depth: 3
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.TestGetRcptPPmtAmtToDeduct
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

### Table 39.CalcVATAmountLines

- Depth: 3
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Table 39.CalcVATAmountLines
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

### Table 4.InitRoundingPrecision

- Depth: 3
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Table 4.Initialize → Table 4.InitRoundingPrecision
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

### Table 4.InvoiceRoundingDirection

- Depth: 3
- Call path: Report 50062 → Codeunit 444.GetPurchLines → Codeunit 444.InitInvoiceRoundingLine → Table 4.InvoiceRoundingDirection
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

### Table 461.InsertInvLineBuffer

- Depth: 3
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Table 461.InsertInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5062.ConstDiskFileName

- Depth: 3
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ConstDiskFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5062.ExportAttachmentToServerFile

- Depth: 3
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5079 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5062.txt:224` — `RMSetup.GET;`
- **record_validation** — IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5062.txt:226` — `RMSetup.TESTFIELD("Attachment Storage Location");`
- **exit** — CASE ("Storage Type") = "Storage Type"::Embedded → IF (Attachment.HASVALUE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5062.txt:236` — `EXIT(TRUE);`
- **exit** — CASE ("Storage Type") = "Storage Type"::Embedded (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5062.txt:238` — `EXIT(FALSE);`
- **exit** — CASE ("Storage Type") = "Storage Type"::"Disk File" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5062.txt:245` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5062.txt:249` — `EXIT(FALSE);`

---

### Codeunit 11.DateNotAllowed

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 11.DateNotAllowed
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

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:108` — `EXIT(GLEntryNo);`

---

### Codeunit 378.ReadLines

- Depth: 4
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 378.PrepmtGetAnyExtText → Codeunit 378.ReadLines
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

### Codeunit 396.GetNextNo

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 397.NewMessage

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 397.NewMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit397.txt:34` — `EXIT(CreateAndSendMessage(ToAddresses,CcAddresses,BccAddresses,Subject,Body,AttachFilename,ShowNewMailDialogOnSend,TRUE));`

---

### Codeunit 419.BLOBExportToServerFile

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.BLOBExportToServerFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (FILE.EXISTS(FilePath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:491` — `ERROR(Text013,FilePath);`

---

### Codeunit 419.ClientTempFileName

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:135` — `ClientFileHelper.Delete(ClientTempPath + '\' + PathHelper.GetFileName(ClientFileName));`

---

### Codeunit 419.CombinePath

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CombinePath
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:465` — `EXIT(PathHelper.Combine(BasePath,Suffix));`

---

### Codeunit 419.CopyServerFile

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.CopyServerFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.CreateClientTempSubDirectory

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CreateClientTempSubDirectory
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.DeleteClientDirectory

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.DeleteClientDirectory
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — IF (ClientDirectoryExists(DirectoryPath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:318` — `DirectoryHelper.Delete(DirectoryPath,TRUE);`

---

### Codeunit 419.GetFileName

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.GetFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:419` — `EXIT(PathHelper.GetFileName(FilePath));`

---

### Codeunit 419.MoveFile

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.MoveFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **error** — IF (NOT ClientFileHelper.Exists(SourceFileName)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:359` — `ERROR(Text004,SourceFileName);`
- **exit** — IF (UPPERCASE(SourceFileName) = UPPERCASE(TargetFileName)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:362` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:368` — `ClientFileHelper.Delete(SourceFileName);`

---

### Codeunit 419.ServerTempFileName

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.ServerTempFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.AdjustInvLineBuffers

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.AdjustInvLineBuffers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.AmountToLCY

- Depth: 4
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.RoundAmounts → Codeunit 444.AmountToLCY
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

### Codeunit 444.CheckDim

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CheckDim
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

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CheckOpenPrepaymentLines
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

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CompressInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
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

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CopyCommentLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 122 | REF | 1 |
| Table 124 | REF | 1 |
| Table 43 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1290` — `PurchCommentLine2.INSERT;`

---

### Codeunit 444.CreateDimensions

- Depth: 4
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.InsertInvoiceRounding → Codeunit 444.CreateDimensions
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
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.FillInvLineBuffer → Codeunit 444.FillInvLineBufKey
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.GetCalcPmtDiscOnCrMemos

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.GetCalcPmtDiscOnCrMemos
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

### Codeunit 444.InsertExtendedText

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.InsertExtendedText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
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

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.InsertPurchCrMemoHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 124 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1522` — `PurchCrMemoHdr.INSERT;`

---

### Codeunit 444.InsertPurchCrMemoLine

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.InsertPurchCrMemoLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 125 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1616` — `PurchCrMemoLine.INSERT;`

---

### Codeunit 444.InsertPurchInvHeader

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.InsertPurchInvHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 122 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1495` — `PurchInvHeader.INSERT;`

---

### Codeunit 444.InsertPurchInvLine

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.InsertPurchInvLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 123 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1574` — `PurchInvLine.INSERT;`

---

### Codeunit 444.RunGenJnlPostLine

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.RunGenJnlPostLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.UpdatePurchaseDocument

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.UpdatePurchaseDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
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

### Codeunit 5051.FindInteractTmplSetupCaption

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.CopyFieldsToCampaignEntry → Codeunit 5051.FindInteractTmplSetupCaption
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5122 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:482` — `InteractionTmplSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:535` — `EXIT(InteractTmplSetupCaption);`

---

### Codeunit 5052.InteractionEMail

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5052.InteractionEMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5050 | READ | 2 |
| Table 5051 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (InteractLogEntry."Contact Alt. Address Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:187` — `Cont.GET(InteractLogEntry."Contact No.");`
- **exit** — IF (InteractLogEntry."Contact Alt. Address Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:188` — `EXIT(Cont."E-Mail");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:190` — `ContAltAddr.GET(InteractLogEntry."Contact No.",InteractLogEntry."Contact Alt. Address Code");`
- **exit** — IF (ContAltAddr."E-Mail" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:192` — `EXIT(ContAltAddr."E-Mail");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:194` — `Cont.GET(InteractLogEntry."Contact No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:195` — `EXIT(Cont."E-Mail");`

---

### Codeunit 5054.IsWordDocumentExtension

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.IsWordDocumentExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((UPPERCASE(FileExtension) <> 'DOC') AND
         (UPPERCASE(FileExtension) <> 'DOCX') AND
         (UPPERCASE(FileExtension) <> '.DOC') AND
         (UPPERCASE(FileExtension) <> '.DOCX')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:949` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:951` — `EXIT(TRUE);`

---

### Codeunit 5054.Merge

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:148-149` — `TempDeliverySorter.SETCURRENTKEY(
        "Attachment No.","Correspondence Type",Subject,"Send Word Docs. as Attmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:150` — `TempDeliverySorter.SETFILTER("Correspondence Type",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:151` — `NoOfRecords := TempDeliverySorter.COUNT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:152` — `TempDeliverySorter.FIND('-');`
- **record_write** — IF (NOT FirstRecord AND
           ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR
            (TempDeliverySorter."Correspondence Type" <> LastCorrType) OR
            (TempDeliverySorter.Subject <> LastSubject) OR
            (TempDeliverySorter."Send Word Docs. as Attmt." <> LastSendWordDocsAsAttmt))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:173` — `TempDeliverySorter2.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:179` — `TempDeliverySorter2.INSERT;`

---

### Codeunit 90.AdjustInvLineWith100PctPrepmt

- Depth: 4
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.TestGetRcptPPmtAmtToDeduct → Codeunit 90.AdjustInvLineWith100PctPrepmt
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

- **record_lookup** — IF (PurchInvoiceLine."Prepayment %" = 100) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5874` — `PurchOrderLine.FIND;`
- **record_write** — IF (PurchInvoiceLine."Prepayment %" = 100) THEN → IF (TempTotalPurchLine."Qty. to Invoice" = PurchOrderLine.Quantity - PurchOrderLine."Quantity Invoiced") THEN → IF (DiffAmtToDeduct <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5882` — `PurchInvoiceLine.MODIFY;`

---

### Codeunit 90.GetLineDataFromOrder

- Depth: 4
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.InsertedPrepmtVATBaseToDeduct → Codeunit 90.GetLineDataFromOrder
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
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.DivideAmount → Codeunit 90.GetPrepmtDiffToLineAmount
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
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.InsertedPrepmtVATBaseToDeduct → Codeunit 90.GetQtyToInvoice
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
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.RoundAmount → Codeunit 90.IncrAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.Increment

- Depth: 4
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.RoundAmount → Codeunit 90.Increment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 90.UpdatePrepmtAmountInvBuf

- Depth: 4
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.DividePrepmtAmountLCY → Codeunit 90.UpdatePrepmtAmountInvBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 23.CheckBlockedVendOnDocs

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Table 23.CheckBlockedVendOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 4
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.DividePrepmtAmountLCY → Table 330.ExchangeAmtFCYToLCY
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

### Table 330.VATExchangeAmtFCYToLCY

- Depth: 4
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Codeunit 90.RoundAmount → Table 330.VATExchangeAmtFCYToLCY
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

### Table 39.GetAbsMin

- Depth: 4
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Table 39.CalcVATAmountLines → Table 39.GetAbsMin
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

- Depth: 4
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Table 39.CalcVATAmountLines → Table 39.GetLineAmountToHandle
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

- Depth: 4
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Table 39.CalcVATAmountLines → Table 39.GetVPGInvRoundAcc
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

### Table 39.ZeroAmountLine

- Depth: 4
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Table 39.CalcVATAmountLines → Table 39.ZeroAmountLine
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

### Table 461.IncrAmounts

- Depth: 4
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.RoundAmounts → Table 461.IncrAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 461.ReverseAmounts

- Depth: 4
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Table 461.ReverseAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5062.ExportAttachmentToClientFile

- Depth: 4
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Table 5062.ExportAttachmentToClientFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5079 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5062.txt:151` — `RMSetup.GET;`
- **record_validation** — IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5062.txt:153` — `RMSetup.TESTFIELD("Attachment Storage Location");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5062.txt:167` — `EXIT(Success)`

---

### Codeunit 12.Code

- Depth: 5
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:126` — `EXIT;`

---

### Codeunit 396.GetNextNo3

- Depth: 5
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:247` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:251` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:252` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:254-256` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:257-259` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:266` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:267-269` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:274` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:275` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:286` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:287-289` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:298` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:300-302` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:304` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:307` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:310` — `EXIT(NoSeriesLine."Last No. Used");`

---

### Codeunit 397.CreateAndSendMessage

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 397.NewMessage → Codeunit 397.CreateAndSendMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit397.txt:44` — `EXIT(Send);`

---

### Codeunit 408.GetDefaultDimID

- Depth: 5
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.InsertInvoiceRounding → Codeunit 444.CreateDimensions → Codeunit 408.GetDefaultDimID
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

### Codeunit 419.ClientDirectoryExists

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.DeleteClientDirectory → Codeunit 419.ClientDirectoryExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:306` — `EXIT(DirectoryHelper.Exists(DirectoryPath));`

---

### Codeunit 419.CreateClientDirectory

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CreateClientTempSubDirectory → Codeunit 419.CreateClientDirectory
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.CreateFileNameWithExtension

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName → Codeunit 419.CreateFileNameWithExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.DeleteClientFile

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CreateClientTempSubDirectory → Codeunit 419.DeleteClientFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT ClientFileHelper.Exists(FilePath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:288` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:290` — `ClientFileHelper.Delete(FilePath);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:291` — `EXIT(TRUE);`

---

### Codeunit 419.DeleteServerFile

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Table 5062.ExportAttachmentToClientFile → Codeunit 419.DeleteServerFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT EXISTS(FilePath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:384` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:386` — `ServerFileHelper.Delete(FilePath);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:387` — `EXIT(TRUE);`

---

### Codeunit 419.DownloadTempFile

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName → Codeunit 419.DownloadTempFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:163` — `EXIT(FileName);`

---

### Codeunit 419.GetDirectoryName

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName → Codeunit 419.GetDirectoryName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (FileName = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:430` — `EXIT(FileName);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:433` — `EXIT(PathHelper.GetDirectoryName(FileName));`

---

### Codeunit 419.Magicpath

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Table 5062.ExportAttachmentToClientFile → Codeunit 419.Magicpath
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:227` — `EXIT('<TEMP>');`

---

### Codeunit 419.ValidateClientPath

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.MoveFile → Codeunit 419.ValidateClientPath
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (FilePath = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:677` — `EXIT;`
- **exit** — IF (DirectoryHelper.Exists(FilePath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:679` — `EXIT;`
- **error** — IF (CONFIRM(CreatePathQst,TRUE,FilePath)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:684` — `ERROR('');`

---

### Codeunit 444.CalcPrepmtAmtInvLCYInLines

- Depth: 5
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.AdjustInvLineBuffers → Codeunit 444.CalcPrepmtAmtInvLCYInLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:512` — `TempPrepmtInvLineBuf.CALCSUMS(Amount,"Amount Incl. VAT");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:525` — `PurchLine.GET(PurchHeader."Document Type",PurchHeader."No.",TempPrepmtInvLineBuf."Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:537` — `PurchLine.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:539` — `TempPrepmtInvLineBuf.DELETEALL;`

---

### Codeunit 444.CheckDimComb

- Depth: 5
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CheckDim → Codeunit 444.CheckDimComb
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (PurchLine."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1229` — `ERROR(Text007,PurchHeader."Document Type",PurchHeader."No.",DimMgt.GetDimCombErr);`
- **error** — IF (PurchLine."Line No." <> 0) THEN → IF (NOT DimMgt.CheckDimIDComb(PurchLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1232` — `ERROR(Text008,PurchHeader."Document Type",PurchHeader."No.",PurchLine."Line No.",DimMgt.GetDimCombErr);`

---

### Codeunit 444.CheckDimValuePosting

- Depth: 5
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CheckDim → Codeunit 444.CheckDimValuePosting
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | REF | 1 |
| Table 167 | REF | 2 |
| Table 23 | REF | 1 |
| Table 5071 | REF | 1 |
| Table 5714 | REF | 1 |
| Table 99000754 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (PurchLine."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1253-1255` — `ERROR(
            Text009,
            PurchHeader."Document Type",PurchHeader."No.",DimMgt.GetDimValuePostingErr);`
- **error** — IF (PurchLine."Line No." = 0) ELSE → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:1264-1266` — `ERROR(
            Text010,
            PurchHeader."Document Type",PurchHeader."No.",PurchLine."Line No.",DimMgt.GetDimValuePostingErr);`

---

### Codeunit 444.GetCurrencyAmountRoundingPrecision

- Depth: 5
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.UpdatePurchaseDocument → Codeunit 444.GetCurrencyAmountRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:639` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:640` — `EXIT(Currency."Amount Rounding Precision");`

---

### Codeunit 444.GetPrepmtAccNo

- Depth: 5
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.FillInvLineBuffer → Codeunit 444.FillInvLineBufKey → Codeunit 444.GetPrepmtAccNo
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

### Codeunit 444.InsertCorrInvLineBuffer

- Depth: 5
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.AdjustInvLineBuffers → Codeunit 444.InsertCorrInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5054.ExecuteMerge

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5062 | READ | 5 |
| Table 5065 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (TempDeliverySorter.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:237` — `NoOfRecords := TempDeliverySorter.COUNT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:239` — `Attachment.GET(TempDeliverySorter."Attachment No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:240` — `Attachment.CALCFIELDS(Attachment);`
- **exit** — IF (NOT DocumentContainMergefields(Attachment)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:245` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:255` — `TempDeliverySorter.FIND('-');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:256` — `Attachment.GET(TempDeliverySorter."Attachment No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:257` — `Attachment.CALCFIELDS(Attachment);`
- **error** — IF (NOT IsWordDocumentExtension(Attachment."File Extension")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:259` — `ERROR(STRSUBSTNO(Text010,Attachment.TABLECAPTION,Attachment."No.",Attachment.FIELDCAPTION("File Extension")));`
- **error** — IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:262` — `ERROR(Text011);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:265` — `Attachment.CALCFIELDS("Merge Source");`
- **record_lookup** — IF (Attachment."Merge Source".HASVALUE) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:279-280` — `REPEAT
          InteractLogEntry.GET(TempDeliverySorter."No.");`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:354` — `COMMIT;`

---

### Codeunit 5054.ImportMergeSourceFile

- Depth: 5
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ImportMergeSourceFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5062 | READ | 2 |
| Table 5062 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:821` — `Attachment.GET(AttachmentNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:822` — `Attachment.CALCFIELDS("Merge Source");`
- **exit** — IF (NOT Attachment."Merge Source".HASVALUE) THEN → IF (NOT DocumentContainMergefields(Attachment)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:825` — `EXIT;`
- **record_write** — IF (NOT Attachment."Merge Source".HASVALUE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:831` — `Attachment.MODIFY;`

---

### Codeunit 90.CalcRoundedAmount

- Depth: 5
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.CreatePrepmtLines → Codeunit 90.DividePrepmtAmountLCY → Codeunit 90.UpdatePrepmtAmountInvBuf → Codeunit 90.CalcRoundedAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit90.txt:5628` — `EXIT(AmountRnded);`

---

### Table 23.VendBlockedErrorMessage

- Depth: 5
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Table 23.CheckBlockedVendOnDocs → Table 23.VendBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table23.txt:1120` — `ERROR(Text007,Action,Vend2."No.",Vend2.Blocked);`

---

### Table 39.CalcPrepaymentToDeduct

- Depth: 5
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.UpdatePurchaseDocument → Table 39.CalcPrepaymentToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.GetPurchHeader

- Depth: 5
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Table 39.CalcVATAmountLines → Table 39.GetLineAmountToHandle → Table 39.GetPurchHeader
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

- Depth: 5
- Call path: Report 50062 → Codeunit 90.GetPurchLines → Codeunit 90.SumPurchLines2 → Table 39.CalcVATAmountLines → Table 39.GetVPGInvRoundAcc → Table 39.GetPurchSetup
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

### Table 461.AdjustVATBase

- Depth: 5
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.AdjustInvLineBuffers → Table 461.AdjustVATBase
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 11.RunCheck

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code → Codeunit 11.RunCheck
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1108 | READ | 1 |
| Table 18 | READ | 2 |
| Table 23 | READ | 2 |
| Table 3 | READ | 1 |
| Table 410 | READ | 1 |
| Table 413 | READ | 6 |
| Table 50 | READ | 1 |
| Table 80 | READ | 1 |
| Table 13 | REF | 1 |
| Table 167 | REF | 1 |
| Table 5071 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:59-61` — `WITH GenJnlLine DO BEGIN
        IF EmptyLine THEN
          EXIT;`
- **record_lookup** — IF ("Posting Date" <> NORMALDATE("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:73` — `AccountingPeriod.GET(NORMALDATE("Posting Date") + 1);`
- **record_validation** — IF ("Posting Date" <> NORMALDATE("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:74` — `AccountingPeriod.TESTFIELD("New Fiscal Year",TRUE);`
- **record_validation** — IF ("Posting Date" <> NORMALDATE("Posting Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:75` — `AccountingPeriod.TESTFIELD("Date Locked",TRUE);`
- **error** — IF (("Account Type" IN
            ["Account Type"::Customer,
             "Account Type"::Vendor,
             "Account Type"::"Fixed Asset",
             "Account Type"::"IC Partner"]) AND
           ("Bal. Account Type" IN
            ["Bal. Account Type"::Customer,
             "Bal. Account Type"::Vendor,
             "Bal. Account Type"::"Fixed Asset",
             "Bal. Account Type"::"IC Partner"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:101-103` — `ERROR(
            Text002,
            FIELDCAPTION("Account Type"),FIELDCAPTION("Bal. Account Type"));`
- **error** — IF (("Recurring Method" IN
            ["Recurring Method"::"B  Balance","Recurring Method"::"RB Reversing Balance"]) AND
           ("Currency Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:127-129` — `ERROR(
            Text004,
            FIELDCAPTION("Currency Code"),FIELDCAPTION("Recurring Method"),"Recurring Method");`
- **error** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::"G/L Account" → IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("VAT Amount" + "VAT Base Amount" <> Amount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:143-145` — `ERROR(
                      Text005,FIELDCAPTION("VAT Amount"),FIELDCAPTION("VAT Base Amount"),
                      FIELDCAPTION(Amount));`
- **error** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::"G/L Account" → IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("Currency Code" <> '') THEN → IF ("VAT Amount (LCY)" + "VAT Base Amount (LCY)" <> "Amount (LCY)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:148-150` — `ERROR(
                        Text005,FIELDCAPTION("VAT Amount (LCY)"),
                        FIELDCAPTION("VAT Base Amount (LCY)"),FIELDCAPTION("Amount (LCY)"));`
- **error** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::Customer,"Account Type"::Vendor → IF ((("Account Type" = "Account Type"::Customer) AND
                    ("Bal. Gen. Posting Type" = "Bal. Gen. Posting Type"::Purchase)) OR
                   (("Account Type" = "Account Type"::Vendor) AND
                    ("Bal. Gen. Posting Type" = "Bal. Gen. Posting Type"::Sale))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:166-170` — `ERROR(
                    STRSUBSTNO(
                      Text010,
                      FIELDCAPTION("Account Type"),"Account Type",
                      FIELDCAPTION("Bal. Gen. Posting Type"),"Bal. Gen. Posting Type"));`
- **record_lookup** — IF ("Account No." <> '') THEN → CASE ("Account Type") = "Account Type"::"IC Partner" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:207` — `ICPartner.GET("Account No.");`
- **error** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::"G/L Account" → IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:227-229` — `ERROR(
                      Text006,FIELDCAPTION("Bal. VAT Amount"),FIELDCAPTION("Bal. VAT Base Amount"),
                      FIELDCAPTION(Amount));`
- **error** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::"G/L Account" → IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND
                   ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")) THEN → IF ("Currency Code" <> '') THEN → IF ("Bal. VAT Amount (LCY)" + "Bal. VAT Base Amount (LCY)" <> -"Amount (LCY)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:232-234` — `ERROR(
                        Text006,FIELDCAPTION("Bal. VAT Amount (LCY)"),
                        FIELDCAPTION("Bal. VAT Base Amount (LCY)"),FIELDCAPTION("Amount (LCY)"));`
- **error** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::Customer,"Bal. Account Type"::Vendor → IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND
                    ("Gen. Posting Type" = "Gen. Posting Type"::Purchase)) OR
                   (("Bal. Account Type" = "Bal. Account Type"::Vendor) AND
                    ("Gen. Posting Type" = "Gen. Posting Type"::Sale))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:250-254` — `ERROR(
                    STRSUBSTNO(
                      Text010,
                      FIELDCAPTION("Bal. Account Type"),"Bal. Account Type",
                      FIELDCAPTION("Gen. Posting Type"),"Gen. Posting Type"));`
- **record_lookup** — IF ("Bal. Account No." <> '') THEN → CASE ("Bal. Account Type") = "Bal. Account Type"::"IC Partner" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:301` — `ICPartner.GET("Bal. Account No.");`
- **record_validation** — IF ("IC Partner G/L Acc. No." <> '') THEN → IF (ICGLAcount.GET("IC Partner G/L Acc. No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:310` — `ICGLAcount.TESTFIELD(Blocked,FALSE);`
- **object_run** — IF (("Account Type" = "Account Type"::"Fixed Asset") OR
           ("Bal. Account Type" = "Bal. Account Type"::"Fixed Asset")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:339` — `CODEUNIT.RUN(CODEUNIT::"FA Jnl.-Check Line",GenJnlLine);`
- **exit** — IF (OverrideDimErr) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:349` — `EXIT;`
- **error** — IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:352-355` — `ERROR(
            Text011,
            TABLECAPTION,"Journal Template Name","Journal Batch Name","Line No.",
            DimMgt.GetDimCombErr);`
- **error** — IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) THEN → IF ("Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:369-372` — `ERROR(
              Text012,
              TABLECAPTION,"Journal Template Name","Journal Batch Name","Line No.",
              DimMgt.GetDimValuePostingErr)`
- **error** — IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) THEN → IF ("Line No." <> 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit11.txt:374` — `ERROR(DimMgt.GetDimValuePostingErr);`

---

### Codeunit 11.SetOverDimErr

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code → Codeunit 11.SetOverDimErr
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.CaptureOrRefundCreditCardPmnt

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code → Codeunit 12.CaptureOrRefundCreditCardPmnt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE ("Document Type") = "Document Type"::Payment (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4481` — `EXIT(DOPaymentMgt.CaptureGenJnlLine(GenJnlLine));`
- **exit** — CASE ("Document Type") = "Document Type"::Refund (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4483` — `EXIT(DOPaymentMgt.RefundGenJnlLine(GenJnlLine));`
- **error** — CASE ("Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:4485` — `ERROR(IncorrectDocTypeErr,"Document Type");`

---

### Codeunit 12.CheckPostUnrealizedVAT

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code → Codeunit 12.CheckPostUnrealizedVAT
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.ContinuePosting

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code → Codeunit 12.ContinuePosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1228` — `TempGLEntryBuf.DELETEALL;`

---

### Codeunit 12.ExchangeAccounts

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code → Codeunit 12.ExchangeAccounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.FinishPosting

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code → Codeunit 12.FinishPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1108 | READ | 1 |
| Table 17 | WRITE | 1 |
| Table 45 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (TempGLEntryBuf.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1248` — `GlobalGLEntry.INSERT;`
- **record_write** — IF (TempGLEntryBuf.FINDSET) THEN → IF (GLReg."To Entry No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1254` — `GLReg.INSERT;`
- **record_write** — IF (TempGLEntryBuf.FINDSET) THEN → IF (GLReg."To Entry No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1257` — `GLReg.MODIFY;`

---

### Codeunit 12.InitAmounts

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code → Codeunit 12.InitAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:210` — `Currency.GET("Currency Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:211` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:229` — `EXIT(Currency."Amount Rounding Precision");`

---

### Codeunit 12.InitLastDocDate

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code → Codeunit 12.InitLastDocDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.PostGenJnlLine

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code → Codeunit 12.PostGenJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 12.StartPosting

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code → Codeunit 12.StartPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 17 | READ | 1 |
| Table 254 | READ | 1 |
| Table 45 | READ | 1 |
| Table 50 | READ | 3 |
| Table 80 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1176` — `AccountingPeriod.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1177` — `AccountingPeriod.SETCURRENTKEY(Closed);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1178` — `AccountingPeriod.SETRANGE(Closed,FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1179` — `AccountingPeriod.FINDFIRST;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit12.txt:1209` — `TempGLEntryBuf.DELETEALL;`

---

### Codeunit 396.IncrementNoText

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.IncrementNoText
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.SetNoSeriesLineFilter

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3 → Codeunit 396.SetNoSeriesLineFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:343` — `NoSeriesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:344` — `NoSeriesLine.SETCURRENTKEY("Series Code","Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:345` — `NoSeriesLine.SETRANGE("Series Code",NoSeriesCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:346` — `NoSeriesLine.SETRANGE("Starting Date",0D,StartDate);`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:348` — `NoSeriesLine.SETRANGE("Starting Date",NoSeriesLine."Starting Date");`
- **record_filter** — IF (NoSeriesLine.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:349` — `NoSeriesLine.SETRANGE(Open,TRUE);`

---

### Codeunit 397.AttachFile

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 397.NewMessage → Codeunit 397.CreateAndSendMessage → Codeunit 397.AttachFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 397.CreateMessage

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 397.NewMessage → Codeunit 397.CreateAndSendMessage → Codeunit 397.CreateMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 397.Initialize

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 397.NewMessage → Codeunit 397.CreateAndSendMessage → Codeunit 397.Initialize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 397.Send

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 397.NewMessage → Codeunit 397.CreateAndSendMessage → Codeunit 397.Send
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit397.txt:82` — `EXIT(OutlookMessageHelper.Send);`

---

### Codeunit 408.CheckDimIDComb

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CheckDim → Codeunit 444.CheckDimComb → Codeunit 408.CheckDimIDComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |
| Table 360 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:260` — `TempDimBuf1.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:261` — `TempDimBuf1.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:262` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:263` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:271` — `TempDimBuf1.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:274` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:275` — `EXIT(CheckDimComb);`

---

### Codeunit 408.CheckDimValuePosting

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CheckDim → Codeunit 444.CheckDimValuePosting → Codeunit 408.CheckDimValuePosting
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 5 |
| Table 480 | READ | 7 |

**Source-level effects by branch**

- **exit** — IF (NOT CheckBlockedDimAndValues(DimSetID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:286` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:287` — `DefaultDim.SETFILTER("Value Posting",'<>%1',DefaultDim."Value Posting"::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:288` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:289` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:291-293` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:295-296` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:298-299` — `REPEAT
                DimSetEntry.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:319` — `EXIT(FALSE);`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:323` — `DimVal.SETRANGE(DimVal."Dimension Code",DefaultDim."Dimension Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:325` — `DimVal.SETFILTER(DimVal.Code,DefaultDim."Prohibit Dimension Value Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:327` — `DimVal.SETRANGE(DimVal.Code,DimSetEntry."Dimension Value Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN → IF (DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:332` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') THEN → IF (NOT DimSetEntry.FINDFIRST OR
                           (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:362` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') ELSE → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:379` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"No Code" → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:399` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:407` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:408` — `EXIT(TRUE);`

---

### Codeunit 408.GetDimCombErr

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CheckDim → Codeunit 444.CheckDimComb → Codeunit 408.GetDimCombErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:551` — `EXIT(DimCombErr);`

---

### Codeunit 408.GetDimensionSet

- Depth: 6
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.InsertInvoiceRounding → Codeunit 444.CreateDimensions → Codeunit 408.GetDefaultDimID → Codeunit 408.GetDimensionSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:70` — `TempDimSetEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:76` — `TempDimSetEntry.INSERT;`

---

### Codeunit 408.GetDimensionSetID

- Depth: 6
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.InsertInvoiceRounding → Codeunit 444.CreateDimensions → Codeunit 408.GetDefaultDimID → Codeunit 408.GetDimensionSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:63` — `EXIT(DimSetEntry.GetDimensionSetID(DimSetEntry2));`

---

### Codeunit 408.GetDimValuePostingErr

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CheckDim → Codeunit 444.CheckDimValuePosting → Codeunit 408.GetDimValuePostingErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1011` — `EXIT(DimValuePostingErr);`

---

### Codeunit 408.GetGLSetup

- Depth: 6
- Call path: Report 50062 → Codeunit 444.BuildInvLineBuffer2 → Codeunit 444.BuildInvLineBuffer → Codeunit 444.InsertInvoiceRounding → Codeunit 444.CreateDimensions → Codeunit 408.GetDefaultDimID → Codeunit 408.GetGLSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotGLSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:245` — `GLSetup.GET;`

---

### Codeunit 408.TypeToTableID3

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.CheckDim → Codeunit 444.CheckDimValuePosting → Codeunit 408.TypeToTableID3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | REF | 1 |
| Table 156 | REF | 1 |
| Table 27 | REF | 1 |
| Table 5600 | REF | 1 |
| Table 5800 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (Type) = Type::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:691` — `EXIT(0);`
- **exit** — CASE (Type) = Type::"G/L Account" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:693` — `EXIT(DATABASE::"G/L Account");`
- **exit** — CASE (Type) = Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:695` — `EXIT(DATABASE::Item);`
- **exit** — CASE (Type) = Type::Resource (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:697` — `EXIT(DATABASE::Resource);`
- **exit** — CASE (Type) = Type::"Fixed Asset" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:699` — `EXIT(DATABASE::"Fixed Asset");`
- **exit** — CASE (Type) = Type::"Charge (Item)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:701` — `EXIT(DATABASE::"Item Charge");`

---

### Codeunit 444.CalcRndedAmount

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.AdjustInvLineBuffers → Codeunit 444.CalcPrepmtAmtInvLCYInLines → Codeunit 444.CalcRndedAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 444.GetCorrBalAccNo

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.AdjustInvLineBuffers → Codeunit 444.InsertCorrInvLineBuffer → Codeunit 444.GetCorrBalAccNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit444.txt:607` — `EXIT(BalAccNo);`

---

### Codeunit 444.ReverseDecArray

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.AdjustInvLineBuffers → Codeunit 444.CalcPrepmtAmtInvLCYInLines → Codeunit 444.ReverseDecArray
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5052.InteractionFax

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge → Codeunit 5052.InteractionFax
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5050 | READ | 2 |
| Table 5051 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (InteractLogEntry."Contact Alt. Address Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:204` — `Cont.GET(InteractLogEntry."Contact No.");`
- **exit** — IF (InteractLogEntry."Contact Alt. Address Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:205` — `EXIT(Cont."Fax No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:207` — `ContAltAddr.GET(InteractLogEntry."Contact No.",InteractLogEntry."Contact Alt. Address Code");`
- **exit** — IF (ContAltAddr."Fax No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:209` — `EXIT(ContAltAddr."Fax No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:211` — `Cont.GET(InteractLogEntry."Contact No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:212` — `EXIT(Cont."Fax No.");`

---

### Codeunit 5054.AddFieldsToMergeSource

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge → Codeunit 5054.AddFieldsToMergeSource
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | READ | 1 |
| Table 5050 | READ | 1 |
| Table 5065 | READ | 2 |
| Table 79 | READ | 1 |
| Table 9 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:722` — `Contact.GET(ContactNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:723` — `CompanyInfo.GET;`

---

### Codeunit 5054.AppendToMergeSource

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge → Codeunit 5054.AppendToMergeSource
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5054.CloseAndDownloadMergeSource

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge → Codeunit 5054.CloseAndDownloadMergeSource
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:634` — `EXIT(MergeClientFileName);`

---

### Codeunit 5054.CreateHeader

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge → Codeunit 5054.CreateHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5079 | READ | 1 |

**Source-level effects by branch**

- **error** — IF (NOT WordMergefile.CreateMergeFile(MergeFileName)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:453` — `ERROR(Text017 + Text018);`
- **record_lookup** — IF (LanguageCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:460` — `RMSetup.GET;`

---

### Codeunit 5054.CreateMergeSource

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge → Codeunit 5054.CreateMergeSource
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5054.DeleteFile

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge → Codeunit 5054.DeleteFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (FileName = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:571` — `EXIT(FALSE);`
- **exit** — IF (NOT FileMgt.ClientFileExists(FileName)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:574` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:580` — `EXIT(NOT FileMgt.ClientFileExists(FileName));`

---

### Codeunit 5054.DocumentContainMergefields

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge → Codeunit 5054.DocumentContainMergefields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((UPPERCASE(Attachment."File Extension") <> 'DOC') AND
         (UPPERCASE(Attachment."File Extension") <> 'DOCX')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:594` — `EXIT(FALSE);`

---

### Codeunit 5054.PopulateInterLogEntryToMergeSource

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge → Codeunit 5054.PopulateInterLogEntryToMergeSource
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5062 | READ | 1 |
| Table 5065 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:646` — `Attachment.CALCFIELDS("Merge Source");`

---

### Codeunit 5054.SendAttachmentWithoutMergeFields

- Depth: 6
- Call path: Report 50062 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge → Codeunit 5054.SendAttachmentWithoutMergeFields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — CASE (TempDeliverySorter."Correspondence Type") = TempDeliverySorter."Correspondence Type"::"E-Mail" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:935` — `Attachment.TESTFIELD("File Extension");`

---

### Table 39.IsFinalInvoice

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.UpdatePurchaseDocument → Table 39.CalcPrepaymentToDeduct → Table 39.IsFinalInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table39.txt:4516` — `EXIT("Qty. to Invoice" = Quantity - "Quantity Invoiced");`

---

### Table 461.AmountsToArray

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.AdjustInvLineBuffers → Codeunit 444.CalcPrepmtAmtInvLCYInLines → Table 461.AmountsToArray
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 461.FillAdjInvLineBuffer

- Depth: 6
- Call path: Report 50062 → Codeunit 444.CalcVATAmountLines → Codeunit 444.Invoice → Codeunit 444.Code → Codeunit 444.AdjustInvLineBuffers → Codeunit 444.InsertCorrInvLineBuffer → Table 461.FillAdjInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Report 50062.InsertPurchLineTemp

IF condition: PurchLineGlobal.Type <> PurchLineGlobal.Type::Item
- Source: Report50062.txt:1263
- Table field references:
  - PurchLineGlobal -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLineGlobal.Type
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

### Codeunit 444.GetPurchLinesToDeduct

IF condition: PurchLine.FINDSET
- Source: Codeunit444.txt:1408
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine.FINDSET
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

### Codeunit 5051.FindInteractTmplCode

IF condition: InteractionTmplSetup.GET
- Source: Codeunit5051.txt:327
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InteractionTmplSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: Codeunit5051.txt:328
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5051.LogDocument

IF condition: InteractTmplCode = ''
- Source: Codeunit5051.txt:264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InteractTmplCode := FindInteractTmplCode(DocumentType) (source line 263)
      - Upstream DocumentType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InteractTmplLanguage.FINDFIRST
- Source: Codeunit5051.txt:270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True
    - Unresolved incoming values: InteractTmplLanguage.FINDFIRST
  - Incoming path 2: IF (InteractTmplCode = '') = False
    - Unresolved incoming values: InteractTmplLanguage.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Description = ''
- Source: Codeunit5051.txt:273
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True
    - Unresolved incoming values: Description
  - Incoming path 2: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True
    - Unresolved incoming values: Description
  - Incoming path 3: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = False
    - Unresolved incoming values: Description
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccountTableNo
- Source: Codeunit5051.txt:276
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FINDFIRST
- Source: Codeunit5051.txt:291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer)
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo unmatched
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer)
    - Unresolved incoming values: FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalespersonCode = ''
- Source: Codeunit5051.txt:299
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True
    - Unresolved incoming values: SalespersonCode
  - Incoming path 2: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo unmatched -> IF (NOT FINDFIRST) = True
    - Unresolved incoming values: SalespersonCode
  - Incoming path 3: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True
    - Unresolved incoming values: SalespersonCode
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CampaignNo <> ''
- Source: Codeunit5051.txt:318
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True -> IF (SalespersonCode = '') = True
    - Unresolved incoming values: CampaignNo
  - Incoming path 2: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo unmatched -> IF (NOT FINDFIRST) = True -> IF (SalespersonCode = '') = True
    - Unresolved incoming values: CampaignNo
  - Incoming path 3: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True -> IF (SalespersonCode = '') = True
    - Unresolved incoming values: CampaignNo
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 90.GetPurchLines

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit90.txt:3764
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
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

### Table 8.GetLanguageID

IF condition: LanguageCode <> ''
- Source: Table8.txt:53
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GET(LanguageCode)
- Source: Table8.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode <> '') = True
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 365.FormatAddr

IF condition: CountryCode = ''
- Source: Codeunit365.txt:37
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CountryCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Country."Contact Address Format"
- Source: Codeunit365.txt:45
- Table field references:
  - Country -> Table 9 (Country/Region).Contact Address Format [Field 9, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Country."Address Format"
- Source: Codeunit365.txt:86
- Table field references:
  - Country -> Table 9 (Country/Region).Address Format [Field 8, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContLineNo < PostCodeCityLineNo
- Source: Codeunit365.txt:98
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CountryCode = '') = False -> CASE Country."Contact Address Format" unmatched -> CASE Country."Address Format" IN (Country."Address Format"::"Blank Line+Post Code+City")
    - Unresolved incoming values: ContLineNo, PostCodeCityLineNo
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

### Codeunit 5051.LogInteraction

IF condition: NOT Postponed
- Source: Codeunit5051.txt:160
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Postponed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SegLine."Campaign No." <> '') AND (NOT Postponed)
- Source: Codeunit5051.txt:162
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Campaign No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True
    - Unresolved incoming values: SegLine."Campaign No.", Postponed
  - Incoming path 2: IF (NOT Postponed) = False
    - Unresolved incoming values: SegLine."Campaign No.", Postponed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CampaignEntry.FINDFIRST
- Source: Codeunit5051.txt:168
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True
    - Unresolved incoming values: CampaignEntry.FINDFIRST
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True
    - Unresolved incoming values: CampaignEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CampaignEntry.FINDLAST
- Source: Codeunit5051.txt:172
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False
    - Unresolved incoming values: CampaignEntry.FINDLAST
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False
    - Unresolved incoming values: CampaignEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AttachmentTemp.Attachment.HASVALUE
- Source: Codeunit5051.txt:184
- Table field references:
  - AttachmentTemp -> Table 5062 (Attachment).Attachment [Field 2, BLOB]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True
    - Unresolved incoming values: AttachmentTemp.Attachment
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True
    - Unresolved incoming values: AttachmentTemp.Attachment
  - Incoming path 3: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True
    - Unresolved incoming values: AttachmentTemp.Attachment
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")
- Source: Codeunit5051.txt:187
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Line No. [Field 2, Integer]
  - SegLine -> Table 5077 (Segment Line).Attachment No. [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True
    - Unresolved incoming values: SegLine."Line No.", SegLine."Attachment No."
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True
    - Unresolved incoming values: SegLine."Line No.", SegLine."Attachment No."
  - Incoming path 3: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True
    - Unresolved incoming values: SegLine."Line No.", SegLine."Attachment No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File"
- Source: Codeunit5051.txt:199
- Table field references:
  - MarketingSetup -> Table 5079 (Marketing Setup).Attachment Storage Type [Field 35, Option]
- Option member: Attachment Storage Type::Disk File - resolved; allowed values: Embedded, Disk File
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True
    - Unresolved incoming values: MarketingSetup."Attachment Storage Type"
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True
    - Unresolved incoming values: MarketingSetup."Attachment Storage Type"
  - Incoming path 3: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True
    - Unresolved incoming values: MarketingSetup."Attachment Storage Type"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Attachment."No." <> 0
- Source: Codeunit5051.txt:200
- Table field references:
  - Attachment -> Table 5062 (Attachment).No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True
    - Unresolved incoming values: Attachment."No."
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True
    - Unresolved incoming values: Attachment."No."
  - Incoming path 3: IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True
    - Unresolved incoming values: Attachment."No."
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FileName <> ''
- Source: Codeunit5051.txt:202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True
    - FileName := Attachment.ConstDiskFileName (source line 201)
      - Upstream Attachment.ConstDiskFileName has no tracked assignment on this path
  - Incoming path 2: IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True
    - FileName := Attachment.ConstDiskFileName (source line 201)
      - Upstream Attachment.ConstDiskFileName has no tracked assignment on this path
  - Incoming path 3: IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True
    - FileName := Attachment.ConstDiskFileName (source line 201)
      - Upstream Attachment.ConstDiskFileName has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SegLine."Line No." = 0
- Source: Codeunit5051.txt:208
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Line No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True
    - Unresolved incoming values: SegLine."Line No."
  - Incoming path 2: IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True
    - Unresolved incoming values: SegLine."Line No."
  - Incoming path 3: IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True
    - Unresolved incoming values: SegLine."Line No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InteractLogEntry.FINDLAST
- Source: Codeunit5051.txt:211
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True -> IF (SegLine."Line No." = 0) = True
    - Unresolved incoming values: InteractLogEntry.FINDLAST
  - Incoming path 2: IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True -> IF (SegLine."Line No." = 0) = True
    - Unresolved incoming values: InteractLogEntry.FINDLAST
  - Incoming path 3: IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True -> IF (SegLine."Line No." = 0) = True
    - Unresolved incoming values: InteractLogEntry.FINDLAST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InterLogEntryCommentLineTmp.FINDSET
- Source: Codeunit5051.txt:230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: InterLogEntryCommentLineTmp.FINDSET
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: InterLogEntryCommentLineTmp.FINDSET
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: InterLogEntryCommentLineTmp.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Deliver AND (SegLine."Correspondence Type" <> 0) AND (NOT Postponed)
- Source: Codeunit5051.txt:238
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Correspondence Type [Field 6, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (InterLogEntryCommentLineTmp.FINDSET) = True -> CASE 
    - Unresolved incoming values: Deliver, SegLine."Correspondence Type", Postponed
  - Incoming path 2: CASE  -> CASE  -> IF (InterLogEntryCommentLineTmp.FINDSET) = True -> CASE 
    - Unresolved incoming values: Deliver, SegLine."Correspondence Type", Postponed
  - Incoming path 3: CASE  -> CASE  -> IF (InterLogEntryCommentLineTmp.FINDSET) = True -> CASE 
    - Unresolved incoming values: Deliver, SegLine."Correspondence Type", Postponed
  - 93 additional incoming paths omitted.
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

### Table 4.Initialize

IF condition: CurrencyCode <> ''
- Source: Table4.txt:409
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 4.VATRoundingDirection

CASE condition: "VAT Rounding Type"
- Source: Table4.txt:351
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 365.GeneratePostCodeCity

CASE condition: Country."Address Format"
- Source: Codeunit365.txt:143
- Table field references:
  - Country -> Table 9 (Country/Region).Address Format [Field 8, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode <> ''
- Source: Codeunit365.txt:146
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"Post Code+City")
    - Unresolved incoming values: PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (County <> '') AND (PostCode <> '')
- Source: Codeunit365.txt:154
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+County+Post Code")
    - Unresolved incoming values: County, PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode = ''
- Source: Codeunit365.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+County+Post Code") -> IF ((County <> '') AND (PostCode <> '')) = False
    - Unresolved incoming values: PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (County = '') AND (PostCode <> '')
- Source: Codeunit365.txt:163
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+County+Post Code") -> IF ((County <> '') AND (PostCode <> '')) = False -> IF (PostCode = '') = False
    - Unresolved incoming values: County, PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode <> ''
- Source: Codeunit365.txt:168
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+Post Code")
    - Unresolved incoming values: PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode <> ''
- Source: Codeunit365.txt:176
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"Blank Line+Post Code+City")
    - Unresolved incoming values: PostCode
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

### Codeunit 5051.CopyFieldsToCampaignEntry

IF condition: SegLine."Segment No." <> ''
- Source: Codeunit5051.txt:466
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Segment No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SegLine."Segment No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CampaignEntry.Description = ''
- Source: Codeunit5051.txt:472
- Table field references:
  - CampaignEntry -> Table 5072 (Campaign Entry).Description [Field 3, Text50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SegLine."Segment No." <> '') = False
    - CampaignEntry.Description := COPYSTR(FindInteractTmplSetupCaption(SegLine."Document Type"),1,MAXSTRLEN(CampaignEntry.Description)) (source line 470)
      - Upstream SegLine."Document Type" has no tracked assignment on this path
      - Depends on CampaignEntry.Description assigned COPYSTR(FindInteractTmplSetupCaption(SegLine."Document Type"),1,MAXSTRLEN(CampaignEntry.Description)) at line 470
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5051.TestFields

IF condition: "Document Type" = "Document Type"::" "
- Source: Codeunit5051.txt:395
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Campaign No." <> ''
- Source: Codeunit5051.txt:401
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::" ") = True
  - Incoming path 2: IF ("Document Type" = "Document Type"::" ") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Correspondence Type"
- Source: Codeunit5051.txt:403
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Contact Alt. Address Code" <> ''
- Source: Codeunit5051.txt:405
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::" ") = False -> IF ("Campaign No." <> '') = False -> CASE "Correspondence Type" IN ("Correspondence Type"::"E-Mail")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContAltAddr."E-Mail" = ''
- Source: Codeunit5051.txt:407
- Table field references:
  - ContAltAddr -> Table 5051 (Contact Alt. Address).E-Mail [Field 17, Text80]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::" ") = False -> IF ("Campaign No." <> '') = False -> CASE "Correspondence Type" IN ("Correspondence Type"::"E-Mail") -> IF ("Contact Alt. Address Code" <> '') = True
    - Unresolved incoming values: ContAltAddr."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Contact Alt. Address Code" <> ''
- Source: Codeunit5051.txt:412
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::" ") = False -> IF ("Campaign No." <> '') = False -> CASE "Correspondence Type" IN ("Correspondence Type"::Fax)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContAltAddr."Fax No." = ''
- Source: Codeunit5051.txt:414
- Table field references:
  - ContAltAddr -> Table 5051 (Contact Alt. Address).Fax No. [Field 19, Text30]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::" ") = False -> IF ("Campaign No." <> '') = False -> CASE "Correspondence Type" IN ("Correspondence Type"::Fax) -> IF ("Contact Alt. Address Code" <> '') = True
    - Unresolved incoming values: ContAltAddr."Fax No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5052.Send

IF condition: DeliverySorter.FIND('-')
- Source: Codeunit5052.txt:70
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Attachment.GET(DeliverySorter."Attachment No.")
- Source: Codeunit5052.txt:74
- Table field references:
  - DeliverySorter -> Table 5074 (Delivery Sorter).Attachment No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True
    - Unresolved incoming values: DeliverySorter."Attachment No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WordManagement.IsWordDocumentExtension(Attachment."File Extension")
- Source: Codeunit5052.txt:77
- Table field references:
  - Attachment -> Table 5062 (Attachment).File Extension [Field 5, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True
    - Unresolved incoming values: Attachment."File Extension"
  - Incoming path 2: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = False
    - Unresolved incoming values: Attachment."File Extension"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorterWord.FINDFIRST
- Source: Codeunit5052.txt:91
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True
    - Unresolved incoming values: TempDeliverySorterWord.FINDFIRST
  - Incoming path 2: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = False -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True
    - Unresolved incoming values: TempDeliverySorterWord.FINDFIRST
  - Incoming path 3: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = False
    - Unresolved incoming values: TempDeliverySorterWord.FINDFIRST
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorterOther.FIND('-')
- Source: Codeunit5052.txt:95
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True
  - Incoming path 2: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = False -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True
  - Incoming path 3: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = False -> IF (TempDeliverySorterWord.FINDFIRST) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail"
- Source: Codeunit5052.txt:101
- Table field references:
  - TempDeliverySorterOther -> Table 5074 (Delivery Sorter).Correspondence Type [Field 3, Option]
- Option member: Correspondence Type::E-Mail - resolved; allowed values: [, Hard Copy, E-Mail, Fax]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True
    - Unresolved incoming values: TempDeliverySorterOther."Correspondence Type"
  - Incoming path 2: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = False -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True
    - Unresolved incoming values: TempDeliverySorterOther."Correspondence Type"
  - Incoming path 3: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = False -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True
    - Unresolved incoming values: TempDeliverySorterOther."Correspondence Type"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Mail.NewMessage(InteractionEMail(InteractLogEntry),'','',TempDeliverySorterOther.Subject,'',AttachmentFileFullName,FALSE)
- Source: Codeunit5052.txt:116
- Table field references:
  - TempDeliverySorterOther -> Table 5074 (Delivery Sorter).Subject [Field 4, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True -> IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-M…) = True
    - Unresolved incoming values: InteractLogEntry, TempDeliverySorterOther.Subject, AttachmentFileFullName
  - Incoming path 2: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = False -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True -> IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-M…) = True
    - Unresolved incoming values: InteractLogEntry, TempDeliverySorterOther.Subject, AttachmentFileFullName
  - Incoming path 3: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = False -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True -> IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-M…) = True
    - Unresolved incoming values: InteractLogEntry, TempDeliverySorterOther.Subject, AttachmentFileFullName
  - 7 additional incoming paths omitted.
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

### Table 5062.ExportAttachmentToServerFile

IF condition: RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File"
- Source: Table5062.txt:225
- Table field references:
  - RMSetup -> Table 5079 (Marketing Setup).Attachment Storage Type [Field 35, Option]
- Option member: Attachment Storage Type::Disk File - resolved; allowed values: Embedded, Disk File
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RMSetup."Attachment Storage Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Storage Type"
- Source: Table5062.txt:228
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Attachment.HASVALUE
- Source: Table5062.txt:231
- Table field references:
  - Attachment.HASVALUE: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") = False -> CASE "Storage Type" IN ("Storage Type"::Embedded)
    - Unresolved incoming values: Attachment.HASVALUE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExportToFile = ''
- Source: Table5062.txt:233
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") = False -> CASE "Storage Type" IN ("Storage Type"::Embedded) -> IF (Attachment.HASVALUE) = True
    - Unresolved incoming values: ExportToFile
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExportToFile = ''
- Source: Table5062.txt:242
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") = False -> CASE "Storage Type" IN ("Storage Type"::"Disk File")
    - Unresolved incoming values: ExportToFile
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

### Codeunit 419.BLOBExportToServerFile

IF condition: FILE.EXISTS(FilePath)
- Source: Codeunit419.txt:490
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.ClientTempFileName

IF condition: ERASE(ClientFileName)
- Source: Codeunit419.txt:134
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ClientFileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.CreateClientTempSubDirectory

IF condition: ERASE(ServerFileName)
- Source: Codeunit419.txt:149
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServerFileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.DeleteClientDirectory

IF condition: ClientDirectoryExists(DirectoryPath)
- Source: Codeunit419.txt:317
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectoryPath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.MoveFile

IF condition: NOT ClientFileHelper.Exists(SourceFileName)
- Source: Codeunit419.txt:358
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceFileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UPPERCASE(SourceFileName) = UPPERCASE(TargetFileName)
- Source: Codeunit419.txt:361
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ClientFileHelper.Exists(SourceFileName)) = True
    - Unresolved incoming values: SourceFileName, TargetFileName
  - Incoming path 2: IF (NOT ClientFileHelper.Exists(SourceFileName)) = False
    - Unresolved incoming values: SourceFileName, TargetFileName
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

### Codeunit 5051.FindInteractTmplSetupCaption

CASE condition: DocumentType
- Source: Codeunit5051.txt:483
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5052.InteractionEMail

IF condition: InteractLogEntry."Contact Alt. Address Code" = ''
- Source: Codeunit5052.txt:186
- Table field references:
  - InteractLogEntry -> Table 5065 (Interaction Log Entry).Contact Alt. Address Code [Field 28, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InteractLogEntry."Contact Alt. Address Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContAltAddr."E-Mail" <> ''
- Source: Codeunit5052.txt:191
- Table field references:
  - ContAltAddr -> Table 5051 (Contact Alt. Address).E-Mail [Field 17, Text80]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractLogEntry."Contact Alt. Address Code" = '') = True
    - Unresolved incoming values: ContAltAddr."E-Mail"
  - Incoming path 2: IF (InteractLogEntry."Contact Alt. Address Code" = '') = False
    - Unresolved incoming values: ContAltAddr."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.IsWordDocumentExtension

IF condition: (UPPERCASE(FileExtension) <> 'DOC') AND          (UPPERCASE(FileExtension) <> 'DOCX') AND          (UPPERCASE(FileExtension) <> '.DOC') AND          (UPPERCASE(FileExtension) <> '.DOCX')
- Source: Codeunit5054.txt:944
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FileExtension
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.Merge

IF condition: WordApplication.Documents.Count > 0
- Source: Codeunit5054.txt:155
- Table field references:
  - WordApplication.Documents: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WordApplication.Documents
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR             (TempDeliverySorter."Correspondence Type" <> LastCorrType) OR             (TempDeliverySorter.Subject <> LastSubject) OR             (…
- Source: Codeunit5054.txt:166
- Table field references:
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Attachment No. [Field 2, Integer]
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Correspondence Type [Field 3, Option]
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Subject [Field 4, Text50]
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Send Word Docs. as Attmt. [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WordApplication.Documents.Count > 0) = True
    - Unresolved incoming values: FirstRecord, TempDeliverySorter."Attachment No.", LastAttachmentNo, TempDeliverySorter."Correspondence Type", LastCorrType, TempDeliverySorter.Subject, LastSubject, TempDeliverySorter."Send Word Docs. as Attmt." (+1 more)
  - Incoming path 2: IF (WordApplication.Documents.Count > 0) = False
    - Unresolved incoming values: FirstRecord, TempDeliverySorter."Attachment No.", LastAttachmentNo, TempDeliverySorter."Correspondence Type", LastCorrType, TempDeliverySorter.Subject, LastSubject, TempDeliverySorter."Send Word Docs. as Attmt." (+1 more)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorter."Attachment No." <> LastAttachmentNo
- Source: Codeunit5054.txt:174
- Table field references:
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Attachment No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True
    - Unresolved incoming values: TempDeliverySorter."Attachment No.", LastAttachmentNo
  - Incoming path 2: IF (WordApplication.Documents.Count > 0) = False -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True
    - Unresolved incoming values: TempDeliverySorter."Attachment No.", LastAttachmentNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorter2.FIND('-')
- Source: Codeunit5054.txt:188
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True
  - Incoming path 2: IF (WordApplication.Documents.Count > 0) = False -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True
  - Incoming path 3: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WordHided
- Source: Codeunit5054.txt:193
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True -> IF (TempDeliverySorter2.FIND('-')) = True
    - Unresolved incoming values: WordHided
  - Incoming path 2: IF (WordApplication.Documents.Count > 0) = False -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True -> IF (TempDeliverySorter2.FIND('-')) = True
    - Unresolved incoming values: WordHided
  - Incoming path 3: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = False -> IF (TempDeliverySorter2.FIND('-')) = True
    - Unresolved incoming values: WordHided
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WordApplication.BackgroundPrintingStatus <> 0
- Source: Codeunit5054.txt:197
- Table field references:
  - WordApplication.BackgroundPrintingStatus: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True -> IF (TempDeliverySorter2.FIND('-')) = True -> IF (WordHided) = False
    - Unresolved incoming values: WordApplication.BackgroundPrintingStatus
  - Incoming path 2: IF (WordApplication.Documents.Count > 0) = False -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True -> IF (TempDeliverySorter2.FIND('-')) = True -> IF (WordHided) = False
    - Unresolved incoming values: WordApplication.BackgroundPrintingStatus
  - Incoming path 3: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = False -> IF (TempDeliverySorter2.FIND('-')) = True -> IF (WordHided) = False
    - Unresolved incoming values: WordApplication.BackgroundPrintingStatus
  - 9 additional incoming paths omitted.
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

### Table 23.CheckBlockedVendOnDocs

IF condition: Vend2.Blocked = Vend2.Blocked::All
- Source: Table23.txt:1076
- Table field references:
  - Vend2 -> Table 23 (Vendor).Blocked [Field 39, Option]
- Option member: Blocked::All - unverified; allowed values: [, Payment, All]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Vend2.Blocked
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

### Table 330.VATExchangeAmtFCYToLCY

IF condition: CurrencyCode = ''
- Source: Table330.txt:581
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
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

### Table 5062.ExportAttachmentToClientFile

IF condition: RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File"
- Source: Table5062.txt:152
- Table field references:
  - RMSetup -> Table 5079 (Marketing Setup).Attachment Storage Type [Field 35, Option]
- Option member: Attachment Storage Type::Disk File - resolved; allowed values: Embedded, Disk File
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RMSetup."Attachment Storage Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExportToFile = ''
- Source: Table5062.txt:159
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") = True
    - Unresolved incoming values: ExportToFile
  - Incoming path 2: IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") = False
    - Unresolved incoming values: ExportToFile
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.Code

IF condition: CheckLine
- Source: Codeunit12.txt:129
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CheckLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OverrideDimErr
- Source: Codeunit12.txt:130
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True
    - Unresolved incoming values: OverrideDimErr
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bill-to/Pay-to No." = ''
- Source: Codeunit12.txt:137
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = False
  - Incoming path 3: IF (CheckLine) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit12.txt:138
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Date" = 0D
- Source: Codeunit12.txt:144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor])
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor])
  - Incoming path 3: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Due Date" = 0D
- Source: Codeunit12.txt:146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True
  - Incoming path 3: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextEntryNo = 0
- Source: Codeunit12.txt:153
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - Incoming path 2: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - Incoming path 3: IF (CheckLine) = True -> IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True
    - Unresolved incoming values: NextEntryNo
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account No." <> ''
- Source: Codeunit12.txt:158
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - Incoming path 2: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - Incoming path 3: IF (OverrideDimErr) = True -> IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Account No." <> '') AND              (NOT "System-Created Entry") AND              ("Account Type" IN               ["Account Type"::Customer,                "Account Type"::Vendor,                "Account Type"::"Fixed Asset"])
- Source: Codeunit12.txt:159
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Account Type" IN ["Account Type"::Customer,"Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - Incoming path 2: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE IN ("Bal. Account Type" IN ["Bal. Account Type"::Customer,"Bal. Account Type"::Vendor]) -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - Incoming path 3: IF ("Bill-to/Pay-to No." = '') = True -> CASE TRUE unmatched -> IF ("Document Date" = 0D) = True -> IF ("Due Date" = 0D) = True -> IF (NextEntryNo = 0) = True -> IF ("Account No." <> '') = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." <> ''
- Source: Codeunit12.txt:170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CheckLine) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: Codeunit396.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: Codeunit396.txt:244
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: Codeunit396.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:250
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.ISEMPTY
- Source: Codeunit396.txt:253
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")
- Source: Codeunit396.txt:264
- Table field references:
  - NoSeries -> Table 308 (No. Series).Date Order [Field 5, Boolean]
  - NoSeriesLine -> Table 309 (No. Series Line).Last Date Used [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Last No. Used" = ''
- Source: Codeunit396.txt:272
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 2: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 3: IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')
- Source: Codeunit396.txt:273
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Starting No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Increment-by No." <= 1
- Source: Codeunit396.txt:278
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Increment-by No. [Field 7, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")
- Source: Codeunit396.txt:282
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND          (NoSeriesCode <> WarningNoSeriesCode) AND          (TryNoSeriesCode = …
- Source: Codeunit396.txt:291
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Warning No. [Field 6, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - 63 additional incoming paths omitted.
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

### Codeunit 419.CreateClientDirectory

IF condition: NOT ClientDirectoryExists(DirectoryPath)
- Source: Codeunit419.txt:311
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectoryPath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.CreateFileNameWithExtension

IF condition: Extension <> ''
- Source: Codeunit419.txt:690
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Extension
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Extension[1] <> '.'
- Source: Codeunit419.txt:691
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Extension <> '') = True
    - Unresolved incoming values: Extension
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.DeleteClientFile

IF condition: NOT ClientFileHelper.Exists(FilePath)
- Source: Codeunit419.txt:287
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.DeleteServerFile

IF condition: NOT EXISTS(FilePath)
- Source: Codeunit419.txt:383
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.GetDirectoryName

IF condition: FileName = ''
- Source: Codeunit419.txt:429
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.ValidateClientPath

IF condition: FilePath = ''
- Source: Codeunit419.txt:676
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirectoryHelper.Exists(FilePath)
- Source: Codeunit419.txt:678
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FilePath = '') = True
    - Unresolved incoming values: FilePath
  - Incoming path 2: IF (FilePath = '') = False
    - Unresolved incoming values: FilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(CreatePathQst,TRUE,FilePath)
- Source: Codeunit419.txt:681
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FilePath = '') = True -> IF (DirectoryHelper.Exists(FilePath)) = True
    - Unresolved incoming values: CreatePathQst, FilePath
  - Incoming path 2: IF (FilePath = '') = False -> IF (DirectoryHelper.Exists(FilePath)) = True
    - Unresolved incoming values: CreatePathQst, FilePath
  - Incoming path 3: IF (FilePath = '') = True -> IF (DirectoryHelper.Exists(FilePath)) = False
    - Unresolved incoming values: CreatePathQst, FilePath
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.CalcPrepmtAmtInvLCYInLines

IF condition: DocumentType = DocumentType::"Credit Memo"
- Source: Codeunit444.txt:508
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPrepmtInvLineBuf.FINDSET
- Source: Codeunit444.txt:519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::"Credit Memo") = True
    - Unresolved incoming values: TempPrepmtInvLineBuf.FINDSET
  - Incoming path 2: IF (DocumentType = DocumentType::"Credit Memo") = False
    - Unresolved incoming values: TempPrepmtInvLineBuf.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::"Credit Memo"
- Source: Codeunit444.txt:526
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::"Credit Memo") = True -> IF (TempPrepmtInvLineBuf.FINDSET) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (DocumentType = DocumentType::"Credit Memo") = False -> IF (TempPrepmtInvLineBuf.FINDSET) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 3: IF (DocumentType = DocumentType::"Credit Memo") = True -> IF (TempPrepmtInvLineBuf.FINDSET) = False
    - Unresolved incoming values: DocumentType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.CheckDimComb

IF condition: PurchLine."Line No." = 0
- Source: Codeunit444.txt:1227
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")
- Source: Codeunit444.txt:1228
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." = 0) = True
    - Unresolved incoming values: PurchHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Line No." <> 0
- Source: Codeunit444.txt:1230
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")) = True
    - Unresolved incoming values: PurchLine."Line No."
  - Incoming path 2: IF (PurchLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")) = False
    - Unresolved incoming values: PurchLine."Line No."
  - Incoming path 3: IF (PurchLine."Line No." = 0) = False
    - Unresolved incoming values: PurchLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb(PurchLine."Dimension Set ID")
- Source: Codeunit444.txt:1231
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")) = True -> IF (PurchLine."Line No." <> 0) = True
    - Unresolved incoming values: PurchLine."Dimension Set ID"
  - Incoming path 2: IF (PurchLine."Line No." = 0) = True -> IF (NOT DimMgt.CheckDimIDComb(PurchHeader."Dimension Set ID")) = False -> IF (PurchLine."Line No." <> 0) = True
    - Unresolved incoming values: PurchLine."Dimension Set ID"
  - Incoming path 3: IF (PurchLine."Line No." = 0) = False -> IF (PurchLine."Line No." <> 0) = True
    - Unresolved incoming values: PurchLine."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.CheckDimValuePosting

IF condition: PurchLine."Line No." = 0
- Source: Codeunit444.txt:1241
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchHeader."Dimension Set ID")
- Source: Codeunit444.txt:1252
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." = 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, PurchHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,PurchLine."Dimension Set ID")
- Source: Codeunit444.txt:1263
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." = 0) = False
    - Unresolved incoming values: TableIDArr, NumberArr, PurchLine."Dimension Set ID"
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

### Codeunit 444.InsertCorrInvLineBuffer

IF condition: PurchHeader."Currency Code" = ''
- Source: Codeunit444.txt:568
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.ExecuteMerge

IF condition: TempDeliverySorter.FIND('-')
- Source: Codeunit5054.txt:236
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DocumentContainMergefields(Attachment)
- Source: Codeunit5054.txt:243
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True
    - Unresolved incoming values: Attachment
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False
    - Unresolved incoming values: Attachment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsWordDocumentExtension(Attachment."File Extension")
- Source: Codeunit5054.txt:258
- Table field references:
  - Attachment -> Table 5062 (Attachment).File Extension [Field 5, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = True
    - Unresolved incoming values: Attachment."File Extension"
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False -> IF (NOT DocumentContainMergefields(Attachment)) = True
    - Unresolved incoming values: Attachment."File Extension"
  - Incoming path 3: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = False
    - Unresolved incoming values: Attachment."File Extension"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Attachment.ExportAttachmentToClientFile(MainFileName)
- Source: Codeunit5054.txt:261
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True
    - Unresolved incoming values: MainFileName
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True
    - Unresolved incoming values: MainFileName
  - Incoming path 3: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = False -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True
    - Unresolved incoming values: MainFileName
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Attachment."Merge Source".HASVALUE
- Source: Codeunit5054.txt:266
- Table field references:
  - Attachment -> Table 5062 (Attachment).Merge Source [Field 13, BLOB]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - Incoming path 3: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = False -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TempDeliverySorter."Correspondence Type"
- Source: Codeunit5054.txt:283
- Table field references:
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Correspondence Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(WordInlineShape)
- Source: Codeunit5054.txt:309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True
    - Unresolved incoming values: WordInlineShape
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True
    - Unresolved incoming values: WordInlineShape
  - Incoming path 3: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = False -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True
    - Unresolved incoming values: WordInlineShape
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(WordOLEFormat)
- Source: Codeunit5054.txt:312
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True
    - WordOLEFormat := WordInlineShape.OLEFormat (source line 311)
      - Upstream WordInlineShape.OLEFormat has no tracked assignment on this path
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True
    - WordOLEFormat := WordInlineShape.OLEFormat (source line 311)
      - Upstream WordInlineShape.OLEFormat has no tracked assignment on this path
  - Incoming path 3: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = False -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True
    - WordOLEFormat := WordInlineShape.OLEFormat (source line 311)
      - Upstream WordInlineShape.OLEFormat has no tracked assignment on this path
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(WordLinkFormat)
- Source: Codeunit5054.txt:314
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True -> IF (NOT ISNULL(WordOLEFormat)) = True
    - WordLinkFormat := WordInlineShape.LinkFormat (source line 310)
      - Upstream WordInlineShape.LinkFormat has no tracked assignment on this path
  - Incoming path 2: IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True -> IF (NOT ISNULL(WordOLEFormat)) = True
    - WordLinkFormat := WordInlineShape.LinkFormat (source line 310)
      - Upstream WordInlineShape.LinkFormat has no tracked assignment on this path
  - Incoming path 3: IF (NOT DocumentContainMergefields(Attachment)) = False -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True -> IF (NOT ISNULL(WordOLEFormat)) = True
    - WordLinkFormat := WordInlineShape.LinkFormat (source line 310)
      - Upstream WordInlineShape.LinkFormat has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TempDeliverySorter."Correspondence Type"
- Source: Codeunit5054.txt:319
- Table field references:
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Correspondence Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorter.FIND('-')
- Source: Codeunit5054.txt:345
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE  -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Attachment."Merge Source".HASVALUE
- Source: Codeunit5054.txt:359
- Table field references:
  - Attachment -> Table 5062 (Attachment).Merge Source [Field 13, BLOB]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (TempDeliverySorter.FIND('-')) = True -> CASE 
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (TempDeliverySorter.FIND('-')) = True -> CASE 
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - Incoming path 3: CASE 
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(WordLinkFormat)
- Source: Codeunit5054.txt:364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TempDeliverySorter.FIND('-')) = True -> CASE  -> IF (NOT Attachment."Merge Source".HASVALUE) = True -> CASE 
    - Unresolved incoming values: WordLinkFormat
  - Incoming path 2: CASE 
    - Unresolved incoming values: WordLinkFormat
  - Incoming path 3: CASE  -> CASE  -> IF (TempDeliverySorter.FIND('-')) = True -> CASE  -> IF (NOT Attachment."Merge Source".HASVALUE) = True -> CASE 
    - Unresolved incoming values: WordLinkFormat
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(WordOLEFormat)
- Source: Codeunit5054.txt:366
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: WordOLEFormat
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = True -> CASE  -> IF (NOT Attachment."Merge Source".HASVALUE) = True -> CASE  -> IF (NOT ISNULL(WordLinkFormat)) = True -> CASE 
    - Unresolved incoming values: WordOLEFormat
  - Incoming path 3: CASE 
    - Unresolved incoming values: WordOLEFormat
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.ImportMergeSourceFile

IF condition: NOT Attachment."Merge Source".HASVALUE
- Source: Codeunit5054.txt:823
- Table field references:
  - Attachment -> Table 5062 (Attachment).Merge Source [Field 13, BLOB]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DocumentContainMergefields(Attachment)
- Source: Codeunit5054.txt:824
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Attachment."Merge Source".HASVALUE) = True
    - Unresolved incoming values: Attachment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 23.VendBlockedErrorMessage

IF condition: Transaction
- Source: Table23.txt:1116
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.CalcPrepaymentToDeduct

IF condition: ("Qty. to Invoice" <> 0) AND ("Prepmt. Amt. Inv." <> 0)
- Source: Table39.txt:4501
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepayment %" = 100) AND NOT IsFinalInvoice
- Source: Table39.txt:4503
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Qty. to Invoice" <> 0) AND ("Prepmt. Amt. Inv." <> 0)) = True
    - Unresolved incoming values: IsFinalInvoice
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

### Table 461.AdjustVATBase

IF condition: Amount <> "Amount Incl. VAT"
- Source: Table461.txt:168
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 11.RunCheck

IF condition: NOT GenJnlTemplateFound
- Source: Codeunit11.txt:62
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GenJnlTemplateFound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.GET("Journal Template Name")
- Source: Codeunit11.txt:63
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Date" <> NORMALDATE("Posting Date")
- Source: Codeunit11.txt:68
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Account Type"::"G/L Account")
- Source: Codeunit11.txt:69
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DateNotAllowed("Posting Date")
- Source: Codeunit11.txt:78
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Date" <> 0D
- Source: Codeunit11.txt:81
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type"::"G/L Account") OR               ("Bal. Account Type" <> "Bal. Account Type"::"G/L Account"))
- Source: Codeunit11.txt:82
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - Incoming path 2: IF (NOT GenJnlTemplateFound) = True -> IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,              "Account Type"::"Fixed Asset",              "Account Type"::"IC Partner"]) AND            ("Bal. Account Type" IN             ["Bal…
- Source: Codeunit11.txt:90
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GenJnlTemplate.GET("Journal Template Name")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True
  - Incoming path 2: IF (GenJnlTemplate.GET("Journal Template Name")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True
  - Incoming path 3: IF (NOT GenJnlTemplateFound) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." = ''
- Source: Codeunit11.txt:105
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True -> IF (("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,     …) = True
  - Incoming path 2: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True -> IF (("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,     …) = True
  - Incoming path 3: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (("Account Type" <> "Account Type"::"G/L Account") OR              ("Bal. Account Type" <> "Bal. Acc…) = True -> IF (DateNotAllowed("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF (("Document Date" <> NORMALDATE("Document Date")) AND              (("Account Type" <> "Account Type…) = True -> IF (("Account Type" IN             ["Account Type"::Customer,              "Account Type"::Vendor,     …) = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account No." <> '') AND            NOT "System-Created Entry" AND            NOT "Allow Zero-Amount Posting" AND            ("Account Type" <> "Account Type"::"Fixed Asset")
- Source: Codeunit11.txt:108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GenJnlTemplateFound) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Amount * "Amount (LCY)" < 0
- Source: Codeunit11.txt:115
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Amount
  - Incoming path 2: CASE 
    - Unresolved incoming values: Amount
  - Incoming path 3: CASE  -> IF (("Account No." <> '') AND            NOT "System-Created Entry" AND            NOT "Allow Zero-Amou…) = True -> CASE 
    - Unresolved incoming values: Amount
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Account Type" = "Account Type"::"G/L Account") AND            ("Bal. Account Type" = "Bal. Account Type"::"G/L Account")
- Source: Codeunit11.txt:118
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Amount * "Amount (LCY)" < 0) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Recurring Method" IN             ["Recurring Method"::"B  Balance","Recurring Method"::"RB Reversing Balance"]) AND            ("Currency Code" <> '')
- Source: Codeunit11.txt:123
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> IF (("Account Type" = "Account Type"::"G/L Account") AND            ("Bal. Account Type" = "Bal. Accoun…) = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account No." <> ''
- Source: Codeunit11.txt:131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Recurring Method" IN             ["Recurring Method"::"B  Balance","Recurring Method"::"RB Revers…) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Account Type"
- Source: Codeunit11.txt:132
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT Bus. Posting Group" <> '') OR ("VAT Prod. Posting Group" <> '')
- Source: Codeunit11.txt:135
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")
- Source: Codeunit11.txt:139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Amount" + "VAT Base Amount" <> Amount
- Source: Codeunit11.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True
    - Unresolved incoming values: Amount
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Codeunit11.txt:146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "VAT Amount (LCY)" + "VAT Base Amount (LCY)" <> "Amount (LCY)"
- Source: Codeunit11.txt:147
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = False -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"G/L Account") -> IF (("Gen. Bus. Posting Group" <> '') OR ("Gen. Prod. Posting Group" <> '') OR                    ("VAT…) = True -> IF (("Gen. Posting Type" <> "Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Post…) = True -> IF ("VAT Amount" + "VAT Base Amount" <> Amount) = False -> IF ("Currency Code" <> '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "Bal. Gen. Posting Type"::Purchase)) OR                    (("Account Type" = "Account Type"::Vendor) AND                     ("Bal. Gen. Post…
- Source: Codeunit11.txt:161
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)
- Source: Codeunit11.txt:172
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True
    - Unresolved incoming values: Amount
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Account Type" = "Account Type"::Customer
- Source: Codeunit11.txt:176
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Cust.GET("Account No.")
- Source: Codeunit11.txt:177
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = True
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False -> IF ("Account Type" = "Account Type"::Customer) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Cust."IC Partner Code" <> '') AND (GenJnlTemplate.Type = GenJnlTemplate.Type::Intercompany) AND                        ICPartner.GET(Cust."IC Partner Code")
- Source: Codeunit11.txt:179
- Table field references:
  - Cust -> Table 18 (Customer).IC Partner Code [Field 119, Code20]
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Type [Field 9, Option]
- Option member: Type::Intercompany - resolved; allowed values: General, Sales, Purchases, Cash Receipts, Payments, Assets, Intercompany, Jobs
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = True -> IF (Cust.GET("Account No.")) = True
    - Unresolved incoming values: Cust."IC Partner Code", GenJnlTemplate.Type
  - Incoming path 2: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = True -> IF (Cust.GET("Account No.")) = True
    - Unresolved incoming values: Cust."IC Partner Code", GenJnlTemplate.Type
  - Incoming path 3: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False -> IF ("Account Type" = "Account Type"::Customer) = True -> IF (Cust.GET("Account No.")) = True
    - Unresolved incoming values: Cust."IC Partner Code", GenJnlTemplate.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor.GET("Account No.")
- Source: Codeunit11.txt:185
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = False
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = False
  - Incoming path 3: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False -> IF ("Account Type" = "Account Type"::Customer) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Vendor."IC Partner Code" <> '') AND (GenJnlTemplate.Type = GenJnlTemplate.Type::Intercompany) AND                        ICPartner.GET(Vendor."IC Partner Code")
- Source: Codeunit11.txt:187
- Table field references:
  - Vendor -> Table 23 (Vendor).IC Partner Code [Field 119, Code20]
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Type [Field 9, Option]
- Option member: Type::Intercompany - resolved; allowed values: General, Sales, Purchases, Cash Receipts, Payments, Assets, Intercompany, Jobs
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = False -> IF (Vendor.GET("Account No.")) = True
    - Unresolved incoming values: Vendor."IC Partner Code", GenJnlTemplate.Type
  - Incoming path 2: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = False -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = True -> IF ("Account Type" = "Account Type"::Customer) = False -> IF (Vendor.GET("Account No.")) = True
    - Unresolved incoming values: Vendor."IC Partner Code", GenJnlTemplate.Type
  - Incoming path 3: IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::Customer,"Account Type"::Vendor) -> IF ((("Account Type" = "Account Type"::Customer) AND                     ("Bal. Gen. Posting Type" = "B…) = True -> IF (NOT "System-Created Entry" AND (Amount * "Sales/Purch. (LCY)" < 0)) = False -> IF ("Account Type" = "Account Type"::Customer) = False -> IF (Vendor.GET("Account No.")) = True
    - Unresolved incoming values: Vendor."IC Partner Code", GenJnlTemplate.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Amount < 0) AND ("Bank Payment Type" = "Bank Payment Type"::"Computer Check")
- Source: Codeunit11.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"Bank Account")
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Journal Template Name" <> ''
- Source: Codeunit11.txt:209
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"IC Partner")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GenJnlTemplate.Type <> GenJnlTemplate.Type::Intercompany
- Source: Codeunit11.txt:210
- Table field references:
  - GenJnlTemplate -> Table 80 (Gen. Journal Template).Type [Field 9, Option]
- Option member: Type::Intercompany - resolved; allowed values: General, Sales, Purchases, Cash Receipts, Payments, Assets, Intercompany, Jobs
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = True -> CASE "Account Type" IN ("Account Type"::"IC Partner") -> IF ("Journal Template Name" <> '') = True
    - Unresolved incoming values: GenJnlTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. Account No." <> ''
- Source: Codeunit11.txt:215
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 114 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Bal. Account Type"
- Source: Codeunit11.txt:216
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR                    ("Bal. VAT Bus. Posting Group" <> '') OR ("Bal. VAT Prod. Posting Group" <> '')
- Source: Codeunit11.txt:219
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" = "VAT Posting"::"Automatic VAT Entry")
- Source: Codeunit11.txt:223
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount
- Source: Codeunit11.txt:226
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True
    - Unresolved incoming values: Amount
  - Incoming path 2: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Currency Code" <> ''
- Source: Codeunit11.txt:230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True
  - Incoming path 2: CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True
  - Incoming path 3: CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bal. VAT Amount (LCY)" + "Bal. VAT Base Amount (LCY)" <> -"Amount (LCY)"
- Source: Codeunit11.txt:231
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 2: IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = False -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = True -> IF ("Currency Code" <> '') = True
  - Incoming path 3: IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::"G/L Account") -> IF (("Bal. Gen. Bus. Posting Group" <> '') OR ("Bal. Gen. Prod. Posting Group" <> '') OR               …) = True -> IF (("Bal. Gen. Posting Type" <> "Bal. Gen. Posting Type"::" ") AND                    ("VAT Posting" =…) = True -> IF ("Bal. VAT Amount" + "Bal. VAT Base Amount" <> -Amount) = False -> IF ("Currency Code" <> '') = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type" = "Gen. Posting Type"::Purchase)) OR                    (("Bal. Account Type" = "Bal. Account Type"::Vendor) AND                     ("Gen.…
- Source: Codeunit11.txt:245
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" <> 0
- Source: Codeunit11.txt:256
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = True
  - Incoming path 2: CASE  -> IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Bal. Account Type" = "Bal. Account Type"::Customer) =                      ("Document Type" IN ["Document Type"::Payment,"Document Type"::"Credit Memo"])
- Source: Codeunit11.txt:257
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = True -> IF ("Document Type" <> 0) = True
  - Incoming path 2: IF ("Account No." <> '') = False -> CASE  -> IF ("Bal. Account No." <> '') = True -> CASE "Bal. Account Type" IN ("Bal. Account Type"::Customer,"Bal. Account Type"::Vendor) -> IF ((("Bal. Account Type" = "Bal. Account Type"::Customer) AND                     ("Gen. Posting Type"…) = False -> IF ("Document Type" <> 0) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

- 23 additional IF/CASE nodes omitted for report size.

### Codeunit 12.CaptureOrRefundCreditCardPmnt

CASE condition: "Document Type"
- Source: Codeunit12.txt:4479
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.CheckPostUnrealizedVAT

IF condition: CheckCurrentBalance AND (CurrentBalance = 0) OR NOT CheckCurrentBalance
- Source: Codeunit12.txt:1283
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CheckCurrentBalance, CurrentBalance
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.ExchangeAccounts

IF condition: ("Currency Code" <> '') AND NOT "System-Created Entry"
- Source: Codeunit12.txt:1337
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.FinishPosting

IF condition: TempGLEntryBuf.FINDSET
- Source: Codeunit12.txt:1239
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGLEntryBuf.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AddCurrencyCode = ''
- Source: Codeunit12.txt:1242
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempGLEntryBuf.FINDSET) = True
    - Unresolved incoming values: AddCurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLReg."To Entry No." = 0
- Source: Codeunit12.txt:1252
- Table field references:
  - GLReg -> Table 45 (G/L Register).To Entry No. [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = True
    - Unresolved incoming values: GLReg."To Entry No."
  - Incoming path 2: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = False
    - Unresolved incoming values: GLReg."To Entry No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostAccSetup.GET
- Source: Codeunit12.txt:1264
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = True -> IF (GLReg."To Entry No." = 0) = True
    - Unresolved incoming values: CostAccSetup.GET
  - Incoming path 2: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = False -> IF (GLReg."To Entry No." = 0) = True
    - Unresolved incoming values: CostAccSetup.GET
  - Incoming path 3: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = True -> IF (GLReg."To Entry No." = 0) = False
    - Unresolved incoming values: CostAccSetup.GET
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostAccSetup."Auto Transfer from G/L"
- Source: Codeunit12.txt:1265
- Table field references:
  - CostAccSetup -> Table 1108 (Cost Accounting Setup).Auto Transfer from G/L [Field 100, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = True -> IF (GLReg."To Entry No." = 0) = True -> IF (CostAccSetup.GET) = True
    - Unresolved incoming values: CostAccSetup."Auto Transfer from G/L"
  - Incoming path 2: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = False -> IF (GLReg."To Entry No." = 0) = True -> IF (CostAccSetup.GET) = True
    - Unresolved incoming values: CostAccSetup."Auto Transfer from G/L"
  - Incoming path 3: IF (TempGLEntryBuf.FINDSET) = True -> IF (AddCurrencyCode = '') = True -> IF (GLReg."To Entry No." = 0) = False -> IF (CostAccSetup.GET) = True
    - Unresolved incoming values: CostAccSetup."Auto Transfer from G/L"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.InitAmounts

IF condition: NOT "System-Created Entry"
- Source: Codeunit12.txt:212
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Additional-Currency Posting" = "Additional-Currency Posting"::None
- Source: Codeunit12.txt:219
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True
  - Incoming path 2: IF (NOT "System-Created Entry") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Amount <> ROUND(Amount,Currency."Amount Rounding Precision")
- Source: Codeunit12.txt:220
- Table field references:
  - Currency -> Table 4 (Currency).Amount Rounding Precision [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True
    - Unresolved incoming values: Amount, Currency."Amount Rounding Precision"
  - Incoming path 2: IF (NOT "System-Created Entry") = False -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True
    - Unresolved incoming values: Amount, Currency."Amount Rounding Precision"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Amount (LCY)" <> ROUND("Amount (LCY)")
- Source: Codeunit12.txt:224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "System-Created Entry") = True -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True -> IF (Amount <> ROUND(Amount,Currency."Amount Rounding Precision")) = True
  - Incoming path 2: IF (NOT "System-Created Entry") = False -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True -> IF (Amount <> ROUND(Amount,Currency."Amount Rounding Precision")) = True
  - Incoming path 3: IF (NOT "System-Created Entry") = True -> IF ("Additional-Currency Posting" = "Additional-Currency Posting"::None) = True -> IF (Amount <> ROUND(Amount,Currency."Amount Rounding Precision")) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 12.StartPosting

IF condition: GlobalGLEntry.FINDLAST
- Source: Codeunit12.txt:1165
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GlobalGLEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT GenJnlTemplate.GET("Journal Template Name")
- Source: Codeunit12.txt:1184
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalGLEntry.FINDLAST) = True
  - Incoming path 2: IF (GlobalGLEntry.FINDLAST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATEntry.FINDLAST
- Source: Codeunit12.txt:1188
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalGLEntry.FINDLAST) = True -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = True
    - Unresolved incoming values: VATEntry.FINDLAST
  - Incoming path 2: IF (GlobalGLEntry.FINDLAST) = False -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = True
    - Unresolved incoming values: VATEntry.FINDLAST
  - Incoming path 3: IF (GlobalGLEntry.FINDLAST) = True -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = False
    - Unresolved incoming values: VATEntry.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLReg.FINDLAST
- Source: Codeunit12.txt:1196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalGLEntry.FINDLAST) = True -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = True -> IF (VATEntry.FINDLAST) = True
    - Unresolved incoming values: GLReg.FINDLAST
  - Incoming path 2: IF (GlobalGLEntry.FINDLAST) = False -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = True -> IF (VATEntry.FINDLAST) = True
    - Unresolved incoming values: GLReg.FINDLAST
  - Incoming path 3: IF (GlobalGLEntry.FINDLAST) = True -> IF (NOT GenJnlTemplate.GET("Journal Template Name")) = False -> IF (VATEntry.FINDLAST) = True
    - Unresolved incoming values: GLReg.FINDLAST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.SetNoSeriesLineFilter

IF condition: StartDate = 0D
- Source: Codeunit396.txt:341
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: StartDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine.FINDLAST
- Source: Codeunit396.txt:347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StartDate = 0D) = True
    - Unresolved incoming values: NoSeriesLine.FINDLAST
  - Incoming path 2: IF (StartDate = 0D) = False
    - Unresolved incoming values: NoSeriesLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 397.AttachFile

IF condition: Filename <> ''
- Source: Codeunit397.txt:75
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Filename
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 397.Initialize

IF condition: ISNULL(OutlookMessageHelper)
- Source: Codeunit397.txt:181
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OutlookMessageHelper
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimIDComb

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValuePosting

IF condition: NOT CheckBlockedDimAndValues(DimSetID)
- Source: Codeunit408.txt:285
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FINDSET
- Source: Codeunit408.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False
    - Unresolved incoming values: DefaultDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DefaultDim."Value Posting"
- Source: Codeunit408.txt:300
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Value Posting [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')
- Source: Codeunit408.txt:303
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory")
    - Unresolved incoming values: DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:304
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Prohibit Dimension Value Code"<>''
- Source: Codeunit408.txt:322
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Prohibit Dimension Value Code [Field 50001, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:324
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: Codeunit408.txt:328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Dimension Value Code" <> ''
- Source: Codeunit408.txt:342
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code")
    - Unresolved incoming values: DefaultDim."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")
- Source: Codeunit408.txt:343
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True
    - Unresolved incoming values: DefaultDim."Dimension Value Code", DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:346
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True -> IF (NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSe…) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:365
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:366
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:385
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code")
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:386
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code") -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDimensionSet

IF condition: FINDSET
- Source: Codeunit408.txt:73
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetGLSetup

IF condition: NOT HasGotGLSetup
- Source: Codeunit408.txt:244
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotGLSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.TypeToTableID3

CASE condition: Type
- Source: Codeunit408.txt:689
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 444.GetCorrBalAccNo

IF condition: PurchHeader."Currency Code" = ''
- Source: Codeunit444.txt:603
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5052.InteractionFax

IF condition: InteractLogEntry."Contact Alt. Address Code" = ''
- Source: Codeunit5052.txt:203
- Table field references:
  - InteractLogEntry -> Table 5065 (Interaction Log Entry).Contact Alt. Address Code [Field 28, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InteractLogEntry."Contact Alt. Address Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContAltAddr."Fax No." <> ''
- Source: Codeunit5052.txt:208
- Table field references:
  - ContAltAddr -> Table 5051 (Contact Alt. Address).Fax No. [Field 19, Text30]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractLogEntry."Contact Alt. Address Code" = '') = True
    - Unresolved incoming values: ContAltAddr."Fax No."
  - Incoming path 2: IF (InteractLogEntry."Contact Alt. Address Code" = '') = False
    - Unresolved incoming values: ContAltAddr."Fax No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.AddFieldsToMergeSource

IF condition: InteractLogEntry.ISEMPTY
- Source: Codeunit5054.txt:706
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InteractLogEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Country2.GET(CompanyInfo."Country/Region Code")
- Source: Codeunit5054.txt:724
- Table field references:
  - CompanyInfo -> Table 79 (Company Information).Country/Region Code [Field 36, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractLogEntry.ISEMPTY) = True
    - Unresolved incoming values: CompanyInfo."Country/Region Code"
  - Incoming path 2: IF (InteractLogEntry.ISEMPTY) = False
    - Unresolved incoming values: CompanyInfo."Country/Region Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Country.GET(Contact."Country/Region Code")
- Source: Codeunit5054.txt:727
- Table field references:
  - Contact -> Table 5050 (Contact).Country/Region Code [Field 35, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractLogEntry.ISEMPTY) = True -> IF (NOT Country2.GET(CompanyInfo."Country/Region Code")) = True
    - Unresolved incoming values: Contact."Country/Region Code"
  - Incoming path 2: IF (InteractLogEntry.ISEMPTY) = False -> IF (NOT Country2.GET(CompanyInfo."Country/Region Code")) = True
    - Unresolved incoming values: Contact."Country/Region Code"
  - Incoming path 3: IF (InteractLogEntry.ISEMPTY) = True -> IF (NOT Country2.GET(CompanyInfo."Country/Region Code")) = False
    - Unresolved incoming values: Contact."Country/Region Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Salesperson.GET(SalesPersonCode)
- Source: Codeunit5054.txt:730
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractLogEntry.ISEMPTY) = True -> IF (NOT Country2.GET(CompanyInfo."Country/Region Code")) = True -> IF (NOT Country.GET(Contact."Country/Region Code")) = True
    - Unresolved incoming values: SalesPersonCode
  - Incoming path 2: IF (InteractLogEntry.ISEMPTY) = False -> IF (NOT Country2.GET(CompanyInfo."Country/Region Code")) = True -> IF (NOT Country.GET(Contact."Country/Region Code")) = True
    - Unresolved incoming values: SalesPersonCode
  - Incoming path 3: IF (InteractLogEntry.ISEMPTY) = True -> IF (NOT Country2.GET(CompanyInfo."Country/Region Code")) = False -> IF (NOT Country.GET(Contact."Country/Region Code")) = True
    - Unresolved incoming values: SalesPersonCode
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InteractLogEntry.ISEMPTY
- Source: Codeunit5054.txt:780
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractLogEntry.ISEMPTY) = True -> IF (NOT Country2.GET(CompanyInfo."Country/Region Code")) = True -> IF (NOT Country.GET(Contact."Country/Region Code")) = True -> IF (NOT Salesperson.GET(SalesPersonCode)) = True
    - Unresolved incoming values: InteractLogEntry.ISEMPTY
  - Incoming path 2: IF (InteractLogEntry.ISEMPTY) = False -> IF (NOT Country2.GET(CompanyInfo."Country/Region Code")) = True -> IF (NOT Country.GET(Contact."Country/Region Code")) = True -> IF (NOT Salesperson.GET(SalesPersonCode)) = True
    - Unresolved incoming values: InteractLogEntry.ISEMPTY
  - Incoming path 3: IF (InteractLogEntry.ISEMPTY) = True -> IF (NOT Country2.GET(CompanyInfo."Country/Region Code")) = False -> IF (NOT Country.GET(Contact."Country/Region Code")) = True -> IF (NOT Salesperson.GET(SalesPersonCode)) = True
    - Unresolved incoming values: InteractLogEntry.ISEMPTY
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.AppendToMergeSource

IF condition: MergeSourceBufferFileName = ''
- Source: Codeunit5054.txt:844
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MergeSourceBufferFileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SkipHeader
- Source: Codeunit5054.txt:857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MergeSourceBufferFileName = '') = True
    - Unresolved incoming values: SkipHeader
  - Incoming path 2: IF (MergeSourceBufferFileName = '') = False
    - Unresolved incoming values: SkipHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(CurrentLine,'</table>') = 0
- Source: Codeunit5054.txt:863
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MergeSourceBufferFileName = '') = True -> IF (SkipHeader) = True
    - Unresolved incoming values: CurrentLine
  - Incoming path 2: IF (MergeSourceBufferFileName = '') = False -> IF (SkipHeader) = True
    - Unresolved incoming values: CurrentLine
  - Incoming path 3: IF (MergeSourceBufferFileName = '') = True -> IF (SkipHeader) = False
    - Unresolved incoming values: CurrentLine
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.CreateHeader

IF condition: NOT WordMergefile.CreateMergeFile(MergeFileName)
- Source: Codeunit5054.txt:452
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MergeFileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LanguageCode = ''
- Source: Codeunit5054.txt:459
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WordMergefile.CreateMergeFile(MergeFileName)) = True
    - Unresolved incoming values: LanguageCode
  - Incoming path 2: IF (NOT WordMergefile.CreateMergeFile(MergeFileName)) = False
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RMSetup."Mergefield Language ID" <> 0
- Source: Codeunit5054.txt:461
- Table field references:
  - RMSetup -> Table 5079 (Marketing Setup).Mergefield Language ID [Field 50, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WordMergefile.CreateMergeFile(MergeFileName)) = True -> IF (LanguageCode = '') = True
    - Unresolved incoming values: RMSetup."Mergefield Language ID"
  - Incoming path 2: IF (NOT WordMergefile.CreateMergeFile(MergeFileName)) = False -> IF (LanguageCode = '') = True
    - Unresolved incoming values: RMSetup."Mergefield Language ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MergeFieldsOnly
- Source: Codeunit5054.txt:517
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WordMergefile.CreateMergeFile(MergeFileName)) = True -> IF (LanguageCode = '') = True -> IF (RMSetup."Mergefield Language ID" <> 0) = True
    - Unresolved incoming values: MergeFieldsOnly
  - Incoming path 2: IF (NOT WordMergefile.CreateMergeFile(MergeFileName)) = False -> IF (LanguageCode = '') = True -> IF (RMSetup."Mergefield Language ID" <> 0) = True
    - Unresolved incoming values: MergeFieldsOnly
  - Incoming path 3: IF (NOT WordMergefile.CreateMergeFile(MergeFileName)) = True -> IF (LanguageCode = '') = True -> IF (RMSetup."Mergefield Language ID" <> 0) = False
    - Unresolved incoming values: MergeFieldsOnly
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.DeleteFile

IF condition: FileName = ''
- Source: Codeunit5054.txt:570
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FileMgt.ClientFileExists(FileName)
- Source: Codeunit5054.txt:573
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FileName = '') = True
    - Unresolved incoming values: FileName
  - Incoming path 2: IF (FileName = '') = False
    - Unresolved incoming values: FileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.DocumentContainMergefields

IF condition: (UPPERCASE(Attachment."File Extension") <> 'DOC') AND          (UPPERCASE(Attachment."File Extension") <> 'DOCX')
- Source: Codeunit5054.txt:591
- Table field references:
  - Attachment -> Table 5062 (Attachment).File Extension [Field 5, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Attachment."File Extension"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.PopulateInterLogEntryToMergeSource

IF condition: (STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady
- Source: Codeunit5054.txt:651
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentLine, HeaderIsReady
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(NewLine,SearchValue) > 0
- Source: Codeunit5054.txt:653
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = True
    - Unresolved incoming values: NewLine, SearchValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HeaderIsReady
- Source: Codeunit5054.txt:660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = True -> IF (STRPOS(NewLine,SearchValue) > 0) = True
    - Unresolved incoming values: HeaderIsReady
  - Incoming path 2: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = True -> IF (STRPOS(NewLine,SearchValue) > 0) = False
    - Unresolved incoming values: HeaderIsReady
  - Incoming path 3: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = False
    - Unresolved incoming values: HeaderIsReady
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(CurrentLine,'</tr>') > 0
- Source: Codeunit5054.txt:662
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = True -> IF (STRPOS(NewLine,SearchValue) > 0) = True -> IF (NOT HeaderIsReady) = True
    - Unresolved incoming values: CurrentLine
  - Incoming path 2: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = True -> IF (STRPOS(NewLine,SearchValue) > 0) = False -> IF (NOT HeaderIsReady) = True
    - Unresolved incoming values: CurrentLine
  - Incoming path 3: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = False -> IF (NOT HeaderIsReady) = True
    - Unresolved incoming values: CurrentLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineIsFound
- Source: Codeunit5054.txt:667
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = True -> IF (STRPOS(NewLine,SearchValue) > 0) = True -> IF (NOT HeaderIsReady) = True -> IF (STRPOS(CurrentLine,'</tr>') > 0) = True
    - Unresolved incoming values: LineIsFound
  - Incoming path 2: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = True -> IF (STRPOS(NewLine,SearchValue) > 0) = False -> IF (NOT HeaderIsReady) = True -> IF (STRPOS(CurrentLine,'</tr>') > 0) = True
    - Unresolved incoming values: LineIsFound
  - Incoming path 3: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = False -> IF (NOT HeaderIsReady) = True -> IF (STRPOS(CurrentLine,'</tr>') > 0) = True
    - Unresolved incoming values: LineIsFound
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: STRPOS(NewLine,'</tr>') = 0
- Source: Codeunit5054.txt:672
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = True -> IF (STRPOS(NewLine,SearchValue) > 0) = True -> IF (NOT HeaderIsReady) = True -> IF (STRPOS(CurrentLine,'</tr>') > 0) = True -> IF (LineIsFound) = True
    - Unresolved incoming values: NewLine
  - Incoming path 2: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = True -> IF (STRPOS(NewLine,SearchValue) > 0) = False -> IF (NOT HeaderIsReady) = True -> IF (STRPOS(CurrentLine,'</tr>') > 0) = True -> IF (LineIsFound) = True
    - Unresolved incoming values: NewLine
  - Incoming path 3: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = False -> IF (NOT HeaderIsReady) = True -> IF (STRPOS(CurrentLine,'</tr>') > 0) = True -> IF (LineIsFound) = True
    - Unresolved incoming values: NewLine
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InteractLogEntry.GET(EntryNo)
- Source: Codeunit5054.txt:675
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = True -> IF (STRPOS(NewLine,SearchValue) > 0) = True -> IF (NOT HeaderIsReady) = True -> IF (STRPOS(CurrentLine,'</tr>') > 0) = True -> IF (LineIsFound) = True -> IF (STRPOS(NewLine,'</tr>') = 0) = True
    - Unresolved incoming values: EntryNo
  - Incoming path 2: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = True -> IF (STRPOS(NewLine,SearchValue) > 0) = False -> IF (NOT HeaderIsReady) = True -> IF (STRPOS(CurrentLine,'</tr>') > 0) = True -> IF (LineIsFound) = True -> IF (STRPOS(NewLine,'</tr>') = 0) = True
    - Unresolved incoming values: EntryNo
  - Incoming path 3: IF ((STRPOS(CurrentLine,'<tr>') > 0) AND HeaderIsReady) = False -> IF (NOT HeaderIsReady) = True -> IF (STRPOS(CurrentLine,'</tr>') > 0) = True -> IF (LineIsFound) = True -> IF (STRPOS(NewLine,'</tr>') = 0) = True
    - Unresolved incoming values: EntryNo
  - 24 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CorrespondenceType
- Source: Codeunit5054.txt:676
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.SendAttachmentWithoutMergeFields

CASE condition: TempDeliverySorter."Correspondence Type"
- Source: Codeunit5054.txt:924
- Table field references:
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Correspondence Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 10 — Shipment Method | READ | 1 | 1 |
| Table 1003 — Job Planning Line | READ | 9 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 1108 — Cost Accounting Setup | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 1 | 0 |
| Table 112 — Sales Invoice Header | READ | 1 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 1 | 1 |
| Table 121 — Purch. Rcpt. Line | READ | 18 | 0 |
| Table 122 — Purch. Inv. Header | READ | 4 | 0 |
| Table 13 — Salesperson/Purchaser | READ | 3 | 1 |
| Table 14 — Location | READ | 7 | 1 |
| Table 15 — G/L Account | READ | 19 | 0 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 17 — G/L Entry | READ | 5 | 1 |
| Table 18 — Customer | READ | 8 | 1 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 2000000120 — User | READ | 2 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 30 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 224 — Order Address | READ | 1 | 0 |
| Table 23 — Vendor | READ | 14 | 1 |
| Table 230 — Source Code | READ | 1 | 0 |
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
| Table 290 — VAT Amount Line | READ | 5 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 3 | 1 |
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
| Table 39 — Purchase Line | READ | 245 | 1 |
| Table 4 — Currency | READ | 15 | 0 |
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
| Table 480 — Dimension Set Entry | READ | 45 | 1 |
| Table 50 — Accounting Period | READ | 6 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | READ | 12 | 1 |
| Table 50041 — Urutan Approval | READ | 4 | 1 |
| Table 5050 — Contact | READ | 18 | 0 |
| Table 5051 — Contact Alt. Address | READ | 5 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 13 | 0 |
| Table 5062 — Attachment | READ | 18 | 0 |
| Table 5064 — Interaction Template | READ | 3 | 0 |
| Table 5065 — Interaction Log Entry | READ | 8 | 0 |
| Table 5071 — Campaign | READ | 1 | 0 |
| Table 5072 — Campaign Entry | READ | 12 | 0 |
| Table 5074 — Delivery Sorter | READ | 3 | 0 |
| Table 5075 — Logged Segment | READ | 4 | 0 |
| Table 5076 — Segment Header | READ | 1 | 0 |
| Table 5077 — Segment Line | READ | 10 | 0 |
| Table 5079 — Marketing Setup | READ | 11 | 0 |
| Table 5100 — Communication Method | READ | 1 | 0 |
| Table 5103 — Interaction Tmpl. Language | READ | 2 | 0 |
| Table 5122 — Interaction Template Setup | READ | 2 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | READ | 3 | 0 |
| Table 5201 — Alternative Address | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5600 — Fixed Asset | READ | 4 | 0 |
| Table 5603 — FA Setup | READ | 2 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5611 — Depreciation Book | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5714 — Responsibility Center | READ | 3 | 1 |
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
| Table 79 — Company Information | READ | 3 | 1 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 9 — Country/Region | READ | 3 | 0 |
| Table 91 — User Setup | READ | 9 | 1 |
| Table 92 — Customer Posting Group | READ | 3 | 0 |
| Table 93 — Vendor Posting Group | READ | 6 | 0 |
| Table 97 — Comment Line | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 10 | 1 |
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
| Table 18 — Customer | REF | 3 | 0 |
| Table 23 — Vendor | REF | 14 | 1 |
| Table 27 — Item | REF | 5 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 1 | 0 |
| Table 38 — Purchase Header | REF | 2 | 0 |
| Table 39 — Purchase Line | REF | 21 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5050 — Contact | REF | 1 | 0 |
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
| Table 321 — Tax Group | RELATION | 3 | 0 |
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
| Table 38 — Purchase Header | SOURCE | 2 | 1 |
| Table 39 — Purchase Line | SOURCE | 1 | 1 |
| Table 81 — Gen. Journal Line | SOURCE | 2 | 0 |
| Table 10 — Shipment Method | VAR | 1 | 1 |
| Table 1003 — Job Planning Line | VAR | 3 | 0 |
| Table 1053 — Line Fee Note on Report Hist. | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 6 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 3 | 0 |
| Table 112 — Sales Invoice Header | VAR | 4 | 1 |
| Table 114 — Sales Cr.Memo Header | VAR | 4 | 1 |
| Table 120 — Purch. Rcpt. Header | VAR | 6 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 11 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 11 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 11 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 3 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 3 | 1 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 5 | 0 |
| Table 15 — G/L Account | VAR | 13 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 17 — G/L Entry | VAR | 25 | 0 |
| Table 18 — Customer | VAR | 9 | 1 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 2000000120 — User | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 14 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 224 — Order Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 18 | 1 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 4 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 19 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 5 | 0 |
| Table 253 — G/L Entry - VAT Entry Link | VAR | 2 | 0 |
| Table 254 — VAT Entry | VAR | 23 | 0 |
| Table 27 — Item | VAR | 10 | 0 |
| Table 270 — Bank Account | VAR | 2 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 3 | 0 |
| Table 272 — Check Ledger Entry | VAR | 3 | 0 |
| Table 277 — Bank Account Posting Group | VAR | 1 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 1 | 0 |
| Table 288 — Vendor Bank Account | VAR | 3 | 0 |
| Table 290 — VAT Amount Line | VAR | 7 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 3 — Payment Terms | VAR | 4 | 1 |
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
| Table 330 — Currency Exchange Rate | VAR | 7 | 1 |
| Table 336 — Tracking Specification | VAR | 7 | 0 |
| Table 337 — Reservation Entry | VAR | 7 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 7 | 0 |
| Table 37 — Sales Line | VAR | 9 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 11 | 0 |
| Table 38 — Purchase Header | VAR | 59 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 11 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 382 — CV Ledger Entry Buffer | VAR | 50 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 35 | 0 |
| Table 39 — Purchase Line | VAR | 137 | 1 |
| Table 4 — Currency | VAR | 28 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 0 |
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
| Table 480 — Dimension Set Entry | VAR | 6 | 1 |
| Table 49 — Invoice Post. Buffer | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 3 | 0 |
| Table 50027 — Gen. Jnl. Line Comment Line | VAR | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | VAR | 1 | 1 |
| Table 50041 — Urutan Approval | VAR | 1 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 2 | 1 |
| Table 5050 — Contact | VAR | 14 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 5 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | VAR | 1 | 0 |
| Table 5054 — Contact Business Relation | VAR | 4 | 0 |
| Table 5062 — Attachment | VAR | 19 | 0 |
| Table 5064 — Interaction Template | VAR | 3 | 0 |
| Table 5065 — Interaction Log Entry | VAR | 9 | 0 |
| Table 5071 — Campaign | VAR | 1 | 0 |
| Table 5072 — Campaign Entry | VAR | 3 | 0 |
| Table 5074 — Delivery Sorter | VAR | 1 | 0 |
| Table 5075 — Logged Segment | VAR | 1 | 0 |
| Table 5076 — Segment Header | VAR | 2 | 0 |
| Table 5077 — Segment Line | VAR | 9 | 0 |
| Table 5079 — Marketing Setup | VAR | 6 | 0 |
| Table 5100 — Communication Method | VAR | 3 | 0 |
| Table 5103 — Interaction Tmpl. Language | VAR | 1 | 0 |
| Table 5107 — Sales Header Archive | VAR | 2 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 3 | 0 |
| Table 5122 — Interaction Template Setup | VAR | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | VAR | 2 | 0 |
| Table 5200 — Employee | VAR | 3 | 0 |
| Table 5201 — Alternative Address | VAR | 2 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 0 |
| Table 5603 — FA Setup | VAR | 2 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5611 — Depreciation Book | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5637 — FA G/L Posting Buffer | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5714 — Responsibility Center | VAR | 3 | 1 |
| Table 5717 — Item Cross Reference | VAR | 5 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 0 |
| Table 5747 — Transfer Receipt Line | VAR | 2 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 3 | 1 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 9 | 0 |
| Table 5900 — Service Header | VAR | 6 | 0 |
| Table 5902 — Service Line | VAR | 5 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 2 | 0 |
| Table 5990 — Service Shipment Header | VAR | 3 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 1 | 0 |
| Table 6507 — Item Entry Relation | VAR | 4 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 7 | 0 |
| Table 6651 — Return Shipment Line | VAR | 5 | 0 |
| Table 6660 — Return Receipt Header | VAR | 3 | 0 |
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
| Table 79 — Company Information | VAR | 3 | 1 |
| Table 8 — Language | VAR | 2 | 1 |
| Table 80 — Gen. Journal Template | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 112 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 8 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 9 — Country/Region | VAR | 4 | 0 |
| Table 91 — User Setup | VAR | 5 | 1 |
| Table 92 — Customer Posting Group | VAR | 7 | 0 |
| Table 93 — Vendor Posting Group | VAR | 10 | 0 |
| Table 97 — Comment Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 9 | 1 |
| Table 99 — Item Vendor | VAR | 3 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99008535 — TempBlob | VAR | 4 | 0 |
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
| Table 290 — VAT Amount Line | WRITE | 9 | 0 |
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
| Table 5062 — Attachment | WRITE | 4 | 0 |
| Table 5065 — Interaction Log Entry | WRITE | 5 | 0 |
| Table 5072 — Campaign Entry | WRITE | 2 | 0 |
| Table 5075 — Logged Segment | WRITE | 1 | 0 |
| Table 5076 — Segment Header | WRITE | 2 | 0 |
| Table 5077 — Segment Line | WRITE | 4 | 0 |
| Table 5100 — Communication Method | WRITE | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | WRITE | 2 | 0 |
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
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 1 | 0 |
| Table 99 — Item Vendor | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 11.RunCheck | STANDARD_UNCHANGED | Codeunit 408.CheckDimIDComb | MODIFIED_STANDARD |
| Codeunit 11.RunCheck | STANDARD_UNCHANGED | Codeunit 408.CheckDimValuePosting | CHANGED |
| Codeunit 11.RunCheck | STANDARD_UNCHANGED | Codeunit 408.GetDimCombErr | MODIFIED_STANDARD |
| Codeunit 11.RunCheck | STANDARD_UNCHANGED | Codeunit 408.GetDimValuePostingErr | MODIFIED_STANDARD |
| Codeunit 12.Code | MODIFIED_STANDARD | Codeunit 11.RunCheck | STANDARD_UNCHANGED |
| Codeunit 12.Code | MODIFIED_STANDARD | Codeunit 11.SetOverDimErr | STANDARD_UNCHANGED |
| Codeunit 12.InitAmounts | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 365.Company | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.Company | MODIFIED_STANDARD |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.GeneratePostCodeCity | MODIFIED_STANDARD |
| Codeunit 365.PurchHeaderBuyFrom | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchHeaderPayTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.PurchHeaderShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.RespCenter | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.Vendor | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 444.AmountToLCY | STANDARD_UNCHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 444.CheckDimComb | STANDARD_UNCHANGED | Codeunit 408.CheckDimIDComb | MODIFIED_STANDARD |
| Codeunit 444.CheckDimComb | STANDARD_UNCHANGED | Codeunit 408.GetDimCombErr | MODIFIED_STANDARD |
| Codeunit 444.CheckDimValuePosting | STANDARD_UNCHANGED | Codeunit 408.CheckDimValuePosting | CHANGED |
| Codeunit 444.CheckDimValuePosting | STANDARD_UNCHANGED | Codeunit 408.GetDimValuePostingErr | MODIFIED_STANDARD |
| Codeunit 444.CheckDimValuePosting | STANDARD_UNCHANGED | Codeunit 408.TypeToTableID3 | MODIFIED_STANDARD |
| Codeunit 444.Code | STANDARD_UNCHANGED | Codeunit 12.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 444.Code | STANDARD_UNCHANGED | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 444.Code | STANDARD_UNCHANGED | Table 23.CheckBlockedVendOnDocs | MODIFIED_STANDARD |
| Codeunit 444.CreateDimensions | STANDARD_UNCHANGED | Codeunit 408.GetDefaultDimID | MODIFIED_STANDARD |
| Codeunit 444.UpdatePurchaseDocument | STANDARD_UNCHANGED | Table 39.CalcPrepaymentToDeduct | MODIFIED_STANDARD |
| Codeunit 90.CreatePrepmtLines | MODIFIED_STANDARD | Codeunit 378.PrepmtGetAnyExtText | STANDARD_UNCHANGED |
| Codeunit 90.GetCurrency | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Codeunit 90.InvoiceRounding | MODIFIED_STANDARD | Table 4.InvoiceRoundingDirection | STANDARD_UNCHANGED |
| Codeunit 90.RoundAmount | CHANGED | Codeunit 90.IncrAmount | MODIFIED_STANDARD |
| Codeunit 90.RoundAmount | CHANGED | Codeunit 90.Increment | MODIFIED_STANDARD |
| Codeunit 90.RoundAmount | CHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 90.RoundAmount | CHANGED | Table 330.VATExchangeAmtFCYToLCY | ADDED |
| Codeunit 90.SumPurchLines2 | MODIFIED_STANDARD | Codeunit 90.RoundAmount | CHANGED |
| Table 330.VATExchangeAmtFCYToLCY | ADDED | Table 330.FindCurrency | MODIFIED_STANDARD |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.ReverseCalculateTax | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 39.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.VATRoundingDirection | STANDARD_UNCHANGED |
| Table 39.GetPurchHeader | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |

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

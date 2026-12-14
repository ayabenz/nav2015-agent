# NAV Business Process: Report 205

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 205`
- Maximum call depth: `5`
- Procedures discovered: `151`
- CALL edges: `233`
- Procedures with condition analysis: `151`
- Table metadata loaded: `277`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 151 |
| Call edges | 233 |
| Tables referenced | 268 |
| Unresolved call targets | 0 |
| Table usage DELETE | 10 |
| Table usage DELETEALL | 33 |
| Table usage INSERT | 92 |
| Table usage MODIFY | 93 |
| Table usage MODIFYALL | 4 |
| Table usage READ | 1761 |
| Table usage REF | 154 |
| Table usage RELATION | 176 |
| Table usage SOURCE | 5 |
| Table usage VALIDATE | 31 |
| Table usage VAR | 1423 |
| Table usage WRITE | 232 |
| Source effect commit | 5 |
| Source effect error | 21 |
| Source effect exit | 121 |
| Source effect message | 1 |
| Source effect record_calculation | 8 |
| Source effect record_filter | 89 |
| Source effect record_lookup | 77 |
| Source effect record_validation | 32 |
| Source effect record_write | 80 |

## 3. Procedure call paths

### Report 205.BlanksForIndent

- Depth: 0
- Call path: Report 205.BlanksForIndent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report205.txt:1328` — `EXIT(PADSTR('',2,' '));`

---

### Report 205.GetUnitOfMeasureDescr

- Depth: 0
- Call path: Report 205.GetUnitOfMeasureDescr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 204 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT UnitOfMeasure.GET(UOMCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report205.txt:1322` — `EXIT(UOMCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report205.txt:1323` — `EXIT(UnitOfMeasure.Description);`

---

### Report 205.InitializeRequest

- Depth: 0
- Call path: Report 205.InitializeRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.Company

- Depth: 1
- Call path: Report 205 → Codeunit 365.Company
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.RespCenter

- Depth: 1
- Call path: Report 205 → Codeunit 365.RespCenter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesHeaderBillTo

- Depth: 1
- Call path: Report 205 → Codeunit 365.SalesHeaderBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesHeaderShipTo

- Depth: 1
- Call path: Report 205 → Codeunit 365.SalesHeaderShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.GetDimensionSet

- Depth: 1
- Call path: Report 205 → Codeunit 408.GetDimensionSet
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

### Codeunit 442.BuildInvLineBuffer2

- Depth: 1
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.CalcVATAmountLines

- Depth: 1
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines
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

### Codeunit 442.GetSalesLines

- Depth: 1
- Call path: Report 205 → Codeunit 442.GetSalesLines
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

### Codeunit 442.GetSalesLinesToDeduct

- Depth: 1
- Call path: Report 205 → Codeunit 442.GetSalesLinesToDeduct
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

### Codeunit 442.UpdateVATOnLines

- Depth: 1
- Call path: Report 205 → Codeunit 442.UpdateVATOnLines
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

### Codeunit 5051.FindInteractTmplCode

- Depth: 1
- Call path: Report 205 → Codeunit 5051.FindInteractTmplCode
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
- Call path: Report 205 → Codeunit 5051.LogDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5077 | INSERT | 1 |
| Table 5077 | MODIFY | 1 |
| Table 5050 | READ | 1 |
| Table 5064 | READ | 1 |
| Table 5103 | READ | 2 |
| Table 18 | REF | 1 |
| Table 23 | REF | 1 |
| Table 5050 | REF | 1 |
| Table 5077 | VALIDATE | 2 |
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

### Codeunit 5063.StoreSalesDocument

- Depth: 1
- Call path: Report 205 → Codeunit 5063.StoreSalesDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5107 | INSERT | 1 |
| Table 37 | READ | 4 |
| Table 36 | REF | 1 |
| Table 5107 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:67` — `SalesHeaderArchive.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:73` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:74` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`

---

### Codeunit 80.GetSalesLines

- Depth: 1
- Call path: Report 205 → Codeunit 80.GetSalesLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 10.TranslateDescription

- Depth: 1
- Call path: Report 205 → Table 10.TranslateDescription
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 463 | READ | 1 |

---

### Table 3.TranslateDescription

- Depth: 1
- Call path: Report 205 → Table 3.TranslateDescription
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 462 | READ | 1 |

---

### Table 330.FindCurrency

- Depth: 1
- Call path: Report 205 → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 8.GetLanguageID

- Depth: 1
- Call path: Report 205 → Table 8.GetLanguageID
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
- Call path: Report 205 → Codeunit 365.Company → Codeunit 365.FormatAddr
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

### Codeunit 398.CalculateTax

- Depth: 2
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 398.CalculateTax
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
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 398.ReverseCalculateTax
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
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.ApplyFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.BuildInvLineBuffer

- Depth: 2
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2 → Codeunit 442.BuildInvLineBuffer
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

### Codeunit 442.InitInvoiceRoundingLine

- Depth: 2
- Call path: Report 205 → Codeunit 442.GetSalesLines → Codeunit 442.InitInvoiceRoundingLine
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

### Codeunit 442.Invoice

- Depth: 2
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.PrepmtAmount

- Depth: 2
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.PrepmtAmount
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

- Depth: 2
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.PrepmtVATDiffAmount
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

### Codeunit 447.CopyLinks

- Depth: 2
- Call path: Report 205 → Codeunit 5063.StoreSalesDocument → Codeunit 447.CopyLinks
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5051.LogInteraction

- Depth: 2
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5123 | DELETEALL | 1 |
| Table 5065 | INSERT | 1 |
| Table 5072 | INSERT | 1 |
| Table 5123 | INSERT | 1 |
| Table 5065 | MODIFY | 1 |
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

### Codeunit 5063.GetNextVersionNo

- Depth: 2
- Call path: Report 205 → Codeunit 5063.StoreSalesDocument → Codeunit 5063.GetNextVersionNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5107 | READ | 4 |
| Table 5109 | READ | 4 |
| Table 36 | REF | 1 |
| Table 38 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — CASE (TableId) = DATABASE::"Sales Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:330` — `SalesHeaderArchive.SETRANGE("Document Type",DocType);`
- **record_filter** — CASE (TableId) = DATABASE::"Sales Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:331` — `SalesHeaderArchive.SETRANGE("No.",DocNo);`
- **record_filter** — CASE (TableId) = DATABASE::"Sales Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:332` — `SalesHeaderArchive.SETRANGE("Doc. No. Occurrence",DocNoOccurrence);`
- **exit** — CASE (TableId) = DATABASE::"Sales Header" → IF (SalesHeaderArchive.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:334` — `EXIT(SalesHeaderArchive."Version No." + 1);`
- **exit** — CASE (TableId) = DATABASE::"Sales Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:336` — `EXIT(1);`
- **record_filter** — CASE (TableId) = DATABASE::"Purchase Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:341` — `PurchHeaderArchive.SETRANGE("Document Type",DocType);`
- **record_filter** — CASE (TableId) = DATABASE::"Purchase Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:342` — `PurchHeaderArchive.SETRANGE("No.",DocNo);`
- **record_filter** — CASE (TableId) = DATABASE::"Purchase Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:343` — `PurchHeaderArchive.SETRANGE("Doc. No. Occurrence",DocNoOccurrence);`
- **exit** — CASE (TableId) = DATABASE::"Purchase Header" → IF (PurchHeaderArchive.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:345` — `EXIT(PurchHeaderArchive."Version No." + 1);`
- **exit** — CASE (TableId) = DATABASE::"Purchase Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:347` — `EXIT(1);`

---

### Codeunit 5063.StoreSalesDocumentComments

- Depth: 2
- Call path: Report 205 → Codeunit 5063.StoreSalesDocument → Codeunit 5063.StoreSalesDocumentComments
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5126 | INSERT | 1 |
| Table 44 | READ | 4 |
| Table 5126 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:371` — `SalesCommentLine.SETRANGE("Document Type",DocType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:372` — `SalesCommentLine.SETRANGE("No.",DocNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5063.txt:379` — `SalesCommentLineArch.INSERT;`

---

### Codeunit 80.CreatePrepaymentLines

- Depth: 2
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.MergeSaleslines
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2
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

### Table 4.Initialize

- Depth: 2
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Table 4.Initialize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.VATRoundingDirection

- Depth: 2
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Table 4.VATRoundingDirection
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
- Call path: Report 205 → Codeunit 365.Company → Codeunit 365.FormatAddr → Codeunit 365.GeneratePostCodeCity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 378.PrepmtGetAnyExtText

- Depth: 3
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 378.PrepmtGetAnyExtText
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

### Codeunit 442.Code

- Depth: 3
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code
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

### Codeunit 442.FillInvLineBuffer

- Depth: 3
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2 → Codeunit 442.BuildInvLineBuffer → Codeunit 442.FillInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.GetInvRoundingAccNo

- Depth: 3
- Call path: Report 205 → Codeunit 442.GetSalesLines → Codeunit 442.InitInvoiceRoundingLine → Codeunit 442.GetInvRoundingAccNo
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
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2 → Codeunit 442.BuildInvLineBuffer → Codeunit 442.InsertInvoiceRounding
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:807` — `EXIT(TRUE);`

---

### Codeunit 442.RoundAmounts

- Depth: 3
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2 → Codeunit 442.BuildInvLineBuffer → Codeunit 442.RoundAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 447.ResetNotifyOnLinks

- Depth: 3
- Call path: Report 205 → Codeunit 5063.StoreSalesDocument → Codeunit 447.CopyLinks → Codeunit 447.ResetNotifyOnLinks
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 2000000068 | MODIFYALL | 1 |
| Table 2000000068 | READ | 3 |
| Table 2000000068 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit447.txt:80` — `RecordLink.SETRANGE("Record ID",RecRef.RECORDID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit447.txt:81` — `RecordLink.SETRANGE(Notify,TRUE);`
- **record_write** — IF (NOT RecordLink.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit447.txt:83` — `RecordLink.MODIFYALL(Notify,FALSE);`

---

### Codeunit 5051.CopyFieldsToCampaignEntry

- Depth: 3
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.CopyFieldsToCampaignEntry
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.CopyFieldsToInteractLogEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5051.TestFields

- Depth: 3
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.TestFields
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5065 | MODIFY | 2 |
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

### Codeunit 5836.CalcSalesLineCostLCY

- Depth: 3
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.DivideAmount

- Depth: 3
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.DivideAmount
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.DividePrepmtAmountLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.GetCurrency

- Depth: 3
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.GetCurrency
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.GetGLSetup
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.GetSalesLineAdjCostLCY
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.InsertedPrepmtVATBaseToDeduct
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.InvoiceRounding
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.MAX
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.TestGetShipmentPPmtAmtToDeduct

- Depth: 3
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.TestGetShipmentPPmtAmtToDeduct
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

### Table 37.CalcVATAmountLines

- Depth: 3
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Table 37.CalcVATAmountLines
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

### Table 37.SetHasBeenShown

- Depth: 3
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Table 37.SetHasBeenShown
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 4.InitRoundingPrecision

- Depth: 3
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Table 4.Initialize → Table 4.InitRoundingPrecision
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
- Call path: Report 205 → Codeunit 442.GetSalesLines → Codeunit 442.InitInvoiceRoundingLine → Table 4.InvoiceRoundingDirection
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
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2 → Codeunit 442.BuildInvLineBuffer → Table 461.InsertInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5062.ConstDiskFileName

- Depth: 3
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ConstDiskFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5062.ExportAttachmentToServerFile

- Depth: 3
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile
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
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 11.DateNotAllowed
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
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 12.RunWithCheck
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 378.PrepmtGetAnyExtText → Codeunit 378.ReadLines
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
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 396.GetNextNo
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 397.NewMessage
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.BLOBExportToServerFile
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CombinePath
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.CopyServerFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.CreateClientTempSubDirectory

- Depth: 4
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CreateClientTempSubDirectory
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.DeleteClientDirectory

- Depth: 4
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.DeleteClientDirectory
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.GetFileName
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.MoveFile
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.ServerTempFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.AdjustInvLineBuffers

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.AdjustInvLineBuffers
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.AmountToLCY

- Depth: 4
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2 → Codeunit 442.BuildInvLineBuffer → Codeunit 442.RoundAmounts → Codeunit 442.AmountToLCY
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

### Codeunit 442.CheckDim

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.CheckDim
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

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.CheckOpenPrepaymentLines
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

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.CompressInvLineBuffer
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

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.CopyCommentLines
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

### Codeunit 442.CreateDimensions

- Depth: 4
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2 → Codeunit 442.BuildInvLineBuffer → Codeunit 442.InsertInvoiceRounding → Codeunit 442.CreateDimensions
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
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2 → Codeunit 442.BuildInvLineBuffer → Codeunit 442.FillInvLineBuffer → Codeunit 442.FillInvLineBufKey
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.GetCalcPmtDiscOnCrMemos

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.GetCalcPmtDiscOnCrMemos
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

### Codeunit 442.InsertExtendedText

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.InsertExtendedText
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

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.InsertSalesCrMemoHeader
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

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.InsertSalesInvHeader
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

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.PrepmtDocTypeToDocType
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

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.RunGenJnlPostLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 442.UpdateSalesDocument

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.UpdateSalesDocument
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

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.ValidatePaymentMethod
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

### Codeunit 5051.FindInteractTmplSetupCaption

- Depth: 4
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.CopyFieldsToCampaignEntry → Codeunit 5051.FindInteractTmplSetupCaption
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5052.InteractionEMail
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.IsWordDocumentExtension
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge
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

### Codeunit 5836.CalcSalesLineRcptAdjCostLCY

- Depth: 4
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY → Codeunit 5836.CalcSalesLineRcptAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcSalesLineShptAdjCostLCY

- Depth: 4
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY → Codeunit 5836.CalcSalesLineShptAdjCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.AdjustInvLineWith100PctPrepmt

- Depth: 4
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.TestGetShipmentPPmtAmtToDeduct → Codeunit 80.AdjustInvLineWith100PctPrepmt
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.InsertedPrepmtVATBaseToDeduct → Codeunit 80.GetLineDataFromOrder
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.DivideAmount → Codeunit 80.GetPrepmtDiffToLineAmount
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.InsertedPrepmtVATBaseToDeduct → Codeunit 80.GetQtyToInvoice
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount → Codeunit 80.IncrAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.Increment

- Depth: 4
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount → Codeunit 80.Increment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 80.UpdatePrepmtAmountInvBuf

- Depth: 4
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.DividePrepmtAmountLCY → Codeunit 80.UpdatePrepmtAmountInvBuf
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 18.CheckBlockedCustOnDocs

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Table 18.CheckBlockedCustOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 4
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.DividePrepmtAmountLCY → Table 330.ExchangeAmtFCYToLCY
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 80.RoundAmount → Table 330.VATExchangeAmtFCYToLCY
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

### Table 37.GetAbsMin

- Depth: 4
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Table 37.CalcVATAmountLines → Table 37.GetAbsMin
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

- Depth: 4
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Table 37.CalcVATAmountLines → Table 37.GetCPGInvRoundAcc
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

- Depth: 4
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Table 37.CalcVATAmountLines → Table 37.GetLineAmountToHandle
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

### Table 37.ZeroAmountLine

- Depth: 4
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Table 37.CalcVATAmountLines → Table 37.ZeroAmountLine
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

### Table 461.IncrAmounts

- Depth: 4
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2 → Codeunit 442.BuildInvLineBuffer → Codeunit 442.RoundAmounts → Table 461.IncrAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 461.ReverseAmounts

- Depth: 4
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Table 461.ReverseAmounts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5062.ExportAttachmentToClientFile

- Depth: 4
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Table 5062.ExportAttachmentToClientFile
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
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 12.RunWithCheck → Codeunit 12.Code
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
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | MODIFY | 1 |
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | VALIDATE | 1 |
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 397.NewMessage → Codeunit 397.CreateAndSendMessage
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
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2 → Codeunit 442.BuildInvLineBuffer → Codeunit 442.InsertInvoiceRounding → Codeunit 442.CreateDimensions → Codeunit 408.GetDefaultDimID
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.DeleteClientDirectory → Codeunit 419.ClientDirectoryExists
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CreateClientTempSubDirectory → Codeunit 419.CreateClientDirectory
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.CreateFileNameWithExtension

- Depth: 5
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName → Codeunit 419.CreateFileNameWithExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.DeleteClientFile

- Depth: 5
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CreateClientTempSubDirectory → Codeunit 419.DeleteClientFile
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Table 5062.ExportAttachmentToClientFile → Codeunit 419.DeleteServerFile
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName → Codeunit 419.DownloadTempFile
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName → Codeunit 419.GetDirectoryName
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Table 5062.ExportAttachmentToClientFile → Codeunit 419.Magicpath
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.MoveFile → Codeunit 419.ValidateClientPath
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

### Codeunit 442.CalcPrepmtAmtInvLCYInLines

- Depth: 5
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.AdjustInvLineBuffers → Codeunit 442.CalcPrepmtAmtInvLCYInLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | MODIFY | 1 |
| Table 37 | READ | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:604` — `TempPrepmtInvLineBuf.CALCSUMS(Amount,"Amount Incl. VAT");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:617` — `SalesLine.GET(SalesHeader."Document Type",SalesHeader."No.",TempPrepmtInvLineBuf."Line No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:629` — `SalesLine.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:631` — `TempPrepmtInvLineBuf.DELETEALL;`

---

### Codeunit 442.CheckDimComb

- Depth: 5
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.CheckDim → Codeunit 442.CheckDimComb
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (SalesLine."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1342` — `ERROR(Text007,SalesHeader."Document Type",SalesHeader."No.",DimMgt.GetDimCombErr);`
- **error** — IF (SalesLine."Line No." <> 0) THEN → IF (NOT DimMgt.CheckDimIDComb(SalesLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1346` — `ERROR(Text008,SalesHeader."Document Type",SalesHeader."No.",SalesLine."Line No.",DimMgt.GetDimCombErr);`

---

### Codeunit 442.CheckDimValuePosting

- Depth: 5
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.CheckDim → Codeunit 442.CheckDimValuePosting
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | REF | 1 |
| Table 167 | REF | 2 |
| Table 18 | REF | 1 |
| Table 5071 | REF | 1 |
| Table 5714 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (SalesLine."Line No." = 0) THEN → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesHeader."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1367-1369` — `ERROR(
            Text009,
            SalesHeader."Document Type",SalesHeader."No.",DimMgt.GetDimValuePostingErr);`
- **error** — IF (SalesLine."Line No." = 0) ELSE → IF (NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesLine."Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:1376-1378` — `ERROR(
            Text010,
            SalesHeader."Document Type",SalesHeader."No.",SalesLine."Line No.",DimMgt.GetDimValuePostingErr);`

---

### Codeunit 442.GetCurrencyAmountRoundingPrecision

- Depth: 5
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.UpdateSalesDocument → Codeunit 442.GetCurrencyAmountRoundingPrecision
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:730` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit442.txt:731` — `EXIT(Currency."Amount Rounding Precision");`

---

### Codeunit 442.GetPrepmtAccNo

- Depth: 5
- Call path: Report 205 → Codeunit 442.BuildInvLineBuffer2 → Codeunit 442.BuildInvLineBuffer → Codeunit 442.FillInvLineBuffer → Codeunit 442.FillInvLineBufKey → Codeunit 442.GetPrepmtAccNo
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

### Codeunit 442.InsertCorrInvLineBuffer

- Depth: 5
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.AdjustInvLineBuffers → Codeunit 442.InsertCorrInvLineBuffer
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5054.ExecuteMerge

- Depth: 5
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge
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
- Call path: Report 205 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ImportMergeSourceFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5062 | MODIFY | 1 |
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

### Codeunit 5836.CalcReturnRcptLineCostLCY

- Depth: 5
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY → Codeunit 5836.CalcSalesLineRcptAdjCostLCY → Codeunit 5836.CalcReturnRcptLineCostLCY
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Codeunit 5836.CalcSalesLineCostLCY → Codeunit 5836.CalcSalesLineShptAdjCostLCY → Codeunit 5836.CalcSalesShptLineCostLCY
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
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.CreatePrepaymentLines → Codeunit 80.DividePrepmtAmountLCY → Codeunit 80.UpdatePrepmtAmountInvBuf → Codeunit 80.CalcRoundedAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit80.txt:5785` — `EXIT(AmountRnded);`

---

### Table 18.CustBlockedErrorMessage

- Depth: 5
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Table 18.CheckBlockedCustOnDocs → Table 18.CustBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table18.txt:1489` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

---

### Table 37.CalcPrepaymentToDeduct

- Depth: 5
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.UpdateSalesDocument → Table 37.CalcPrepaymentToDeduct
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.GetSalesHeader

- Depth: 5
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Table 37.CalcVATAmountLines → Table 37.GetLineAmountToHandle → Table 37.GetSalesHeader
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

- Depth: 5
- Call path: Report 205 → Codeunit 80.GetSalesLines → Codeunit 80.SumSalesLines2 → Table 37.CalcVATAmountLines → Table 37.GetCPGInvRoundAcc → Table 37.GetSalesSetup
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

### Table 461.AdjustVATBase

- Depth: 5
- Call path: Report 205 → Codeunit 442.CalcVATAmountLines → Codeunit 442.Invoice → Codeunit 442.Code → Codeunit 442.AdjustInvLineBuffers → Table 461.AdjustVATBase
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Report 205.GetUnitOfMeasureDescr

IF condition: NOT UnitOfMeasure.GET(UOMCode)
- Source: Report205.txt:1321
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.GetDimensionSet

IF condition: FINDSET
- Source: Codeunit408.txt:73
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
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

### Codeunit 442.GetSalesLinesToDeduct

IF condition: SalesLine.FINDSET
- Source: Codeunit442.txt:1471
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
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

### Codeunit 5063.StoreSalesDocument

IF condition: SalesLine.FINDSET
- Source: Codeunit5063.txt:75
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 80.GetSalesLines

IF condition: QtyType = QtyType::Invoicing
- Source: Codeunit80.txt:3844
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 10.TranslateDescription

IF condition: ShipmentMethodTranslation.GET(ShipmentMethod.Code,Language)
- Source: Table10.txt:46
- Table field references:
  - ShipmentMethod -> Table 10 (Shipment Method).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ShipmentMethod.Code, Language
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 3.TranslateDescription

IF condition: PaymentTermsTranslation.GET(PaymentTerms.Code,Language)
- Source: Table3.txt:54
- Table field references:
  - PaymentTerms -> Table 3 (Payment Terms).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PaymentTerms.Code, Language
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

### Codeunit 5063.GetNextVersionNo

CASE condition: TableId
- Source: Codeunit5063.txt:326
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeaderArchive.FINDLAST
- Source: Codeunit5063.txt:333
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TableId IN (DATABASE::"Sales Header")
    - Unresolved incoming values: SalesHeaderArchive.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeaderArchive.FINDLAST
- Source: Codeunit5063.txt:344
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE TableId IN (DATABASE::"Purchase Header")
    - Unresolved incoming values: PurchHeaderArchive.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5063.StoreSalesDocumentComments

IF condition: SalesCommentLine.FINDSET
- Source: Codeunit5063.txt:373
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesCommentLine.FINDSET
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

### Codeunit 447.ResetNotifyOnLinks

IF condition: NOT RecordLink.ISEMPTY
- Source: Codeunit447.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecordLink.ISEMPTY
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

### Codeunit 442.CalcPrepmtAmtInvLCYInLines

IF condition: DocumentType = DocumentType::Invoice
- Source: Codeunit442.txt:600
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DocumentType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPrepmtInvLineBuf.FINDSET
- Source: Codeunit442.txt:611
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True
    - Unresolved incoming values: TempPrepmtInvLineBuf.FINDSET
  - Incoming path 2: IF (DocumentType = DocumentType::Invoice) = False
    - Unresolved incoming values: TempPrepmtInvLineBuf.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentType = DocumentType::"Credit Memo"
- Source: Codeunit442.txt:618
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DocumentType = DocumentType::Invoice) = True -> IF (TempPrepmtInvLineBuf.FINDSET) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 2: IF (DocumentType = DocumentType::Invoice) = False -> IF (TempPrepmtInvLineBuf.FINDSET) = True
    - Unresolved incoming values: DocumentType
  - Incoming path 3: IF (DocumentType = DocumentType::Invoice) = True -> IF (TempPrepmtInvLineBuf.FINDSET) = False
    - Unresolved incoming values: DocumentType
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 442.CheckDimComb

IF condition: SalesLine."Line No." = 0
- Source: Codeunit442.txt:1340
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb(SalesHeader."Dimension Set ID")
- Source: Codeunit442.txt:1341
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." = 0) = True
    - Unresolved incoming values: SalesHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Line No." <> 0
- Source: Codeunit442.txt:1344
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
- Source: Codeunit442.txt:1345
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

### Codeunit 442.CheckDimValuePosting

IF condition: SalesLine."Line No." = 0
- Source: Codeunit442.txt:1355
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesHeader."Dimension Set ID")
- Source: Codeunit442.txt:1366
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." = 0) = True
    - Unresolved incoming values: TableIDArr, NumberArr, SalesHeader."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimValuePosting(TableIDArr,NumberArr,SalesLine."Dimension Set ID")
- Source: Codeunit442.txt:1375
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Dimension Set ID [Field 480, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." = 0) = False
    - Unresolved incoming values: TableIDArr, NumberArr, SalesLine."Dimension Set ID"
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

### Codeunit 442.InsertCorrInvLineBuffer

IF condition: SalesHeader."Currency Code" = ''
- Source: Codeunit442.txt:659
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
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

### Table 18.CustBlockedErrorMessage

IF condition: Transaction
- Source: Table18.txt:1485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.CalcPrepaymentToDeduct

IF condition: ("Qty. to Invoice" <> 0) AND ("Prepmt. Amt. Inv." <> 0)
- Source: Table37.txt:4676
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Prepayment %" = 100) AND NOT IsFinalInvoice
- Source: Table37.txt:4678
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Qty. to Invoice" <> 0) AND ("Prepmt. Amt. Inv." <> 0)) = True
    - Unresolved incoming values: IsFinalInvoice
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

### Table 461.AdjustVATBase

IF condition: Amount <> "Amount Incl. VAT"
- Source: Table461.txt:168
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 296 — Reminder Line | DELETE | 1 | 0 |
| Table 303 — Finance Charge Memo Line | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 36 — Sales Header | DELETE | 1 | 0 |
| Table 37 — Sales Line | DELETE | 1 | 0 |
| Table 39 — Purchase Line | DELETE | 1 | 0 |
| Table 5076 — Segment Header | DELETE | 1 | 0 |
| Table 5902 — Service Line | DELETE | 1 | 0 |
| Table 904 — Assemble-to-Order Link | DELETE | 1 | 0 |
| Table 97 — Comment Line | DELETE | 1 | 1 |
| Table 172 — Standard Customer Sales Code | DELETEALL | 1 | 0 |
| Table 222 — Ship-to Address | DELETEALL | 1 | 0 |
| Table 280 — Extended Text Line | DELETEALL | 1 | 0 |
| Table 287 — Customer Bank Account | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 2 | 0 |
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
| Table 5100 — Communication Method | DELETEALL | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | DELETEALL | 1 | 0 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5765 — Warehouse Request | DELETEALL | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 3 | 0 |
| Table 7002 — Sales Price | DELETEALL | 1 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 1 | 0 |
| Table 823 — Name/Value Buffer | DELETEALL | 1 | 0 |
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
| Table 290 — VAT Amount Line | INSERT | 2 | 0 |
| Table 296 — Reminder Line | INSERT | 1 | 0 |
| Table 303 — Finance Charge Memo Line | INSERT | 1 | 0 |
| Table 32 — Item Ledger Entry | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 352 — Default Dimension | INSERT | 1 | 0 |
| Table 36 — Sales Header | INSERT | 4 | 0 |
| Table 37 — Sales Line | INSERT | 8 | 0 |
| Table 39 — Purchase Line | INSERT | 1 | 0 |
| Table 43 — Purch. Comment Line | INSERT | 1 | 0 |
| Table 44 — Sales Comment Line | INSERT | 5 | 1 |
| Table 45 — G/L Register | INSERT | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | INSERT | 1 | 0 |
| Table 480 — Dimension Set Entry | INSERT | 2 | 0 |
| Table 50010 — External Document Line | INSERT | 1 | 1 |
| Table 50016 — Sales Item Customer Register | INSERT | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | INSERT | 1 | 1 |
| Table 5062 — Attachment | INSERT | 1 | 0 |
| Table 5065 — Interaction Log Entry | INSERT | 2 | 0 |
| Table 5072 — Campaign Entry | INSERT | 2 | 0 |
| Table 5075 — Logged Segment | INSERT | 1 | 0 |
| Table 5076 — Segment Header | INSERT | 1 | 0 |
| Table 5077 — Segment Line | INSERT | 1 | 0 |
| Table 5107 — Sales Header Archive | INSERT | 1 | 0 |
| Table 5109 — Purchase Header Archive | INSERT | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | INSERT | 1 | 0 |
| Table 5125 — Purch. Comment Line Archive | INSERT | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | INSERT | 1 | 0 |
| Table 5637 — FA G/L Posting Buffer | INSERT | 1 | 0 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 6507 — Item Entry Relation | INSERT | 3 | 0 |
| Table 6508 — Value Entry Relation | INSERT | 1 | 0 |
| Table 6660 — Return Receipt Header | INSERT | 2 | 0 |
| Table 6661 — Return Receipt Line | INSERT | 2 | 0 |
| Table 823 — Name/Value Buffer | INSERT | 1 | 0 |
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
| Table 36 — Sales Header | MODIFY | 7 | 1 |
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
| Table 5062 — Attachment | MODIFY | 3 | 0 |
| Table 5065 — Interaction Log Entry | MODIFY | 3 | 0 |
| Table 5077 — Segment Line | MODIFY | 3 | 0 |
| Table 5092 — Opportunity | MODIFY | 1 | 0 |
| Table 5093 — Opportunity Entry | MODIFY | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 4 | 0 |
| Table 5941 — Service Item Component | MODIFY | 1 | 0 |
| Table 6661 — Return Receipt Line | MODIFY | 1 | 0 |
| Table 900 — Assembly Header | MODIFY | 1 | 0 |
| Table 2000000068 — Record Link | MODIFYALL | 1 | 0 |
| Table 5940 — Service Item | MODIFYALL | 1 | 0 |
| Table 5965 — Service Contract Header | MODIFYALL | 2 | 0 |
| Table 10 — Shipment Method | READ | 1 | 0 |
| Table 1003 — Job Planning Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | READ | 4 | 0 |
| Table 1108 — Cost Accounting Setup | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 20 | 0 |
| Table 112 — Sales Invoice Header | READ | 9 | 1 |
| Table 113 — Sales Invoice Line | READ | 10 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 4 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 10 | 1 |
| Table 13 — Salesperson/Purchaser | READ | 3 | 0 |
| Table 14 — Location | READ | 8 | 0 |
| Table 15 — G/L Account | READ | 18 | 0 |
| Table 156 — Resource | READ | 7 | 1 |
| Table 167 — Job | READ | 2 | 0 |
| Table 17 — G/L Entry | READ | 14 | 1 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 49 | 1 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 2000000068 — Record Link | READ | 3 | 0 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 2000000120 — User | READ | 2 | 0 |
| Table 204 — Unit of Measure | READ | 2 | 0 |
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
| Table 290 — VAT Amount Line | READ | 5 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 5 | 0 |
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
| Table 337 — Reservation Entry | READ | 21 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 44 | 1 |
| Table 37 — Sales Line | READ | 301 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | READ | 14 | 0 |
| Table 38 — Purchase Header | READ | 5 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | READ | 14 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | READ | 14 | 0 |
| Table 39 — Purchase Line | READ | 16 | 0 |
| Table 4 — Currency | READ | 15 | 0 |
| Table 409 — SMTP Mail Setup | READ | 1 | 1 |
| Table 410 — IC G/L Account | READ | 3 | 0 |
| Table 413 — IC Partner | READ | 14 | 0 |
| Table 420 — Handled IC Inbox Trans. | READ | 3 | 0 |
| Table 43 — Purch. Comment Line | READ | 8 | 0 |
| Table 44 — Sales Comment Line | READ | 22 | 0 |
| Table 45 — G/L Register | READ | 1 | 0 |
| Table 454 — Approval Entry | READ | 5 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | READ | 12 | 0 |
| Table 462 — Payment Term Translation | READ | 1 | 0 |
| Table 463 — Shipment Method Translation | READ | 1 | 0 |
| Table 480 — Dimension Set Entry | READ | 45 | 1 |
| Table 50 — Accounting Period | READ | 6 | 0 |
| Table 50002 — Stamp Duty Setup | READ | 3 | 1 |
| Table 50010 — External Document Line | READ | 5 | 1 |
| Table 50016 — Sales Item Customer Register | READ | 1 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | READ | 12 | 1 |
| Table 50031 — Penerimaan Barang Header | READ | 2 | 1 |
| Table 5050 — Contact | READ | 18 | 0 |
| Table 5051 — Contact Alt. Address | READ | 5 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | READ | 6 | 0 |
| Table 5054 — Contact Business Relation | READ | 16 | 0 |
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
| Table 5092 — Opportunity | READ | 5 | 0 |
| Table 5093 — Opportunity Entry | READ | 4 | 0 |
| Table 5100 — Communication Method | READ | 1 | 0 |
| Table 5103 — Interaction Tmpl. Language | READ | 2 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5107 — Sales Header Archive | READ | 7 | 0 |
| Table 5108 — Sales Line Archive | READ | 6 | 0 |
| Table 5109 — Purchase Header Archive | READ | 7 | 0 |
| Table 5122 — Interaction Template Setup | READ | 2 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | READ | 3 | 0 |
| Table 5126 — Sales Comment Line Archive | READ | 6 | 0 |
| Table 5201 — Alternative Address | READ | 1 | 0 |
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
| Table 5714 — Responsibility Center | READ | 1 | 0 |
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
| Table 5809 — Item Charge Assignment (Sales) | READ | 61 | 0 |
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
| Table 79 — Company Information | READ | 8 | 0 |
| Table 80 — Gen. Journal Template | READ | 2 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 827 — DO Payment Credit Card | READ | 1 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 9 — Country/Region | READ | 3 | 0 |
| Table 900 — Assembly Header | READ | 3 | 0 |
| Table 901 — Assembly Line | READ | 5 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 91 — User Setup | READ | 7 | 1 |
| Table 914 — Posted Assemble-to-Order Link | READ | 2 | 0 |
| Table 92 — Customer Posting Group | READ | 13 | 1 |
| Table 93 — Vendor Posting Group | READ | 3 | 0 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 98 — General Ledger Setup | READ | 12 | 1 |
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
| Table 18 — Customer | REF | 13 | 0 |
| Table 23 — Vendor | REF | 3 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 36 — Sales Header | REF | 5 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 22 | 0 |
| Table 38 — Purchase Header | REF | 3 | 0 |
| Table 39 — Purchase Line | REF | 2 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5050 — Contact | REF | 2 | 0 |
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
| Table 321 — Tax Group | RELATION | 3 | 0 |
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
| Table 560 — VAT Clause | RELATION | 1 | 0 |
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
| Table 36 — Sales Header | SOURCE | 2 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 0 |
| Table 81 — Gen. Journal Line | SOURCE | 2 | 0 |
| Table 17 — G/L Entry | VALIDATE | 2 | 1 |
| Table 309 — No. Series Line | VALIDATE | 2 | 1 |
| Table 352 — Default Dimension | VALIDATE | 5 | 0 |
| Table 36 — Sales Header | VALIDATE | 7 | 0 |
| Table 37 — Sales Line | VALIDATE | 12 | 0 |
| Table 5077 — Segment Line | VALIDATE | 2 | 0 |
| Table 81 — Gen. Journal Line | VALIDATE | 1 | 0 |
| Table 10 — Shipment Method | VAR | 2 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 1053 — Line Fee Note on Report Hist. | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 9 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 17 | 0 |
| Table 112 — Sales Invoice Header | VAR | 17 | 1 |
| Table 113 — Sales Invoice Line | VAR | 7 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 13 | 1 |
| Table 115 — Sales Cr.Memo Line | VAR | 6 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 4 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 1 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 3 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 3 | 0 |
| Table 130 — Incoming Document | VAR | 1 | 0 |
| Table 14 — Location | VAR | 6 | 0 |
| Table 15 — G/L Account | VAR | 13 | 0 |
| Table 156 — Resource | VAR | 5 | 1 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 17 — G/L Entry | VAR | 27 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 27 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 2000000068 — Record Link | VAR | 2 | 0 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 2000000120 — User | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 2 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 207 — Res. Journal Line | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 23 | 0 |
| Table 222 — Ship-to Address | VAR | 2 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 8 | 0 |
| Table 230 — Source Code | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 4 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 14 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 5 | 0 |
| Table 253 — G/L Entry - VAT Entry Link | VAR | 2 | 0 |
| Table 254 — VAT Entry | VAR | 23 | 0 |
| Table 27 — Item | VAR | 11 | 0 |
| Table 270 — Bank Account | VAR | 2 | 0 |
| Table 271 — Bank Account Ledger Entry | VAR | 3 | 0 |
| Table 272 — Check Ledger Entry | VAR | 3 | 0 |
| Table 277 — Bank Account Posting Group | VAR | 1 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 3 | 0 |
| Table 288 — Vendor Bank Account | VAR | 1 | 0 |
| Table 289 — Payment Method | VAR | 2 | 0 |
| Table 290 — VAT Amount Line | VAR | 7 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 3 — Payment Terms | VAR | 5 | 0 |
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
| Table 330 — Currency Exchange Rate | VAR | 7 | 0 |
| Table 336 — Tracking Specification | VAR | 9 | 0 |
| Table 337 — Reservation Entry | VAR | 5 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 88 | 0 |
| Table 37 — Sales Line | VAR | 169 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 11 | 0 |
| Table 38 — Purchase Header | VAR | 8 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | VAR | 11 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 382 — CV Ledger Entry Buffer | VAR | 50 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 35 | 0 |
| Table 39 — Purchase Line | VAR | 9 | 0 |
| Table 4 — Currency | VAR | 26 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 2 | 1 |
| Table 410 — IC G/L Account | VAR | 4 | 0 |
| Table 413 — IC Partner | VAR | 6 | 0 |
| Table 420 — Handled IC Inbox Trans. | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 4 | 0 |
| Table 44 — Sales Comment Line | VAR | 9 | 0 |
| Table 45 — G/L Register | VAR | 4 | 0 |
| Table 454 — Approval Entry | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | VAR | 28 | 0 |
| Table 462 — Payment Term Translation | VAR | 2 | 0 |
| Table 463 — Shipment Method Translation | VAR | 2 | 0 |
| Table 480 — Dimension Set Entry | VAR | 5 | 0 |
| Table 49 — Invoice Post. Buffer | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 4 | 0 |
| Table 50002 — Stamp Duty Setup | VAR | 1 | 1 |
| Table 50010 — External Document Line | VAR | 2 | 1 |
| Table 50016 — Sales Item Customer Register | VAR | 1 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | VAR | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | VAR | 1 | 1 |
| Table 50031 — Penerimaan Barang Header | VAR | 1 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 2 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 14 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 5 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | VAR | 1 | 0 |
| Table 5054 — Contact Business Relation | VAR | 5 | 0 |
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
| Table 5092 — Opportunity | VAR | 1 | 0 |
| Table 5093 — Opportunity Entry | VAR | 1 | 0 |
| Table 5100 — Communication Method | VAR | 3 | 0 |
| Table 5103 — Interaction Tmpl. Language | VAR | 1 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5107 — Sales Header Archive | VAR | 7 | 0 |
| Table 5108 — Sales Line Archive | VAR | 2 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 7 | 0 |
| Table 5110 — Purchase Line Archive | VAR | 1 | 0 |
| Table 5122 — Interaction Template Setup | VAR | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | VAR | 2 | 0 |
| Table 5125 — Purch. Comment Line Archive | VAR | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | VAR | 2 | 0 |
| Table 5200 — Employee | VAR | 3 | 0 |
| Table 5201 — Alternative Address | VAR | 2 | 0 |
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
| Table 5714 — Responsibility Center | VAR | 2 | 0 |
| Table 5717 — Item Cross Reference | VAR | 5 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 1 | 0 |
| Table 5769 — Warehouse Setup | VAR | 3 | 1 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 2 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 15 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 10 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 5 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 7 | 0 |
| Table 5902 — Service Line | VAR | 8 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 3 | 0 |
| Table 5990 — Service Shipment Header | VAR | 3 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 5 | 0 |
| Table 6508 — Value Entry Relation | VAR | 1 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 6 | 0 |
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
| Table 79 — Company Information | VAR | 6 | 0 |
| Table 8 — Language | VAR | 2 | 0 |
| Table 80 — Gen. Journal Template | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 115 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 7 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 9 — Country/Region | VAR | 4 | 0 |
| Table 900 — Assembly Header | VAR | 14 | 0 |
| Table 901 — Assembly Line | VAR | 1 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 6 | 0 |
| Table 91 — User Setup | VAR | 4 | 1 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 4 | 0 |
| Table 92 — Customer Posting Group | VAR | 11 | 0 |
| Table 93 — Vendor Posting Group | VAR | 7 | 0 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 9 | 0 |
| Table 99000754 — Work Center | VAR | 6 | 0 |
| Table 99000758 — Machine Center | VAR | 2 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000772 — Production BOM Line | VAR | 1 | 0 |
| Table 99008535 — TempBlob | VAR | 4 | 0 |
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
| Table 2000000068 — Record Link | WRITE | 1 | 0 |
| Table 21 — Cust. Ledger Entry | WRITE | 4 | 0 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 25 — Vendor Ledger Entry | WRITE | 4 | 0 |
| Table 254 — VAT Entry | WRITE | 5 | 0 |
| Table 271 — Bank Account Ledger Entry | WRITE | 1 | 0 |
| Table 272 — Check Ledger Entry | WRITE | 2 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 9 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 36 — Sales Header | WRITE | 12 | 1 |
| Table 37 — Sales Line | WRITE | 28 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | WRITE | 1 | 0 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 380 — Detailed Vendor Ledg. Entry | WRITE | 1 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 4 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 420 — Handled IC Inbox Trans. | WRITE | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 1 | 0 |
| Table 44 — Sales Comment Line | WRITE | 7 | 0 |
| Table 45 — G/L Register | WRITE | 2 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 461 — Prepayment Inv. Line Buffer | WRITE | 4 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 3 | 0 |
| Table 50010 — External Document Line | WRITE | 2 | 1 |
| Table 50016 — Sales Item Customer Register | WRITE | 2 | 1 |
| Table 50027 — Gen. Jnl. Line Comment Line | WRITE | 1 | 1 |
| Table 50028 — G/L Entry Comment Line | WRITE | 1 | 1 |
| Table 5062 — Attachment | WRITE | 4 | 0 |
| Table 5065 — Interaction Log Entry | WRITE | 5 | 0 |
| Table 5072 — Campaign Entry | WRITE | 2 | 0 |
| Table 5075 — Logged Segment | WRITE | 1 | 0 |
| Table 5076 — Segment Header | WRITE | 2 | 0 |
| Table 5077 — Segment Line | WRITE | 4 | 0 |
| Table 5092 — Opportunity | WRITE | 1 | 0 |
| Table 5093 — Opportunity Entry | WRITE | 1 | 0 |
| Table 5100 — Communication Method | WRITE | 1 | 0 |
| Table 5107 — Sales Header Archive | WRITE | 1 | 0 |
| Table 5109 — Purchase Header Archive | WRITE | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | WRITE | 2 | 0 |
| Table 5125 — Purch. Comment Line Archive | WRITE | 1 | 0 |
| Table 5126 — Sales Comment Line Archive | WRITE | 1 | 0 |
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
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |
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
| Codeunit 365.Company | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.Company | MODIFIED_STANDARD |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.GeneratePostCodeCity | MODIFIED_STANDARD |
| Codeunit 365.RespCenter | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesHeaderBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesHeaderShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 442.AmountToLCY | STANDARD_UNCHANGED | Table 330.ExchangeAmtFCYToLCY | MODIFIED_STANDARD |
| Codeunit 442.Code | STANDARD_UNCHANGED | Codeunit 12.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 442.Code | STANDARD_UNCHANGED | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 442.Code | STANDARD_UNCHANGED | Table 18.CheckBlockedCustOnDocs | MODIFIED_STANDARD |
| Codeunit 442.CreateDimensions | STANDARD_UNCHANGED | Codeunit 408.GetDefaultDimID | MODIFIED_STANDARD |
| Codeunit 442.RunGenJnlPostLine | STANDARD_UNCHANGED | Codeunit 12.RunWithCheck | MODIFIED_STANDARD |
| Codeunit 442.UpdateSalesDocument | STANDARD_UNCHANGED | Table 37.CalcPrepaymentToDeduct | MODIFIED_STANDARD |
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
| Table 330.VATExchangeAmtFCYToLCY | ADDED | Table 330.FindCurrency | MODIFIED_STANDARD |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.CalculateTax | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Codeunit 398.ReverseCalculateTax | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |
| Table 37.CalcVATAmountLines | MODIFIED_STANDARD | Table 4.VATRoundingDirection | STANDARD_UNCHANGED |
| Table 37.GetSalesHeader | MODIFIED_STANDARD | Table 4.InitRoundingPrecision | STANDARD_UNCHANGED |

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

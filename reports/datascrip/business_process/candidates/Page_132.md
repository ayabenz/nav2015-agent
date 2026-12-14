# NAV Business Process: Page 132

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 132`
- Maximum call depth: `5`
- Procedures discovered: `15`
- CALL edges: `16`
- Procedures with condition analysis: `15`
- Table metadata loaded: `60`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 15 |
| Call edges | 16 |
| Tables referenced | 59 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 2 |
| Table usage INSERT | 7 |
| Table usage MODIFY | 5 |
| Table usage READ | 57 |
| Table usage REF | 2 |
| Table usage RELATION | 60 |
| Table usage SOURCE | 2 |
| Table usage VAR | 54 |
| Table usage WRITE | 14 |
| Source effect commit | 1 |
| Source effect error | 4 |
| Source effect exit | 2 |
| Source effect message | 2 |
| Source effect object_run | 1 |
| Source effect record_filter | 8 |
| Source effect record_lookup | 1 |
| Source effect record_write | 7 |

## 3. Procedure call paths

### Page 132.CheckInvBayangan

- Depth: 0
- Call path: Page 132.CheckInvBayangan
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:850` — `ERROR('Document hanya bisa dicetak di Form Invoice Bayangan');`

---

### Page 132.CreateInvBayangan

- Depth: 0
- Call path: Page 132.CreateInvBayangan
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 44 | INSERT | 1 |
| Table 50043 | INSERT | 1 |
| Table 50044 | INSERT | 1 |
| Table 50043 | MODIFY | 1 |
| Table 113 | READ | 3 |
| Table 44 | READ | 4 |
| Table 50043 | READ | 1 |
| Table 44 | WRITE | 1 |
| Table 50043 | WRITE | 2 |
| Table 50044 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:729` — `ERROR('Invoice Bayangan can not create, because already exists')`
- **record_write** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:736` — `BayanganSalesInvHeader.INSERT;`
- **record_filter** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:739` — `SalesInvLine.SETFILTER("Document No.",Rec."No.");`
- **record_write** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:747` — `BayanganSalesInvLine.INSERT;`
- **record_write** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE → IF ((BayanganSalesInvHeader2.GET("No."))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:756` — `BayanganSalesInvHeader2.MODIFY;`
- **record_filter** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:760` — `SalesCommLine.SETRANGE("Document Type",SalesCommLine."Document Type"::"Posted Invoice");`
- **record_filter** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:761` — `SalesCommLine.SETRANGE("No.","No.");`
- **record_write** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:771` — `SalesCommLine2.INSERT;`
- **message** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:774` — `MESSAGE('Invoice Bayangan Created');`
- **error** — IF (FlagInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:778` — `ERROR('This Invoice can not create Invoice Bayangan');`

---

### Page 132.CreateInvBayanganAGC

- Depth: 0
- Call path: Page 132.CreateInvBayanganAGC
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 44 | INSERT | 1 |
| Table 50044 | INSERT | 1 |
| Table 50043 | MODIFY | 1 |
| Table 113 | READ | 3 |
| Table 44 | READ | 4 |
| Table 50043 | READ | 1 |
| Table 44 | WRITE | 1 |
| Table 50043 | WRITE | 1 |
| Table 50044 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:804` — `SalesInvLine.SETFILTER("Document No.",'PSINV/25-041608');`
- **record_write** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:812` — `BayanganSalesInvLine.INSERT;`
- **record_write** — IF (FlagInvBayangan) THEN → IF ((BayanganSalesInvHeader2.GET('PSINV/25-041608'))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:821` — `BayanganSalesInvHeader2.MODIFY;`
- **record_filter** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:825` — `SalesCommLine.SETRANGE("Document Type",SalesCommLine."Document Type"::"Posted Invoice");`
- **record_filter** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:826` — `SalesCommLine.SETRANGE("No.","No.");`
- **record_write** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:836` — `SalesCommLine2.INSERT;`
- **message** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:839` — `MESSAGE('Invoice Bayangan Created');`
- **error** — IF (FlagInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page132.txt:843` — `ERROR('This Invoice can not create Invoice Bayangan');`

---

### Page 132.UpdateTaxInvoiceNo

- Depth: 0
- Call path: Page 132.UpdateTaxInvoiceNo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 511.GetParameter

- Depth: 1
- Call path: Page 132 → Page 511.GetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (UseExchRate OR NOT FAUsed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page511.txt:202` — `EXIT(CurrencyFactor);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page511.txt:204` — `EXIT(0);`

---

### Page 511.SetParameter

- Depth: 1
- Call path: Page 132 → Page 511.SetParameter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 659.Setfilters

- Depth: 1
- Call path: Page 132 → Page 659.Setfilters
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 112.EmailRecords

- Depth: 1
- Call path: Page 132 → Table 112.EmailRecords
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 112.PrintRecords

- Depth: 1
- Call path: Page 132 → Table 112.PrintRecords
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 112.SendRecords

- Depth: 2
- Call path: Page 132 → Table 112.EmailRecords → Table 112.SendRecords
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table112.txt:556` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Invoice");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table112.txt:557` — `ReportSelections.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table112.txt:558` — `ReportSelections.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table112.txt:559-561` — `REPEAT
          IF NOT SendAsEmail THEN
            REPORT.RUNMODAL(ReportSelections."Report ID",ShowRequestForm,FALSE,SalesInvoiceHeader)`

---

### Table 112.SendReport

- Depth: 3
- Call path: Page 132 → Table 112.EmailRecords → Table 112.SendRecords → Table 112.SendReport
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table112.txt:576` — `COMMIT;`

---

### Codeunit 260.EmailFileFromSalesInvoiceHeader

- Depth: 4
- Call path: Page 132 → Table 112.EmailRecords → Table 112.SendRecords → Table 112.SendReport → Codeunit 260.EmailFileFromSalesInvoiceHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.ServerTempFileName

- Depth: 4
- Call path: Page 132 → Table 112.EmailRecords → Table 112.SendRecords → Table 112.SendReport → Codeunit 419.ServerTempFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 260.EmailFile

- Depth: 5
- Call path: Page 132 → Table 112.EmailRecords → Table 112.SendRecords → Table 112.SendReport → Codeunit 260.EmailFileFromSalesInvoiceHeader → Codeunit 260.EmailFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.CreateFileNameWithExtension

- Depth: 5
- Call path: Page 132 → Table 112.EmailRecords → Table 112.SendRecords → Table 112.SendReport → Codeunit 419.ServerTempFileName → Codeunit 419.CreateFileNameWithExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Page 132.CheckInvBayangan

IF condition: FlagInvBayangan
- Source: Page132.txt:849
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FlagInvBayangan
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 132.CreateInvBayangan

IF condition: FlagInvBayangan
- Source: Page132.txt:727
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FlagInvBayangan
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FlagExistInvBayangan
- Source: Page132.txt:728
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True
    - Unresolved incoming values: FlagExistInvBayangan
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvLine.FINDSET(TRUE,TRUE)
- Source: Page132.txt:740
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvLine."VAT %" > 0
- Source: Page132.txt:744
- Table field references:
  - SalesInvLine -> Table 113 (Sales Invoice Line).VAT % [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True
    - Unresolved incoming values: SalesInvLine."VAT %"
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False
    - Unresolved incoming values: SalesInvLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BayanganSalesInvHeader2.GET("No."))
- Source: Page132.txt:751
- Table field references:
  - Rec -> Table 112 (Sales Invoice Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = True
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False -> IF (SalesInvLine."VAT %" > 0) = True
  - Incoming path 3: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesCommLine.FINDSET(TRUE,TRUE)
- Source: Page132.txt:762
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = True -> IF ((BayanganSalesInvHeader2.GET("No."))) = True
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False -> IF (SalesInvLine."VAT %" > 0) = True -> IF ((BayanganSalesInvHeader2.GET("No."))) = True
  - Incoming path 3: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = False -> IF ((BayanganSalesInvHeader2.GET("No."))) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 132.CreateInvBayanganAGC

IF condition: FlagInvBayangan
- Source: Page132.txt:792
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FlagInvBayangan
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvLine.FINDSET(TRUE,TRUE)
- Source: Page132.txt:805
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvLine."VAT %" > 0
- Source: Page132.txt:809
- Table field references:
  - SalesInvLine -> Table 113 (Sales Invoice Line).VAT % [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True
    - Unresolved incoming values: SalesInvLine."VAT %"
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False
    - Unresolved incoming values: SalesInvLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BayanganSalesInvHeader2.GET('PSINV/25-041608'))
- Source: Page132.txt:816
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = True
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False -> IF (SalesInvLine."VAT %" > 0) = True
  - Incoming path 3: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesCommLine.FINDSET(TRUE,TRUE)
- Source: Page132.txt:827
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = True -> IF ((BayanganSalesInvHeader2.GET('PSINV/25-041608'))) = True
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False -> IF (SalesInvLine."VAT %" > 0) = True -> IF ((BayanganSalesInvHeader2.GET('PSINV/25-041608'))) = True
  - Incoming path 3: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = False -> IF ((BayanganSalesInvHeader2.GET('PSINV/25-041608'))) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 132.UpdateTaxInvoiceNo

IF condition: (COPYSTR("Tax Invoice No.",4,1) = '.')
- Source: Page132.txt:857
- Table field references:
  - Rec -> Table 112 (Sales Invoice Header).Tax Invoice No. [Field 50004, Code30]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 511.GetParameter

IF condition: UseExchRate OR NOT FAUsed
- Source: Page511.txt:201
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseExchRate, FAUsed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 659.Setfilters

IF condition: TableId <> 0
- Source: Page659.txt:109
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableId
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentNo <> ''
- Source: Page659.txt:112
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TableId <> 0) = True
    - Unresolved incoming values: DocumentNo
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 44 — Sales Comment Line | DELETEALL | 1 | 0 |
| Table 823 — Name/Value Buffer | DELETEALL | 1 | 0 |
| Table 44 — Sales Comment Line | INSERT | 2 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | INSERT | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | INSERT | 2 | 1 |
| Table 823 — Name/Value Buffer | INSERT | 1 | 0 |
| Table 97 — Comment Line | INSERT | 1 | 1 |
| Table 112 — Sales Invoice Header | MODIFY | 1 | 1 |
| Table 18 — Customer | MODIFY | 2 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | MODIFY | 2 | 1 |
| Table 110 — Sales Shipment Header | READ | 2 | 0 |
| Table 112 — Sales Invoice Header | READ | 9 | 1 |
| Table 113 — Sales Invoice Line | READ | 6 | 1 |
| Table 18 — Customer | READ | 3 | 1 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 3 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 0 |
| Table 44 — Sales Comment Line | READ | 10 | 1 |
| Table 50001 — TTF Line | READ | 2 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | READ | 2 | 1 |
| Table 5802 — Value Entry | READ | 4 | 0 |
| Table 77 — Report Selections | READ | 4 | 0 |
| Table 91 — User Setup | READ | 4 | 1 |
| Table 97 — Comment Line | READ | 3 | 1 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 2 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | RELATION | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 1 | 0 |
| Table 15 — G/L Account | RELATION | 1 | 0 |
| Table 167 — Job | RELATION | 1 | 1 |
| Table 18 — Customer | RELATION | 8 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
| Table 21 — Cust. Ledger Entry | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 6 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 4 | 0 |
| Table 318 — Tax Area | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 4 | 0 |
| Table 349 — Dimension Value | RELATION | 4 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 2 | 0 |
| Table 5071 — Campaign | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 827 — DO Payment Credit Card | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 112 — Sales Invoice Header | SOURCE | 1 | 0 |
| Table 456 — Posted Approval Entry | SOURCE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 12 | 0 |
| Table 113 — Sales Invoice Line | VAR | 2 | 1 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 3 | 1 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 297 — Issued Reminder Header | VAR | 1 | 0 |
| Table 304 — Issued Fin. Charge Memo Header | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 44 — Sales Comment Line | VAR | 5 | 1 |
| Table 50001 — TTF Line | VAR | 1 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 4 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 2 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 2 | 1 |
| Table 97 — Comment Line | VAR | 2 | 1 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 99008535 — TempBlob | VAR | 3 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 1 | 1 |
| Table 18 — Customer | WRITE | 2 | 1 |
| Table 44 — Sales Comment Line | WRITE | 3 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | WRITE | 3 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | WRITE | 2 | 1 |
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |
| Table 97 — Comment Line | WRITE | 1 | 1 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Table 112.SendReport | MODIFIED_STANDARD | Codeunit 260.EmailFileFromSalesInvoiceHeader | STANDARD_UNCHANGED |
| Table 112.SendReport | MODIFIED_STANDARD | Codeunit 419.ServerTempFileName | STANDARD_UNCHANGED |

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

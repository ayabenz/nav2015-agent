# NAV Business Process: Page 132

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 132`
- Maximum call depth: `2`
- Procedures discovered: `10`
- CALL edges: `11`
- Procedures with condition analysis: `10`
- Table metadata loaded: `16`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 10 |
| Call edges | 11 |
| Tables referenced | 52 |
| Unresolved call targets | 1 |
| Table usage READ | 49 |
| Table usage REF | 2 |
| Table usage RELATION | 60 |
| Table usage SOURCE | 2 |
| Table usage VAR | 37 |
| Table usage WRITE | 12 |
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
  - Evidence: `AllObjects.txt:3085717` — `ERROR('Document hanya bisa dicetak di Form Invoice Bayangan');`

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
| Table 113 | READ | 3 |
| Table 44 | READ | 4 |
| Table 50043 | READ | 1 |
| Table 44 | WRITE | 1 |
| Table 50043 | WRITE | 2 |
| Table 50044 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085596` — `ERROR('Invoice Bayangan can not create, because already exists')`
- **record_write** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085603` — `BayanganSalesInvHeader.INSERT;`
- **record_filter** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085606` — `SalesInvLine.SETFILTER("Document No.",Rec."No.");`
- **record_write** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085614` — `BayanganSalesInvLine.INSERT;`
- **record_write** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE → IF ((BayanganSalesInvHeader2.GET("No."))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085623` — `BayanganSalesInvHeader2.MODIFY;`
- **record_filter** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085627` — `SalesCommLine.SETRANGE("Document Type",SalesCommLine."Document Type"::"Posted Invoice");`
- **record_filter** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085628` — `SalesCommLine.SETRANGE("No.","No.");`
- **record_write** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085638` — `SalesCommLine2.INSERT;`
- **message** — IF (FlagInvBayangan) THEN → IF (FlagExistInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085641` — `MESSAGE('Invoice Bayangan Created');`
- **error** — IF (FlagInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085645` — `ERROR('This Invoice can not create Invoice Bayangan');`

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
| Table 113 | READ | 3 |
| Table 44 | READ | 4 |
| Table 50043 | READ | 1 |
| Table 44 | WRITE | 1 |
| Table 50043 | WRITE | 1 |
| Table 50044 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085671` — `SalesInvLine.SETFILTER("Document No.",'PSINV/25-041608');`
- **record_write** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085679` — `BayanganSalesInvLine.INSERT;`
- **record_write** — IF (FlagInvBayangan) THEN → IF ((BayanganSalesInvHeader2.GET('PSINV/25-041608'))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085688` — `BayanganSalesInvHeader2.MODIFY;`
- **record_filter** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085692` — `SalesCommLine.SETRANGE("Document Type",SalesCommLine."Document Type"::"Posted Invoice");`
- **record_filter** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085693` — `SalesCommLine.SETRANGE("No.","No.");`
- **record_write** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085703` — `SalesCommLine2.INSERT;`
- **message** — IF (FlagInvBayangan) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085706` — `MESSAGE('Invoice Bayangan Created');`
- **error** — IF (FlagInvBayangan) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3085710` — `ERROR('This Invoice can not create Invoice Bayangan');`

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
  - Evidence: `AllObjects.txt:3143754` — `EXIT(CurrencyFactor);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3143756` — `EXIT(0);`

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
  - Evidence: `AllObjects.txt:41457` — `ReportSelections.SETRANGE(Usage,ReportSelections.Usage::"S.Invoice");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:41458` — `ReportSelections.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:41459` — `ReportSelections.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:41460-41462` — `REPEAT
          IF NOT SendAsEmail THEN
            REPORT.RUNMODAL(ReportSelections."Report ID",ShowRequestForm,FALSE,SalesInvoiceHeader)`

---

## 4. Condition-to-data lineage

### Page 132.CheckInvBayangan

IF condition: FlagInvBayangan
- Source: AllObjects.txt:3085716
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FlagInvBayangan
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 132.CreateInvBayangan

IF condition: FlagInvBayangan
- Source: AllObjects.txt:3085594
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FlagInvBayangan
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FlagExistInvBayangan
- Source: AllObjects.txt:3085595
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True
    - Unresolved incoming values: FlagExistInvBayangan
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvLine.FINDSET(TRUE,TRUE)
- Source: AllObjects.txt:3085607
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvLine."VAT %" > 0
- Source: AllObjects.txt:3085611
- Table field references:
  - SalesInvLine -> Table 113 (Sales Invoice Line).VAT % [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True
    - Unresolved incoming values: SalesInvLine."VAT %"
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False
    - Unresolved incoming values: SalesInvLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BayanganSalesInvHeader2.GET("No."))
- Source: AllObjects.txt:3085618
- Table field references:
  - Rec -> Table 112 (Sales Invoice Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = True
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False -> IF (SalesInvLine."VAT %" > 0) = True
  - Incoming path 3: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesCommLine.FINDSET(TRUE,TRUE)
- Source: AllObjects.txt:3085629
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = True -> IF ((BayanganSalesInvHeader2.GET("No."))) = True
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False -> IF (SalesInvLine."VAT %" > 0) = True -> IF ((BayanganSalesInvHeader2.GET("No."))) = True
  - Incoming path 3: IF (FlagInvBayangan) = True -> IF (FlagExistInvBayangan) = False -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = False -> IF ((BayanganSalesInvHeader2.GET("No."))) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 132.CreateInvBayanganAGC

IF condition: FlagInvBayangan
- Source: AllObjects.txt:3085659
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FlagInvBayangan
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvLine.FINDSET(TRUE,TRUE)
- Source: AllObjects.txt:3085672
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesInvLine."VAT %" > 0
- Source: AllObjects.txt:3085676
- Table field references:
  - SalesInvLine -> Table 113 (Sales Invoice Line).VAT % [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True
    - Unresolved incoming values: SalesInvLine."VAT %"
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False
    - Unresolved incoming values: SalesInvLine."VAT %"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BayanganSalesInvHeader2.GET('PSINV/25-041608'))
- Source: AllObjects.txt:3085683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = True
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False -> IF (SalesInvLine."VAT %" > 0) = True
  - Incoming path 3: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesCommLine.FINDSET(TRUE,TRUE)
- Source: AllObjects.txt:3085694
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = True -> IF ((BayanganSalesInvHeader2.GET('PSINV/25-041608'))) = True
  - Incoming path 2: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = False -> IF (SalesInvLine."VAT %" > 0) = True -> IF ((BayanganSalesInvHeader2.GET('PSINV/25-041608'))) = True
  - Incoming path 3: IF (FlagInvBayangan) = True -> IF (SalesInvLine.FINDSET(TRUE,TRUE)) = True -> IF (SalesInvLine."VAT %" > 0) = False -> IF ((BayanganSalesInvHeader2.GET('PSINV/25-041608'))) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 132.UpdateTaxInvoiceNo

IF condition: (COPYSTR("Tax Invoice No.",4,1) = '.')
- Source: AllObjects.txt:3085724
- Table field references:
  - Rec -> Table 112 (Sales Invoice Header).Tax Invoice No. [Field 50004, Code30]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 511.GetParameter

IF condition: UseExchRate OR NOT FAUsed
- Source: AllObjects.txt:3143753
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseExchRate, FAUsed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 659.Setfilters

IF condition: TableId <> 0
- Source: AllObjects.txt:3161290
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableId
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DocumentNo <> ''
- Source: AllObjects.txt:3161293
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TableId <> 0) = True
    - Unresolved incoming values: DocumentNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 112 — Sales Invoice Header | READ | 7 | 1 |
| Table 113 — Sales Invoice Line | READ | 6 | 1 |
| Table 18 — Customer | READ | 2 | 1 |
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
| Table 112 — Sales Invoice Header | VAR | 10 | 0 |
| Table 113 — Sales Invoice Line | VAR | 2 | 1 |
| Table 18 — Customer | VAR | 2 | 1 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 5 | 1 |
| Table 50001 — TTF Line | VAR | 1 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 4 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 2 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 2 | 1 |
| Table 97 — Comment Line | VAR | 2 | 1 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | WRITE | 1 | 1 |
| Table 18 — Customer | WRITE | 2 | 1 |
| Table 44 — Sales Comment Line | WRITE | 3 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | WRITE | 3 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | WRITE | 2 | 1 |
| Table 97 — Comment Line | WRITE | 1 | 1 |

## 6. Unresolved call targets

- `Page 132` → `Page 659`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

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

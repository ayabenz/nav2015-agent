# NAV Business Process: Page 398

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 398`
- Maximum call depth: `5`
- Procedures discovered: `7`
- CALL edges: `7`
- Procedures with condition analysis: `7`
- Table metadata loaded: `85`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 7 |
| Call edges | 7 |
| Tables referenced | 85 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 4 |
| Table usage INSERT | 1 |
| Table usage READ | 109 |
| Table usage REF | 13 |
| Table usage RELATION | 88 |
| Table usage VAR | 111 |
| Table usage WRITE | 5 |
| Source effect exit | 5 |
| Source effect record_lookup | 1 |
| Source effect record_write | 1 |

## 3. Procedure call paths

### Codeunit 5836.CalcSalesCrMemoLineCostLCY

- Depth: 1
- Call path: Page 398 → Codeunit 5836.CalcSalesCrMemoLineCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:832-834` — `WITH SalesCrMemoLine DO BEGIN
        IF Quantity = 0 THEN
          EXIT(0);`

---

### Table 115.CalcVATAmountLines

- Depth: 1
- Call path: Page 398 → Table 115.CalcVATAmountLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 290 | DELETEALL | 1 |
| Table 290 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table115.txt:307` — `VATAmountLine.DELETEALL;`

---

### Table 330.ExchangeAmtFCYToLCY

- Depth: 1
- Call path: Page 398 → Table 330.ExchangeAmtFCYToLCY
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

### Table 4.InitRoundingPrecision

- Depth: 1
- Call path: Page 398 → Table 4.InitRoundingPrecision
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

### Codeunit 5836.SumValueEntriesCostAmt

- Depth: 2
- Call path: Page 398 → Codeunit 5836.CalcSalesCrMemoLineCostLCY → Codeunit 5836.SumValueEntriesCostAmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:966` — `EXIT(CostAmt);`

---

### Table 290.InsertLine

- Depth: 2
- Call path: Page 398 → Table 115.CalcVATAmountLines → Table 290.InsertLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 330.FindCurrency

- Depth: 2
- Call path: Page 398 → Table 330.ExchangeAmtFCYToLCY → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 5836.CalcSalesCrMemoLineCostLCY

IF condition: Type IN [Type::Item,Type::"Charge (Item)"]
- Source: Codeunit5836.txt:836
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 115.CalcVATAmountLines

IF condition: FIND('-')
- Source: Table115.txt:309
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Allow Invoice Disc."
- Source: Table115.txt:320
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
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

### Table 290.InsertLine

IF condition: ("VAT Base" <> 0) OR ("Amount Including VAT" <> 0)
- Source: Table290.txt:139
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND
- Source: Table290.txt:142
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("VAT Base" <> 0) OR ("Amount Including VAT" <> 0)) = True
    - Unresolved incoming values: FIND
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 290 — VAT Amount Line | DELETEALL | 1 | 0 |
| Table 32 — Item Ledger Entry | DELETEALL | 1 | 0 |
| Table 330 — Currency Exchange Rate | DELETEALL | 1 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 1 | 0 |
| Table 32 — Item Ledger Entry | INSERT | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 2 | 0 |
| Table 15 — G/L Account | READ | 1 | 0 |
| Table 156 — Resource | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 3 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 3 | 0 |
| Table 27 — Item | READ | 2 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 32 — Item Ledger Entry | READ | 10 | 0 |
| Table 330 — Currency Exchange Rate | READ | 1 | 0 |
| Table 4 — Currency | READ | 3 | 0 |
| Table 44 — Sales Comment Line | READ | 7 | 0 |
| Table 5407 — Prod. Order Component | READ | 6 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 10 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 9 | 0 |
| Table 5802 — Value Entry | READ | 29 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 1 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 3 | 0 |
| Table 99000754 — Work Center | READ | 6 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000764 — Routing Line | READ | 7 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | RELATION | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 3 | 0 |
| Table 15 — G/L Account | RELATION | 11 | 0 |
| Table 156 — Resource | RELATION | 2 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 3 | 0 |
| Table 200 — Work Type | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 13 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 1 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 5 | 0 |
| Table 349 — Dimension Value | RELATION | 5 | 0 |
| Table 36 — Sales Header | RELATION | 1 | 0 |
| Table 37 — Sales Line | RELATION | 1 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 0 |
| Table 560 — VAT Clause | RELATION | 2 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 3 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 1 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 3 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 1 | 0 |
| Table 27 — Item | VAR | 2 | 0 |
| Table 290 — VAT Amount Line | VAR | 4 | 0 |
| Table 32 — Item Ledger Entry | VAR | 13 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 2 | 0 |
| Table 37 — Sales Line | VAR | 3 | 0 |
| Table 383 — Detailed CV Ledg. Entry Buffer | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 3 | 0 |
| Table 44 — Sales Comment Line | VAR | 2 | 0 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 5405 — Production Order | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 9 | 0 |
| Table 5407 — Prod. Order Component | VAR | 2 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 5 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 16 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 5 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 1 | 0 |
| Table 6661 — Return Receipt Line | VAR | 3 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 99000754 — Work Center | VAR | 6 | 0 |
| Table 99000758 — Machine Center | VAR | 2 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000772 — Production BOM Line | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 1 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 2 | 0 |
| Table 330 — Currency Exchange Rate | WRITE | 1 | 0 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Table 115.CalcVATAmountLines | MODIFIED_STANDARD | Table 290.InsertLine | STANDARD_UNCHANGED |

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

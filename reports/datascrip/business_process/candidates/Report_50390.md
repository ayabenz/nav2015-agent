# NAV Business Process: Report 50390

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50390`
- Maximum call depth: `2`
- Procedures discovered: `5`
- CALL edges: `4`
- Procedures with condition analysis: `5`
- Table metadata loaded: `29`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 5 |
| Call edges | 4 |
| Tables referenced | 29 |
| Unresolved call targets | 0 |
| Table usage READ | 135 |
| Table usage RELATION | 1 |
| Table usage SOURCE | 4 |
| Table usage VAR | 55 |
| Table usage WRITE | 5 |
| Source effect commit | 1 |
| Source effect exit | 2 |
| Source effect object_run | 1 |
| Source effect record_calculation | 1 |
| Source effect record_lookup | 2 |
| Source effect record_write | 1 |

## 3. Procedure call paths

### Report 50390.HitungPrint

- Depth: 0
- Call path: Report 50390.HitungPrint
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50045 | READ | 1 |
| Table 50045 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50390.txt:232` — `STBUHeader.FIND;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50390.txt:234` — `STBUHeader.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50390.txt:235` — `COMMIT;`

---

### Codeunit 57.PurchaseRedistributeInvoiceDiscountAmounts

- Depth: 1
- Call path: Report 50390 → Codeunit 57.PurchaseRedistributeInvoiceDiscountAmounts
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **object_run** — IF ("Recalculate Invoice Disc.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit57.txt:194` — `CODEUNIT.RUN(CODEUNIT::"Purch - Calc Disc. By Type",TempPurchaseLine);`

---

### Report 1401.FormatDateInd

- Depth: 1
- Call path: Report 50390 → Report 1401.FormatDateInd
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report1401.txt:1515` — `EXIT(strTgl);`

---

### Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding

- Depth: 2
- Call path: Report 50390 → Codeunit 57.PurchaseRedistributeInvoiceDiscountAmounts → Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding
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
  - Evidence: `Codeunit57.txt:181` — `PreviousTotalPurchaseHeader.GET(TempCurrentPurchaseLine."Document Type",TempCurrentPurchaseLine."Document No.");`
- **record_calculation** — IF (PurchaseHeader.GET(TempCurrentPurchaseLine."Document Type",TempCurrentPurchaseLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit57.txt:182` — `PreviousTotalPurchaseHeader.CALCFIELDS(Amount,"Amount Including VAT");`

---

### Report 1401.strReplace

- Depth: 2
- Call path: Report 50390 → Report 1401.FormatDateInd → Report 1401.strReplace
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report1401.txt:1534` — `EXIT (st)`

---

## 4. Condition-to-data lineage

### Codeunit 57.PurchaseRedistributeInvoiceDiscountAmounts

IF condition: "Recalculate Invoice Disc."
- Source: Codeunit57.txt:193
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.PurchaseCalculateTotalsWithInvoiceRounding

IF condition: PurchaseHeader.GET(TempCurrentPurchaseLine."Document Type",TempCurrentPurchaseLine."Document No.")
- Source: Codeunit57.txt:173
- Table field references:
  - TempCurrentPurchaseLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - TempCurrentPurchaseLine -> Table 39 (Purchase Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempCurrentPurchaseLine."Document Type", TempCurrentPurchaseLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PreviousTotalPurchaseHeader."No." <> TempCurrentPurchaseLine."Document No."
- Source: Codeunit57.txt:180
- Table field references:
  - PreviousTotalPurchaseHeader -> Table 38 (Purchase Header).No. [Field 3, Code20]
  - TempCurrentPurchaseLine -> Table 39 (Purchase Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchaseHeader.GET(TempCurrentPurchaseLine."Document Type",TempCurrentPurchaseLine."Document No.")) = True
    - Unresolved incoming values: PreviousTotalPurchaseHeader."No.", TempCurrentPurchaseLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 112 — Sales Invoice Header | READ | 4 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 2 | 0 |
| Table 122 — Purch. Inv. Header | READ | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 13 — Salesperson/Purchaser | READ | 3 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 22 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 23 | 0 |
| Table 270 — Bank Account | READ | 5 | 0 |
| Table 36 — Sales Header | READ | 5 | 0 |
| Table 37 — Sales Line | READ | 3 | 0 |
| Table 38 — Purchase Header | READ | 5 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 4 — Currency | READ | 3 | 0 |
| Table 50003 — Proforma Inv. Header | READ | 2 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | READ | 4 | 1 |
| Table 50045 — STBU Header | READ | 1 | 1 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 81 — Gen. Journal Line | READ | 40 | 0 |
| Table 98 — General Ledger Setup | READ | 3 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 38 — Purchase Header | SOURCE | 1 | 1 |
| Table 39 — Purchase Line | SOURCE | 1 | 1 |
| Table 81 — Gen. Journal Line | SOURCE | 2 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 1 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 1 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 2 | 0 |
| Table 270 — Bank Account | VAR | 2 | 0 |
| Table 272 — Check Ledger Entry | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 6 | 0 |
| Table 37 — Sales Line | VAR | 5 | 0 |
| Table 38 — Purchase Header | VAR | 6 | 0 |
| Table 39 — Purchase Line | VAR | 6 | 1 |
| Table 4 — Currency | VAR | 2 | 0 |
| Table 50003 — Proforma Inv. Header | VAR | 1 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 1 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 50045 — STBU Header | VAR | 1 | 1 |
| Table 79 — Company Information | VAR | 2 | 1 |
| Table 81 — Gen. Journal Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 0 |
| Table 270 — Bank Account | WRITE | 1 | 0 |
| Table 50045 — STBU Header | WRITE | 1 | 1 |
| Table 81 — Gen. Journal Line | WRITE | 3 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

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

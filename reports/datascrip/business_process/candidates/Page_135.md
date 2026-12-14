# NAV Business Process: Page 135

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 135`
- Maximum call depth: `5`
- Procedures discovered: `9`
- CALL edges: `11`
- Procedures with condition analysis: `9`
- Table metadata loaded: `41`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 9 |
| Call edges | 11 |
| Tables referenced | 41 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 3 |
| Table usage MODIFY | 2 |
| Table usage MODIFYALL | 1 |
| Table usage READ | 64 |
| Table usage RELATION | 21 |
| Table usage SOURCE | 1 |
| Table usage VAR | 55 |
| Table usage WRITE | 6 |
| Source effect exit | 11 |
| Source effect record_calculation | 1 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Page 135.ShowItemReturnRcptLines

- Depth: 0
- Call path: Page 135.ShowItemReturnRcptLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 57.CalculatePostedSalesCreditMemoTotals

- Depth: 1
- Call path: Page 135 → Codeunit 57.CalculatePostedSalesCreditMemoTotals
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
  - Evidence: `Codeunit57.txt:39` — `SalesCrMemoHeader.CALCFIELDS(Amount,"Amount Including VAT","Invoice Discount Amount");`

---

### Codeunit 57.GetInvoiceDiscAmountWithVATCaption

- Depth: 1
- Call path: Page 135 → Codeunit 57.GetInvoiceDiscAmountWithVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit57.txt:268` — `EXIT(GetCaptionWithVATInfo(InvoiceDiscountAmountLbl,IncludesVAT));`

---

### Codeunit 57.GetTotalExclVATCaption

- Depth: 1
- Call path: Page 135 → Codeunit 57.GetTotalExclVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit57.txt:239` — `EXIT(GetCaptionWithCurrencyCode(TotalAmountExclVATLbl,CurrencyCode));`

---

### Codeunit 57.GetTotalInclVATCaption

- Depth: 1
- Call path: Page 135 → Codeunit 57.GetTotalInclVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit57.txt:234` — `EXIT(GetCaptionWithCurrencyCode(TotalAmountInclVatLbl,CurrencyCode));`

---

### Codeunit 57.GetTotalVATCaption

- Depth: 1
- Call path: Page 135 → Codeunit 57.GetTotalVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit57.txt:229` — `EXIT(GetCaptionWithCurrencyCode(TotalVATLbl,CurrencyCode));`

---

### Codeunit 57.GetCaptionWithCurrencyCode

- Depth: 2
- Call path: Page 135 → Codeunit 57.GetTotalExclVATCaption → Codeunit 57.GetCaptionWithCurrencyCode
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
  - Evidence: `Codeunit57.txt:247` — `GLSetup.GET;`
- **exit** — IF (CurrencyCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit57.txt:253` — `EXIT('3,' + CaptionWithoutCurrencyCode + STRSUBSTNO(' (%1)',CurrencyCode));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit57.txt:255` — `EXIT('3,' + CaptionWithoutCurrencyCode);`

---

### Codeunit 57.GetCaptionWithVATInfo

- Depth: 2
- Call path: Page 135 → Codeunit 57.GetInvoiceDiscAmountWithVATCaption → Codeunit 57.GetCaptionWithVATInfo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (IncludesVAT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit57.txt:261` — `EXIT('2,1,' + CaptionWithoutVATInfo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit57.txt:263` — `EXIT('2,0,' + CaptionWithoutVATInfo);`

---

### Table 98.GetCurrencyCode

- Depth: 3
- Call path: Page 135 → Codeunit 57.GetTotalExclVATCaption → Codeunit 57.GetCaptionWithCurrencyCode → Table 98.GetCurrencyCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — CASE (CurrencyCode) = '' (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table98.txt:473` — `EXIT("LCY Code");`
- **exit** — CASE (CurrencyCode) = "LCY Code" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table98.txt:475` — `EXIT('');`
- **exit** — CASE (CurrencyCode) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table98.txt:477` — `EXIT(CurrencyCode);`

---

## 4. Condition-to-data lineage

### Page 135.ShowItemReturnRcptLines

IF condition: NOT (Type IN [Type::Item,Type::"Charge (Item)"])
- Source: Page135.txt:261
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Type::Charge (Item) - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.CalculatePostedSalesCreditMemoTotals

IF condition: SalesCrMemoHeader.GET(SalesCrMemoLine."Document No.")
- Source: Codeunit57.txt:38
- Table field references:
  - SalesCrMemoLine -> Table 115 (Sales Cr.Memo Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesCrMemoLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.GetCaptionWithCurrencyCode

IF condition: CurrencyCode = ''
- Source: Codeunit57.txt:246
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode <> ''
- Source: Codeunit57.txt:252
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - CurrencyCode := GLSetup.GetCurrencyCode(CurrencyCode) (source line 248)
      - Depends on CurrencyCode assigned GLSetup.GetCurrencyCode(CurrencyCode) at line 248
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.GetCaptionWithVATInfo

IF condition: IncludesVAT
- Source: Codeunit57.txt:260
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IncludesVAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 98.GetCurrencyCode

CASE condition: CurrencyCode
- Source: Table98.txt:471
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 263 — Intrastat Jnl. Line | DELETEALL | 1 | 0 |
| Table 365 — Analysis View Entry | DELETEALL | 1 | 0 |
| Table 366 — Analysis View Budget Entry | DELETEALL | 1 | 0 |
| Table 363 — Analysis View | MODIFY | 2 | 0 |
| Table 50049 — Handheld Login | MODIFYALL | 1 | 1 |
| Table 112 — Sales Invoice Header | READ | 4 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 2 | 0 |
| Table 122 — Purch. Inv. Header | READ | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 169 — Job Ledger Entry | READ | 1 | 0 |
| Table 17 — G/L Entry | READ | 1 | 0 |
| Table 203 — Res. Ledger Entry | READ | 1 | 0 |
| Table 262 — Intrastat Jnl. Batch | READ | 4 | 0 |
| Table 263 — Intrastat Jnl. Line | READ | 2 | 0 |
| Table 313 — Inventory Setup | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 1 | 0 |
| Table 320 — Tax Jurisdiction | READ | 6 | 0 |
| Table 325 — VAT Posting Setup | READ | 6 | 0 |
| Table 36 — Sales Header | READ | 5 | 0 |
| Table 363 — Analysis View | READ | 2 | 0 |
| Table 365 — Analysis View Entry | READ | 1 | 0 |
| Table 366 — Analysis View Budget Entry | READ | 1 | 0 |
| Table 37 — Sales Line | READ | 3 | 0 |
| Table 38 — Purchase Header | READ | 5 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 50003 — Proforma Inv. Header | READ | 2 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | READ | 4 | 1 |
| Table 5601 — FA Ledger Entry | READ | 1 | 0 |
| Table 5625 — Maintenance Ledger Entry | READ | 1 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 1222 — Posting Exch. Def | RELATION | 1 | 0 |
| Table 232 — Gen. Journal Batch | RELATION | 1 | 1 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 14 | 0 |
| Table 349 — Dimension Value | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 80 — Gen. Journal Template | RELATION | 1 | 1 |
| Table 115 — Sales Cr.Memo Line | SOURCE | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 2 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 1 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 1 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 17 — G/L Entry | VAR | 1 | 0 |
| Table 203 — Res. Ledger Entry | VAR | 1 | 0 |
| Table 262 — Intrastat Jnl. Batch | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 2 | 0 |
| Table 32 — Item Ledger Entry | VAR | 1 | 0 |
| Table 320 — Tax Jurisdiction | VAR | 1 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 6 | 0 |
| Table 363 — Analysis View | VAR | 1 | 0 |
| Table 365 — Analysis View Entry | VAR | 1 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 5 | 0 |
| Table 38 — Purchase Header | VAR | 6 | 0 |
| Table 39 — Purchase Line | VAR | 5 | 0 |
| Table 50003 — Proforma Inv. Header | VAR | 1 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 1 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 50049 — Handheld Login | VAR | 1 | 1 |
| Table 5601 — FA Ledger Entry | VAR | 1 | 0 |
| Table 5625 — Maintenance Ledger Entry | VAR | 1 | 0 |
| Table 5629 — Ins. Coverage Ledger Entry | VAR | 1 | 0 |
| Table 5814 — Inventory Period | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 263 — Intrastat Jnl. Line | WRITE | 1 | 0 |
| Table 363 — Analysis View | WRITE | 2 | 0 |
| Table 365 — Analysis View Entry | WRITE | 1 | 0 |
| Table 366 — Analysis View Budget Entry | WRITE | 1 | 0 |
| Table 50049 — Handheld Login | WRITE | 1 | 1 |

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

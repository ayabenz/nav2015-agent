# NAV Business Process: Page 133

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 133`
- Maximum call depth: `2`
- Procedures discovered: `7`
- CALL edges: `9`
- Procedures with condition analysis: `7`
- Table metadata loaded: `17`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 7 |
| Call edges | 9 |
| Tables referenced | 17 |
| Unresolved call targets | 0 |
| Table usage READ | 33 |
| Table usage VAR | 35 |
| Source effect exit | 8 |
| Source effect record_calculation | 1 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Codeunit 57.CalculatePostedSalesInvoiceTotals

- Depth: 1
- Call path: Page 133 → Codeunit 57.CalculatePostedSalesInvoiceTotals
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 112 | READ | 2 |
| Table 50043 | READ | 2 |

**Source-level effects by branch**

- **record_calculation** — IF (SalesInvoiceHeader.GET(SalesInvoiceLine."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:31` — `SalesInvoiceHeader.CALCFIELDS(Amount,"Amount Including VAT","Invoice Discount Amount");`

---

### Codeunit 57.GetInvoiceDiscAmountWithVATCaption

- Depth: 1
- Call path: Page 133 → Codeunit 57.GetInvoiceDiscAmountWithVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:268` — `EXIT(GetCaptionWithVATInfo(InvoiceDiscountAmountLbl,IncludesVAT));`

---

### Codeunit 57.GetTotalExclVATCaption

- Depth: 1
- Call path: Page 133 → Codeunit 57.GetTotalExclVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:239` — `EXIT(GetCaptionWithCurrencyCode(TotalAmountExclVATLbl,CurrencyCode));`

---

### Codeunit 57.GetTotalInclVATCaption

- Depth: 1
- Call path: Page 133 → Codeunit 57.GetTotalInclVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:234` — `EXIT(GetCaptionWithCurrencyCode(TotalAmountInclVatLbl,CurrencyCode));`

---

### Codeunit 57.GetTotalVATCaption

- Depth: 1
- Call path: Page 133 → Codeunit 57.GetTotalVATCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:229` — `EXIT(GetCaptionWithCurrencyCode(TotalVATLbl,CurrencyCode));`

---

### Codeunit 57.GetCaptionWithCurrencyCode

- Depth: 2
- Call path: Page 133 → Codeunit 57.GetTotalExclVATCaption → Codeunit 57.GetCaptionWithCurrencyCode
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
  - Evidence: `AllObjects.txt:247` — `GLSetup.GET;`
- **exit** — IF (CurrencyCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:253` — `EXIT('3,' + CaptionWithoutCurrencyCode + STRSUBSTNO(' (%1)',CurrencyCode));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:255` — `EXIT('3,' + CaptionWithoutCurrencyCode);`

---

### Codeunit 57.GetCaptionWithVATInfo

- Depth: 2
- Call path: Page 133 → Codeunit 57.GetInvoiceDiscAmountWithVATCaption → Codeunit 57.GetCaptionWithVATInfo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (IncludesVAT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:261` — `EXIT('2,1,' + CaptionWithoutVATInfo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:263` — `EXIT('2,0,' + CaptionWithoutVATInfo);`

---

## 4. Condition-to-data lineage

### Codeunit 57.CalculatePostedSalesInvoiceTotals

IF condition: SalesInvoiceHeader.GET(SalesInvoiceLine."Document No.")
- Source: AllObjects.txt:30
- Table field references:
  - SalesInvoiceLine -> Table 113 (Sales Invoice Line).Document No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesInvoiceLine."Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.GetCaptionWithCurrencyCode

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:246
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode <> ''
- Source: AllObjects.txt:252
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyCode = '') = True
    - CurrencyCode := GLSetup.GetCurrencyCode(CurrencyCode) (source line 248)
      - Depends on CurrencyCode assigned GLSetup.GetCurrencyCode(CurrencyCode) at line 248
  - Incoming path 2: IF (CurrencyCode = '') = False
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 57.GetCaptionWithVATInfo

IF condition: IncludesVAT
- Source: AllObjects.txt:260
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IncludesVAT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 112 — Sales Invoice Header | READ | 4 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 2 | 0 |
| Table 122 — Purch. Inv. Header | READ | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 2 | 0 |
| Table 36 — Sales Header | READ | 5 | 0 |
| Table 37 — Sales Line | READ | 3 | 0 |
| Table 38 — Purchase Header | READ | 5 | 0 |
| Table 39 — Purchase Line | READ | 3 | 0 |
| Table 50003 — Proforma Inv. Header | READ | 2 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | READ | 4 | 1 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 1 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 6 | 0 |
| Table 37 — Sales Line | VAR | 5 | 0 |
| Table 38 — Purchase Header | VAR | 6 | 0 |
| Table 39 — Purchase Line | VAR | 5 | 0 |
| Table 50003 — Proforma Inv. Header | VAR | 1 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 1 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |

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

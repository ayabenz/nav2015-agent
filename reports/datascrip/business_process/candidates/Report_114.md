# NAV Business Process: Report 114

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 114`
- Maximum call depth: `2`
- Procedures discovered: `2`
- CALL edges: `2`
- Procedures with condition analysis: `2`
- Table metadata loaded: `30`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 2 |
| Call edges | 2 |
| Tables referenced | 41 |
| Unresolved call targets | 0 |
| Table usage READ | 72 |
| Table usage REF | 11 |
| Table usage VAR | 85 |
| Source effect exit | 2 |
| Source effect record_filter | 5 |

## 3. Procedure call paths

### Codeunit 5836.CalcCustLedgActualCostLCY

- Depth: 1
- Call path: Report 114 → Codeunit 5836.CalcCustLedgActualCostLCY
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5802 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:911` — `ValueEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:912` — `ValueEntry.SETRANGE("Document No.","Document No.");`
- **record_filter** — IF ("Document Type" = "Document Type"::Invoice) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:914-917` — `ValueEntry.SETFILTER(
            "Document Type",
            '%1|%2',
            ValueEntry."Document Type"::"Sales Invoice",ValueEntry."Document Type"::"Service Invoice")`
- **record_filter** — IF ("Document Type" = "Document Type"::Invoice) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:919-922` — `ValueEntry.SETFILTER(
            "Document Type",
            '%1|%2',
            ValueEntry."Document Type"::"Sales Credit Memo",ValueEntry."Document Type"::"Service Credit Memo");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:923` — `ValueEntry.SETFILTER("Entry Type",'<> %1',ValueEntry."Entry Type"::Revaluation);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:924` — `EXIT(SumValueEntriesCostAmt(ValueEntry));`

---

### Codeunit 5836.SumValueEntriesCostAmt

- Depth: 2
- Call path: Report 114 → Codeunit 5836.CalcCustLedgActualCostLCY → Codeunit 5836.SumValueEntriesCostAmt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:966` — `EXIT(CostAmt);`

---

## 4. Condition-to-data lineage

### Codeunit 5836.CalcCustLedgActualCostLCY

IF condition: "Document Type" = "Document Type"::Invoice
- Source: Codeunit5836.txt:913
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 156 — Resource | READ | 1 | 0 |
| Table 27 — Item | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 8 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 5407 — Prod. Order Component | READ | 6 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 10 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 9 | 0 |
| Table 5802 — Value Entry | READ | 19 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 99000754 — Work Center | READ | 6 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000764 — Routing Line | READ | 7 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 1 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 2 | 0 |
| Table 27 — Item | VAR | 2 | 0 |
| Table 32 — Item Ledger Entry | VAR | 10 | 0 |
| Table 37 — Sales Line | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 5405 — Production Order | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 9 | 0 |
| Table 5407 — Prod. Order Component | VAR | 2 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 5 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 13 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 5 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 1 | 0 |
| Table 6661 — Return Receipt Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 6 | 0 |
| Table 99000758 — Machine Center | VAR | 2 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000772 — Production BOM Line | VAR | 1 | 0 |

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

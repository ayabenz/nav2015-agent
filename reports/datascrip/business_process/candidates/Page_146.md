# NAV Business Process: Page 146

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 146`
- Maximum call depth: `5`
- Procedures discovered: `1`
- CALL edges: `1`
- Procedures with condition analysis: `1`
- Table metadata loaded: `38`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 1 |
| Call edges | 1 |
| Tables referenced | 38 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 1 |
| Table usage READ | 9 |
| Table usage REF | 1 |
| Table usage RELATION | 52 |
| Table usage VAR | 4 |
| Table usage WRITE | 1 |
| Source effect object_run | 1 |
| Source effect record_filter | 2 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Table 122.PrintRecords

- Depth: 1
- Call path: Page 146 → Table 122.PrintRecords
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
  - Evidence: `Table122.txt:332` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"P.Invoice");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table122.txt:333` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table122.txt:334` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table122.txt:335-336` — `REPEAT
          REPORT.RUNMODAL(ReportSelection."Report ID",ShowRequestForm,FALSE,PurchInvHeader);`

---

## 4. Condition-to-data lineage

No parsed IF/CASE conditions with provenance metadata were available in this trace.

This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 43 — Purch. Comment Line | DELETEALL | 1 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 3 | 0 |
| Table 43 — Purch. Comment Line | READ | 2 | 0 |
| Table 77 — Report Selections | READ | 4 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 1 | 0 |
| Table 15 — G/L Account | RELATION | 1 | 0 |
| Table 18 — Customer | RELATION | 3 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
| Table 222 — Ship-to Address | RELATION | 1 | 0 |
| Table 224 — Order Address | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 6 | 0 |
| Table 23 — Vendor | RELATION | 4 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 25 — Vendor Ledger Entry | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 270 — Bank Account | RELATION | 1 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 4 | 0 |
| Table 318 — Tax Area | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 2 | 0 |
| Table 349 — Dimension Value | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 50071 — General Dimension | RELATION | 1 | 1 |
| Table 5050 — Contact | RELATION | 2 | 0 |
| Table 5071 — Campaign | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | VAR | 1 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 1 | 0 |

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

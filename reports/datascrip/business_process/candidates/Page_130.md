# NAV Business Process: Page 130

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 130`
- Maximum call depth: `5`
- Procedures discovered: `4`
- CALL edges: `4`
- Procedures with condition analysis: `4`
- Table metadata loaded: `44`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 4 |
| Call edges | 4 |
| Tables referenced | 44 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 1 |
| Table usage MODIFY | 6 |
| Table usage READ | 31 |
| Table usage REF | 1 |
| Table usage RELATION | 53 |
| Table usage SOURCE | 2 |
| Table usage VAR | 18 |
| Table usage WRITE | 8 |
| Source effect exit | 1 |
| Source effect object_run | 2 |
| Source effect record_filter | 9 |
| Source effect record_lookup | 1 |
| Source effect record_write | 3 |

## 3. Procedure call paths

### Codeunit 50000.FBCancel

- Depth: 1
- Call path: Page 130 → Codeunit 50000.FBCancel
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | MODIFY | 1 |
| Table 111 | MODIFY | 1 |
| Table 37 | MODIFY | 1 |
| Table 111 | READ | 3 |
| Table 37 | READ | 4 |
| Table 110 | WRITE | 1 |
| Table 111 | WRITE | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50000.txt:62` — `TableSSH.RESET;`
- **exit** — IF (SalesShptHeader."Delivery Status" = TableSSH."Delivery Status"::"Feedback Cancel") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50000.txt:67` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50000.txt:71` — `SalesShptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50000.txt:72` — `SalesShptLine.SETRANGE("Document No.",TableSSH."No.");`
- **record_filter** — IF (SalesShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50000.txt:74` — `SalesLine.RESET;`
- **record_write** — IF (SalesShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50000.txt:78` — `SalesShptLine.MODIFY;`
- **record_filter** — IF (SalesShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50000.txt:79` — `SalesLine.SETRANGE(SalesLine."Document Type",SalesLine."Document Type"::Order);`
- **record_filter** — IF (SalesShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50000.txt:80` — `SalesLine.SETRANGE("Document No.",SalesShptLine."Order No.");`
- **record_filter** — IF (SalesShptLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50000.txt:81` — `SalesLine.SETRANGE("Line No.",SalesShptLine."Line No.");`
- **record_write** — IF (SalesShptLine.FIND('-')) THEN → IF (SalesLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50000.txt:85` — `SalesLine.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50000.txt:95` — `TableSSH.MODIFY;`

---

### Page 659.Setfilters

- Depth: 1
- Call path: Page 130 → Page 659.Setfilters
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 110.PrintRecords

- Depth: 1
- Call path: Page 130 → Table 110.PrintRecords
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 77 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table110.txt:404` — `ReportSelection.SETRANGE(Usage,ReportSelection.Usage::"SM.Contract");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table110.txt:405` — `ReportSelection.SETFILTER("Report ID",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table110.txt:406` — `ReportSelection.FIND('-');`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table110.txt:407-408` — `REPEAT
          REPORT.RUNMODAL(ReportSelection."Report ID",ShowRequestForm,FALSE,SalesShptHeader);`

---

### Table 780.Print

- Depth: 1
- Call path: Page 130 → Table 780.Print
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table780.txt:92` — `REPORT.RUNMODAL(REPORT::"Certificate of Supply",TRUE,FALSE,Rec);`

---

## 4. Condition-to-data lineage

### Codeunit 50000.FBCancel

IF condition: SalesShptHeader."Delivery Status" = TableSSH."Delivery Status"::"Feedback Cancel"
- Source: Codeunit50000.txt:65
- Table field references:
  - SalesShptHeader -> Table 110 (Sales Shipment Header).Delivery Status [Field 50014, Option]
  - TableSSH -> Table 110 (Sales Shipment Header).Delivery Status [Field 50014, Option]
- Option member: Delivery Status::Feedback Cancel - resolved; allowed values: Delivery, Feedback, Feedback Cancel
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesShptHeader."Delivery Status", TableSSH."Delivery Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesShptLine.FIND('-')
- Source: Codeunit50000.txt:73
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptHeader."Delivery Status" = TableSSH."Delivery Status"::"Feedback Cancel") = True
  - Incoming path 2: IF (SalesShptHeader."Delivery Status" = TableSSH."Delivery Status"::"Feedback Cancel") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FIND('-')
- Source: Codeunit50000.txt:82
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesShptHeader."Delivery Status" = TableSSH."Delivery Status"::"Feedback Cancel") = True -> IF (SalesShptLine.FIND('-')) = True
  - Incoming path 2: IF (SalesShptHeader."Delivery Status" = TableSSH."Delivery Status"::"Feedback Cancel") = False -> IF (SalesShptLine.FIND('-')) = True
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 780 — Certificate of Supply | DELETE | 1 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 1 | 0 |
| Table 110 — Sales Shipment Header | MODIFY | 2 | 1 |
| Table 111 — Sales Shipment Line | MODIFY | 2 | 1 |
| Table 37 — Sales Line | MODIFY | 2 | 1 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 9 | 1 |
| Table 21 — Cust. Ledger Entry | READ | 3 | 0 |
| Table 291 — Shipping Agent | READ | 1 | 0 |
| Table 37 — Sales Line | READ | 8 | 1 |
| Table 44 — Sales Comment Line | READ | 2 | 0 |
| Table 5990 — Service Shipment Header | READ | 1 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 77 — Report Selections | READ | 4 | 0 |
| Table 780 — Certificate of Supply | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 1 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 1 | 0 |
| Table 15 — G/L Account | RELATION | 1 | 0 |
| Table 18 — Customer | RELATION | 4 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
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
| Table 308 — No. Series | RELATION | 2 | 0 |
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
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 5990 — Service Shipment Header | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 6650 — Return Shipment Header | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 110 — Sales Shipment Header | SOURCE | 1 | 1 |
| Table 456 — Posted Approval Entry | SOURCE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 6 | 1 |
| Table 111 — Sales Shipment Line | VAR | 2 | 1 |
| Table 21 — Cust. Ledger Entry | VAR | 1 | 0 |
| Table 291 — Shipping Agent | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 1 | 1 |
| Table 44 — Sales Comment Line | VAR | 1 | 0 |
| Table 5990 — Service Shipment Header | VAR | 2 | 0 |
| Table 6650 — Return Shipment Header | VAR | 2 | 0 |
| Table 77 — Report Selections | VAR | 1 | 0 |
| Table 780 — Certificate of Supply | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | WRITE | 2 | 1 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 1 |
| Table 37 — Sales Line | WRITE | 2 | 1 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
| Table 780 — Certificate of Supply | WRITE | 1 | 0 |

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

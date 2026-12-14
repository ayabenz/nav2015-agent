# NAV Business Process: Codeunit 50000

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50000`
- Maximum call depth: `5`
- Procedures discovered: `1`
- CALL edges: `0`
- Procedures with condition analysis: `1`
- Table metadata loaded: `3`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 1 |
| Call edges | 0 |
| Tables referenced | 3 |
| Unresolved call targets | 0 |
| Table usage MODIFY | 6 |
| Table usage READ | 14 |
| Table usage SOURCE | 1 |
| Table usage VAR | 5 |
| Table usage WRITE | 6 |
| Source effect exit | 1 |
| Source effect record_filter | 7 |
| Source effect record_write | 3 |

## 3. Procedure call paths

### Codeunit 50000.FBCancel

- Depth: 0
- Call path: Codeunit 50000.FBCancel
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | MODIFY | 2 | 1 |
| Table 111 — Sales Shipment Line | MODIFY | 2 | 1 |
| Table 37 — Sales Line | MODIFY | 2 | 1 |
| Table 111 — Sales Shipment Line | READ | 6 | 1 |
| Table 37 — Sales Line | READ | 8 | 1 |
| Table 110 — Sales Shipment Header | SOURCE | 1 | 1 |
| Table 110 — Sales Shipment Header | VAR | 3 | 1 |
| Table 111 — Sales Shipment Line | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 1 | 1 |
| Table 110 — Sales Shipment Header | WRITE | 2 | 1 |
| Table 111 — Sales Shipment Line | WRITE | 2 | 1 |
| Table 37 — Sales Line | WRITE | 2 | 1 |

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

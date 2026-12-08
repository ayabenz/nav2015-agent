# NAV Business Process: Page 131

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 131`
- Maximum call depth: `2`
- Procedures discovered: `7`
- CALL edges: `7`
- Procedures with condition analysis: `7`
- Table metadata loaded: `21`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 7 |
| Call edges | 7 |
| Tables referenced | 22 |
| Unresolved call targets | 0 |
| Table usage READ | 154 |
| Table usage REF | 39 |
| Table usage SOURCE | 2 |
| Table usage VAR | 73 |
| Source effect exit | 1 |
| Source effect object_run | 1 |
| Source effect record_calculation | 1 |
| Source effect record_filter | 1 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Page 131.ShowItemSalesInvLines

- Depth: 0
- Call path: Page 131.ShowItemSalesInvLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 131.ShowTracking

- Depth: 0
- Call path: Page 131.ShowTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 111 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("Item Shpt. Entry No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page131.txt:203` — `ItemLedgEntry.GET("Item Shpt. Entry No.");`

---

### Page 131.UndoShipmentPosting

- Depth: 0
- Call path: Page 131.UndoShipmentPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page131.txt:218` — `CODEUNIT.RUN(CODEUNIT::"Undo Sales Shipment Line",SalesShptLine);`

---

### Page 99000822.SetItemLedgEntry

- Depth: 1
- Call path: Page 131.ShowTracking → Page 99000822.SetItemLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 99000822.SetMultipleItemLedgEntries

- Depth: 1
- Call path: Page 131.ShowTracking → Page 99000822.SetMultipleItemLedgEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page99000822.txt:311` — `TempItemLedgEntry.CALCSUMS(TempItemLedgEntry."Remaining Quantity");`

---

### Codeunit 99000778.SetItemLedgEntry

- Depth: 2
- Call path: Page 131.ShowTracking → Page 99000822.SetItemLedgEntry → Codeunit 99000778.SetItemLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000778.SetMultipleItemLedgEntries

- Depth: 2
- Call path: Page 131.ShowTracking → Page 99000822.SetMultipleItemLedgEntries → Codeunit 99000778.SetMultipleItemLedgEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000778.txt:268` — `TempItemLedgEntry.SETFILTER("Remaining Quantity",'<>%1',0);`
- **exit** — IF (NOT TempItemLedgEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000778.txt:270` — `EXIT;`

---

## 4. Condition-to-data lineage

### Page 131.ShowTracking

IF condition: "Item Shpt. Entry No." <> 0
- Source: Page131.txt:202
- Table field references:
  - Rec -> Table 111 (Sales Shipment Line).Item Shpt. Entry No. [Field 39, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000778.SetMultipleItemLedgEntries

IF condition: NOT TempItemLedgEntry.FIND('-')
- Source: Codeunit99000778.txt:269
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 4 | 0 |
| Table 1020 — Job Usage Link | READ | 5 | 0 |
| Table 111 — Sales Shipment Line | READ | 5 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 5 | 0 |
| Table 169 — Job Ledger Entry | READ | 1 | 0 |
| Table 246 — Requisition Line | READ | 5 | 0 |
| Table 27 — Item | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 64 | 0 |
| Table 337 — Reservation Entry | READ | 37 | 0 |
| Table 339 — Item Application Entry | READ | 10 | 0 |
| Table 37 — Sales Line | READ | 1 | 0 |
| Table 39 — Purchase Line | READ | 1 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 5 | 0 |
| Table 83 — Item Journal Line | READ | 1 | 0 |
| Table 900 — Assembly Header | READ | 1 | 0 |
| Table 901 — Assembly Line | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 2 | 0 |
| Table 1003 — Job Planning Line | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 1 | 0 |
| Table 246 — Requisition Line | REF | 6 | 0 |
| Table 32 — Item Ledger Entry | REF | 4 | 0 |
| Table 37 — Sales Line | REF | 2 | 0 |
| Table 39 — Purchase Line | REF | 2 | 0 |
| Table 5406 — Prod. Order Line | REF | 5 | 0 |
| Table 5407 — Prod. Order Component | REF | 5 | 0 |
| Table 5741 — Transfer Line | REF | 2 | 0 |
| Table 5902 — Service Line | REF | 2 | 0 |
| Table 83 — Item Journal Line | REF | 1 | 0 |
| Table 900 — Assembly Header | REF | 1 | 0 |
| Table 901 — Assembly Line | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 4 | 0 |
| Table 111 — Sales Shipment Line | SOURCE | 1 | 0 |
| Table 99000799 — Order Tracking Entry | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 3 | 0 |
| Table 1020 — Job Usage Link | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 1 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 5 | 0 |
| Table 27 — Item | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 11 | 0 |
| Table 337 — Reservation Entry | VAR | 16 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 3 | 0 |
| Table 5406 — Prod. Order Line | VAR | 3 | 0 |
| Table 5407 — Prod. Order Component | VAR | 3 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 1 | 0 |
| Table 900 — Assembly Header | VAR | 3 | 0 |
| Table 901 — Assembly Line | VAR | 3 | 0 |
| Table 99000799 — Order Tracking Entry | VAR | 4 | 0 |
| Table 99000829 — Planning Component | VAR | 4 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Page 131.ShowTracking | MODIFIED_STANDARD | Page 99000822.SetItemLedgEntry | STANDARD_UNCHANGED |
| Page 131.ShowTracking | MODIFIED_STANDARD | Page 99000822.SetMultipleItemLedgEntries | STANDARD_UNCHANGED |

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

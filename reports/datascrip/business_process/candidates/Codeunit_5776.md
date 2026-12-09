# NAV Business Process: Codeunit 5776

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5776`
- Maximum call depth: `2`
- Procedures discovered: `16`
- CALL edges: `7`
- Procedures with condition analysis: `16`
- Table metadata loaded: `9`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 16 |
| Call edges | 7 |
| Tables referenced | 8 |
| Unresolved call targets | 0 |
| Table usage READ | 12 |
| Table usage SOURCE | 13 |
| Table usage VAR | 12 |
| Source effect object_run | 4 |
| Source effect record_filter | 10 |

## 3. Procedure call paths

### Codeunit 5776.PrintInvtMovementHeader

- Depth: 0
- Call path: Codeunit 5776.PrintInvtMovementHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:92` — `WhseActivHeader.SETRANGE("No.",WhseActivHeader."No.");`

---

### Codeunit 5776.PrintInvtPickHeader

- Depth: 0
- Call path: Codeunit 5776.PrintInvtPickHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:68` — `WhseActivHeader.SETRANGE("No.",WhseActivHeader."No.");`

---

### Codeunit 5776.PrintInvtPutAwayHeader

- Depth: 0
- Call path: Codeunit 5776.PrintInvtPutAwayHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:80` — `WhseActivHeader.SETRANGE("No.",WhseActivHeader."No.");`

---

### Codeunit 5776.PrintMovementHeader

- Depth: 0
- Call path: Codeunit 5776.PrintMovementHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:58` — `WhseActivHeader.SETRANGE("No.",WhseActivHeader."No.");`

---

### Codeunit 5776.PrintPickHeader

- Depth: 0
- Call path: Codeunit 5776.PrintPickHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:31` — `WhseActivHeader.SETRANGE("No.",WhseActivHeader."No.");`

---

### Codeunit 5776.PrintPostedRcptHeader

- Depth: 0
- Call path: Codeunit 5776.PrintPostedRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7318 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:108` — `PostedRcptHeader.SETRANGE("No.",PostedRcptHeader."No.");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:109` — `REPORT.RUN(REPORT::"Whse. - Posted Receipt",TRUE,FALSE,PostedRcptHeader);`

---

### Codeunit 5776.PrintPostedShptHeader

- Depth: 0
- Call path: Codeunit 5776.PrintPostedShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7322 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:120` — `PostedShptHeader.SETRANGE("No.",PostedShptHeader."No.");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:121` — `REPORT.RUN(REPORT::"Whse. - Posted Shipment",TRUE,FALSE,PostedShptHeader);`

---

### Codeunit 5776.PrintPutAwayHeader

- Depth: 0
- Call path: Codeunit 5776.PrintPutAwayHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:48` — `WhseActivHeader.SETRANGE("No.",WhseActivHeader."No.");`

---

### Codeunit 5776.PrintRcptHeader

- Depth: 0
- Call path: Codeunit 5776.PrintRcptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7316 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:102` — `RcptHeader.SETRANGE("No.",RcptHeader."No.");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:103` — `REPORT.RUN(REPORT::"Whse. - Receipt",TRUE,FALSE,RcptHeader);`

---

### Codeunit 5776.PrintShptHeader

- Depth: 0
- Call path: Codeunit 5776.PrintShptHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7320 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:114` — `ShptHeader.SETRANGE("No.",ShptHeader."No.");`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5776.txt:115` — `REPORT.RUN(REPORT::"Whse. - Shipment",TRUE,FALSE,ShptHeader);`

---

### Report 5751.SetBreakbulkFilter

- Depth: 1
- Call path: Codeunit 5776.PrintInvtPutAwayHeader → Report 5751.SetBreakbulkFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5751.SetInventory

- Depth: 1
- Call path: Codeunit 5776.PrintInvtPutAwayHeader → Report 5751.SetInventory
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5752.SetBreakbulkFilter

- Depth: 1
- Call path: Codeunit 5776.PrintInvtPickHeader → Report 5752.SetBreakbulkFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5752.SetInventory

- Depth: 1
- Call path: Codeunit 5776.PrintInvtPickHeader → Report 5752.SetInventory
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 7301.SetBreakbulkFilter

- Depth: 1
- Call path: Codeunit 5776.PrintInvtMovementHeader → Report 7301.SetBreakbulkFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 7301.SetInventory

- Depth: 1
- Call path: Codeunit 5776.PrintInvtMovementHeader → Report 7301.SetInventory
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

No parsed IF/CASE conditions with provenance metadata were available in this trace.

This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 14 — Location | READ | 2 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 6 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | READ | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 1 | 0 |
| Table 7322 — Posted Whse. Shipment Header | READ | 1 | 0 |
| Table 5766 — Warehouse Activity Header | SOURCE | 3 | 0 |
| Table 5767 — Warehouse Activity Line | SOURCE | 9 | 0 |
| Table 5770 — Warehouse Comment Line | SOURCE | 1 | 1 |
| Table 14 — Location | VAR | 2 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 1 | 0 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5776.PrintInvtPickHeader | MODIFIED_STANDARD | Report 5752.SetBreakbulkFilter | STANDARD_UNCHANGED |
| Codeunit 5776.PrintInvtPickHeader | MODIFIED_STANDARD | Report 5752.SetInventory | STANDARD_UNCHANGED |
| Codeunit 5776.PrintInvtPutAwayHeader | MODIFIED_STANDARD | Report 5751.SetBreakbulkFilter | STANDARD_UNCHANGED |
| Codeunit 5776.PrintInvtPutAwayHeader | MODIFIED_STANDARD | Report 5751.SetInventory | STANDARD_UNCHANGED |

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

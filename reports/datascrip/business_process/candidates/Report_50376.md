# NAV Business Process: Report 50376

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50376`
- Maximum call depth: `5`
- Procedures discovered: `6`
- CALL edges: `3`
- Procedures with condition analysis: `6`
- Table metadata loaded: `5`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 6 |
| Call edges | 3 |
| Tables referenced | 5 |
| Unresolved call targets | 0 |
| Table usage READ | 30 |
| Table usage SOURCE | 2 |
| Table usage VAR | 4 |
| Source effect exit | 3 |
| Source effect record_filter | 7 |

## 3. Procedure call paths

### Report 50376.AssignAmounts

- Depth: 0
- Call path: Report 50376.AssignAmounts
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50376.GetOutboundItemEntry

- Depth: 0
- Call path: Report 50376.GetOutboundItemEntry
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 6 |
| Table 339 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50376.txt:440` — `ItemApplnEntry.SETCURRENTKEY("Item Ledger Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50376.txt:441` — `ItemApplnEntry.SETRANGE("Item Ledger Entry No.",ItemLedgerEntryNo);`
- **exit** — IF (NOT ItemApplnEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50376.txt:443` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50376.txt:445` — `ItemLedgEntry.SETRANGE("Item No.",Item."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50376.txt:446` — `ItemLedgEntry.SETFILTER("Variant Code",Item.GETFILTER("Variant Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50376.txt:447` — `ItemLedgEntry.SETFILTER("Location Code",Item.GETFILTER("Location Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50376.txt:448` — `ItemLedgEntry.SETFILTER("Global Dimension 1 Code",Item.GETFILTER("Global Dimension 1 Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50376.txt:449` — `ItemLedgEntry.SETFILTER("Global Dimension 2 Code",Item.GETFILTER("Global Dimension 2 Filter"));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50376.txt:451` — `EXIT(NOT ItemLedgEntry.FIND);`

---

### Report 50376.GetUrlForReportDrilldown

- Depth: 0
- Call path: Report 50376.GetUrlForReportDrilldown
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50376.txt:478-479` — `EXIT(GETURL(CLIENTTYPE::Current,COMPANYNAME,OBJECTTYPE::Report,REPORT::"Invt. Valuation - Cost Spec.") +
        STRSUBSTNO('&filter=Item.Field1:%1',ItemNumber));`

---

### Report 50376.InitializeRequest

- Depth: 0
- Call path: Report 50376.InitializeRequest
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50376.SetEndDate

- Depth: 0
- Call path: Report 50376.SetEndDate
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50376.SetStartDate

- Depth: 0
- Call path: Report 50376.SetStartDate
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Report 50376.GetOutboundItemEntry

IF condition: NOT ItemApplnEntry.FINDFIRST
- Source: Report50376.txt:442
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemApplnEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 32 — Item Ledger Entry | READ | 6 | 1 |
| Table 339 — Item Application Entry | READ | 3 | 1 |
| Table 5802 — Value Entry | READ | 21 | 1 |
| Table 14 — Location | SOURCE | 1 | 1 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 1 |
| Table 339 — Item Application Entry | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 2 | 1 |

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

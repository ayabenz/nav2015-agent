# NAV Business Process: Report 50140

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50140`
- Maximum call depth: `2`
- Procedures discovered: `1`
- CALL edges: `1`
- Procedures with condition analysis: `1`
- Table metadata loaded: `7`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 1 |
| Call edges | 1 |
| Tables referenced | 6 |
| Unresolved call targets | 0 |
| Table usage READ | 12 |
| Table usage SOURCE | 1 |
| Table usage VAR | 5 |
| Source effect record_filter | 6 |
| Source effect record_write | 3 |

## 3. Procedure call paths

### Report 50140.GenerateDetail

- Depth: 0
- Call path: Report 50140.GenerateDetail
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50026 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50140.txt:212` — `tmpAPT.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50140.txt:213` — `tmpAPT.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50140.txt:217` — `tPL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50140.txt:218` — `tPL.SETCURRENTKEY("No.", "No. Karton");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50140.txt:219` — `tPL.SETRANGE("No.", pDocNo);`
- **record_filter** — IF (tPL.FINDSET(FALSE, FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50140.txt:222-224` — `REPEAT

        tmpAPT.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50140.txt:226` — `tmpAPT.SETRANGE(Text50_4, tPL."No. Karton");`
- **record_write** — IF (tmpAPT.FINDFIRST AND (tPL."No. Karton" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50140.txt:239` — `tmpAPT.INSERT;`
- **record_write** — IF (tmpAPT.FINDFIRST AND (tPL."No. Karton" <> '')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50140.txt:262` — `tmpAPT.INSERT;`

---

## 4. Condition-to-data lineage

### Report 50140.GenerateDetail

IF condition: tPL.FINDSET(FALSE, FALSE)
- Source: Report50140.txt:221
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tmpAPT.FINDFIRST AND (tPL."No. Karton" <> '')
- Source: Report50140.txt:228
- Table field references:
  - tPL -> Table 50026 (Packing List Line).No. Karton [Field 17, Text30]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (tPL.FINDSET(FALSE, FALSE)) = True
    - Unresolved incoming values: tPL."No. Karton"
  - Incoming path 2: IF (tPL.FINDSET(FALSE, FALSE)) = False
    - Unresolved incoming values: tPL."No. Karton"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 50026 — Packing List Line | READ | 4 | 1 |
| Table 5770 — Warehouse Comment Line | READ | 4 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | READ | 2 | 1 |
| Table 7322 — Posted Whse. Shipment Header | READ | 2 | 1 |
| Table 50025 — Packing List Header | SOURCE | 1 | 1 |
| Table 110 — Sales Shipment Header | VAR | 1 | 1 |
| Table 50026 — Packing List Line | VAR | 1 | 1 |
| Table 5770 — Warehouse Comment Line | VAR | 1 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | VAR | 1 | 1 |
| Table 7322 — Posted Whse. Shipment Header | VAR | 1 | 1 |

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

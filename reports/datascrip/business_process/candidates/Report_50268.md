# NAV Business Process: Report 50268

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50268`
- Maximum call depth: `5`
- Procedures discovered: `1`
- CALL edges: `1`
- Procedures with condition analysis: `1`
- Table metadata loaded: `4`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 1 |
| Call edges | 1 |
| Tables referenced | 4 |
| Unresolved call targets | 0 |
| Table usage READ | 27 |
| Table usage SOURCE | 1 |
| Table usage VAR | 4 |
| Source effect record_filter | 10 |

## 3. Procedure call paths

### Report 50268.GetQtyItemJournal

- Depth: 0
- Call path: Report 50268.GetQtyItemJournal
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | READ | 10 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50268.txt:274` — `tmpIJL.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50268.txt:275` — `tmpIJL.SETCURRENTKEY("Journal Template Name","Entry Type","Item No.","Location Code",Owner,"Quantity (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50268.txt:276` — `tmpIJL.SETFILTER("Journal Template Name",'<>%1', 'PHYS. INVE');`
- **record_filter** — IF (PMinusValue) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50268.txt:278` — `tmpIJL.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — IF (PMinusValue) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50268.txt:280` — `tmpIJL.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50268.txt:281` — `tmpIJL.SETFILTER("Entry Type", '=%1', tmpIJL."Entry Type"::"Negative Adjmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50268.txt:282` — `tmpIJL.SETFILTER("Item No.", PItemNo);`
- **record_filter** — IF (POwner <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50268.txt:284` — `tmpIJL.SETFILTER(Owner, POwner);`
- **record_filter** — IF (PLocationCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50268.txt:286` — `tmpIJL.SETFILTER("Location Code", PLocationCode)`
- **record_filter** — IF (PLocationCode <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50268.txt:288` — `tmpIJL.SETRANGE("Location Code");`

---

## 4. Condition-to-data lineage

### Report 50268.GetQtyItemJournal

IF condition: PMinusValue
- Source: Report50268.txt:277
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PMinusValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: POwner <> ''
- Source: Report50268.txt:283
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PMinusValue) = True
    - Unresolved incoming values: POwner
  - Incoming path 2: IF (PMinusValue) = False
    - Unresolved incoming values: POwner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PLocationCode <> ''
- Source: Report50268.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PMinusValue) = True -> IF (POwner <> '') = True
    - Unresolved incoming values: PLocationCode
  - Incoming path 2: IF (PMinusValue) = False -> IF (POwner <> '') = True
    - Unresolved incoming values: PLocationCode
  - Incoming path 3: IF (PMinusValue) = True -> IF (POwner <> '') = False
    - Unresolved incoming values: PLocationCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tmpIJL.CALCSUMS("Quantity (Base)")
- Source: Report50268.txt:289
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PMinusValue) = True -> IF (POwner <> '') = True -> IF (PLocationCode <> '') = True
  - Incoming path 2: IF (PMinusValue) = False -> IF (POwner <> '') = True -> IF (PLocationCode <> '') = True
  - Incoming path 3: IF (PMinusValue) = True -> IF (POwner <> '') = False -> IF (PLocationCode <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PMinusValue
- Source: Report50268.txt:291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PMinusValue) = True -> IF (POwner <> '') = True -> IF (PLocationCode <> '') = True -> IF (tmpIJL.CALCSUMS("Quantity (Base)")) = True
    - Unresolved incoming values: PMinusValue
  - Incoming path 2: IF (PMinusValue) = False -> IF (POwner <> '') = True -> IF (PLocationCode <> '') = True -> IF (tmpIJL.CALCSUMS("Quantity (Base)")) = True
    - Unresolved incoming values: PMinusValue
  - Incoming path 3: IF (PMinusValue) = True -> IF (POwner <> '') = False -> IF (PLocationCode <> '') = True -> IF (tmpIJL.CALCSUMS("Quantity (Base)")) = True
    - Unresolved incoming values: PMinusValue
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 27 — Item | READ | 4 | 1 |
| Table 32 — Item Ledger Entry | READ | 6 | 1 |
| Table 50035 — Ownership Ledger Entry | READ | 7 | 1 |
| Table 83 — Item Journal Line | READ | 10 | 1 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 27 — Item | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 1 |
| Table 50035 — Ownership Ledger Entry | VAR | 1 | 1 |
| Table 83 — Item Journal Line | VAR | 1 | 1 |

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

# NAV Business Process: Report 50135

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50135`
- Maximum call depth: `5`
- Procedures discovered: `2`
- CALL edges: `1`
- Procedures with condition analysis: `2`
- Table metadata loaded: `10`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 2 |
| Call edges | 1 |
| Tables referenced | 10 |
| Unresolved call targets | 0 |
| Table usage READ | 21 |
| Table usage SOURCE | 2 |
| Table usage VAR | 10 |
| Source effect exit | 2 |
| Source effect record_filter | 8 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Report 50135.ExistPurchInvLine

- Depth: 0
- Call path: Report 50135.ExistPurchInvLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 123 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50135.txt:263` — `PurchInvLine.RESET;`
- **record_filter** — IF (ProdGroup <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50135.txt:265` — `PurchInvLine.SETFILTER("Item Category Code",ProdGroup);`
- **record_filter** — IF (SubGroup <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50135.txt:267` — `PurchInvLine.SETFILTER("Product Group Code",SubGroup);`
- **record_filter** — IF (FilterItem <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50135.txt:269` — `PurchInvLine.SETFILTER("No.",FilterItem);`
- **record_filter** — IF (PPostingDate <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50135.txt:272` — `PurchInvLine.SETFILTER("Posting Date",PPostingDate);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50135.txt:274` — `Exist := PurchInvLine.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50135.txt:275` — `EXIT(Exist);`

---

### Report 50135.ExistSubGroup

- Depth: 0
- Call path: Report 50135.ExistSubGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5723 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50135.txt:284` — `tbSubGroup.RESET;`
- **record_filter** — IF (ProdGroup <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50135.txt:286` — `tbSubGroup.SETFILTER("Item Category Code",ProdGroup);`
- **record_filter** — IF (SubGroup <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50135.txt:288` — `tbSubGroup.SETFILTER(Code,SubGroup);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50135.txt:293` — `EXIT(Exist);`

---

## 4. Condition-to-data lineage

### Report 50135.ExistPurchInvLine

IF condition: ProdGroup <> ''
- Source: Report50135.txt:264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdGroup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SubGroup <> ''
- Source: Report50135.txt:266
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdGroup <> '') = True
    - Unresolved incoming values: SubGroup
  - Incoming path 2: IF (ProdGroup <> '') = False
    - Unresolved incoming values: SubGroup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterItem <> ''
- Source: Report50135.txt:268
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdGroup <> '') = True -> IF (SubGroup <> '') = True
    - Unresolved incoming values: FilterItem
  - Incoming path 2: IF (ProdGroup <> '') = False -> IF (SubGroup <> '') = True
    - Unresolved incoming values: FilterItem
  - Incoming path 3: IF (ProdGroup <> '') = True -> IF (SubGroup <> '') = False
    - Unresolved incoming values: FilterItem
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PPostingDate <> ''
- Source: Report50135.txt:271
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdGroup <> '') = True -> IF (SubGroup <> '') = True -> IF (FilterItem <> '') = True
    - Unresolved incoming values: PPostingDate
  - Incoming path 2: IF (ProdGroup <> '') = False -> IF (SubGroup <> '') = True -> IF (FilterItem <> '') = True
    - Unresolved incoming values: PPostingDate
  - Incoming path 3: IF (ProdGroup <> '') = True -> IF (SubGroup <> '') = False -> IF (FilterItem <> '') = True
    - Unresolved incoming values: PPostingDate
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50135.ExistSubGroup

IF condition: ProdGroup <> ''
- Source: Report50135.txt:285
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdGroup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SubGroup <> ''
- Source: Report50135.txt:287
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdGroup <> '') = True
    - Unresolved incoming values: SubGroup
  - Incoming path 2: IF (ProdGroup <> '') = False
    - Unresolved incoming values: SubGroup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: tbSubGroup.FINDFIRST
- Source: Report50135.txt:289
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdGroup <> '') = True -> IF (SubGroup <> '') = True
    - Unresolved incoming values: tbSubGroup.FINDFIRST
  - Incoming path 2: IF (ProdGroup <> '') = False -> IF (SubGroup <> '') = True
    - Unresolved incoming values: tbSubGroup.FINDFIRST
  - Incoming path 3: IF (ProdGroup <> '') = True -> IF (SubGroup <> '') = False
    - Unresolved incoming values: tbSubGroup.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 120 — Purch. Rcpt. Header | READ | 2 | 1 |
| Table 122 — Purch. Inv. Header | READ | 2 | 1 |
| Table 123 — Purch. Inv. Line | READ | 5 | 1 |
| Table 32 — Item Ledger Entry | READ | 1 | 1 |
| Table 5109 — Purchase Header Archive | READ | 2 | 1 |
| Table 5723 — Product Group | READ | 4 | 1 |
| Table 5802 — Value Entry | READ | 2 | 1 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 98 — General Ledger Setup | READ | 1 | 1 |
| Table 123 — Purch. Inv. Line | SOURCE | 1 | 1 |
| Table 5723 — Product Group | SOURCE | 1 | 1 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 1 |
| Table 122 — Purch. Inv. Header | VAR | 1 | 1 |
| Table 123 — Purch. Inv. Line | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 1 |
| Table 38 — Purchase Header | VAR | 1 | 1 |
| Table 5109 — Purchase Header Archive | VAR | 1 | 1 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 1 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 98 — General Ledger Setup | VAR | 1 | 1 |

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

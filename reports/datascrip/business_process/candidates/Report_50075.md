# NAV Business Process: Report 50075

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50075`
- Maximum call depth: `2`
- Procedures discovered: `4`
- CALL edges: `4`
- Procedures with condition analysis: `4`
- Table metadata loaded: `5`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 4 |
| Call edges | 4 |
| Tables referenced | 4 |
| Unresolved call targets | 0 |
| Table usage READ | 42 |
| Table usage SOURCE | 1 |
| Table usage VAR | 4 |

## 3. Procedure call paths

### Report 50075.CreateExcelbook

- Depth: 0
- Call path: Report 50075.CreateExcelbook
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50075.MakeExcelDataBody

- Depth: 0
- Call path: Report 50075.MakeExcelDataBody
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50075.MakeExcelDataHeader

- Depth: 0
- Call path: Report 50075.MakeExcelDataHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50075.MakeExcelInfo

- Depth: 0
- Call path: Report 50075.MakeExcelInfo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Report 50075.MakeExcelInfo

IF condition: Item.GETFILTER("No.") <> ''
- Source: Report50075.txt:475
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Item Category Code") <> ''
- Source: Report50075.txt:481
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GETFILTER("No.") <> '') = True
  - Incoming path 2: IF (Item.GETFILTER("No.") <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Location Filter") <> ''
- Source: Report50075.txt:487
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Item Category Code") <> '') = True
  - Incoming path 2: IF (Item.GETFILTER("No.") <> '') = False -> IF (Item.GETFILTER("Item Category Code") <> '') = True
  - Incoming path 3: IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Item Category Code") <> '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: zero
- Source: Report50075.txt:493
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> IF (Item.GETFILTER("Location Filter") <> '') = True
    - Unresolved incoming values: zero
  - Incoming path 2: IF (Item.GETFILTER("No.") <> '') = False -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> IF (Item.GETFILTER("Location Filter") <> '') = True
    - Unresolved incoming values: zero
  - Incoming path 3: IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Item Category Code") <> '') = False -> IF (Item.GETFILTER("Location Filter") <> '') = True
    - Unresolved incoming values: zero
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 32 — Item Ledger Entry | READ | 19 | 1 |
| Table 5802 — Value Entry | READ | 23 | 1 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 2 | 1 |
| Table 79 — Company Information | VAR | 1 | 1 |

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

# NAV Business Process: Page 103

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 103`
- Maximum call depth: `2`
- Procedures discovered: `3`
- CALL edges: `3`
- Procedures with condition analysis: `3`
- Table metadata loaded: `6`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 3 |
| Call edges | 3 |
| Tables referenced | 10 |
| Unresolved call targets | 3 |
| Table usage READ | 11 |
| Table usage RELATION | 2 |
| Table usage SOURCE | 3 |
| Table usage VAR | 21 |

## 3. Procedure call paths

### Page 104.SetAccSchedName

- Depth: 1
- Call path: Page 103 → Page 104.SetAccSchedName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 489.SetColumnLayoutName

- Depth: 1
- Call path: Page 103 → Page 489.SetColumnLayoutName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 490.SetAccSchedName

- Depth: 1
- Call path: Page 103 → Page 490.SetAccSchedName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 84 | READ | 1 |

---

## 4. Condition-to-data lineage

### Page 490.SetAccSchedName

IF condition: AccSchedName.GET(NewCurrentSchedName)
- Source: AllObjects.txt:3135700
- Assignment provenance: path_specific; symbolic only, not evaluated
    - NewCurrentSchedName := NewAccSchedName (source line 3135699)
      - Upstream NewAccSchedName has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccSchedName."Default Column Layout" <> ''
- Source: AllObjects.txt:3135701
- Table field references:
  - AccSchedName -> Table 84 (Acc. Schedule Name).Default Column Layout [Field 3, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AccSchedName.GET(NewCurrentSchedName)) = True
    - Unresolved incoming values: AccSchedName."Default Column Layout"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 349 — Dimension Value | READ | 3 | 0 |
| Table 363 — Analysis View | READ | 2 | 0 |
| Table 84 — Acc. Schedule Name | READ | 4 | 0 |
| Table 85 — Acc. Schedule Line | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 333 — Column Layout Name | RELATION | 2 | 0 |
| Table 334 — Column Layout | SOURCE | 1 | 0 |
| Table 85 — Acc. Schedule Line | SOURCE | 2 | 0 |
| Table 1112 — Cost Center | VAR | 2 | 0 |
| Table 1113 — Cost Object | VAR | 2 | 0 |
| Table 349 — Dimension Value | VAR | 5 | 0 |
| Table 363 — Analysis View | VAR | 2 | 0 |
| Table 84 — Acc. Schedule Name | VAR | 4 | 0 |
| Table 840 — Cash Flow Forecast | VAR | 1 | 0 |
| Table 85 — Acc. Schedule Line | VAR | 4 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |

## 6. Unresolved call targets

- `Page 103` → `Page 104`: CALL edge targets an object/non-procedure graph node
- `Page 103` → `Page 489`: CALL edge targets an object/non-procedure graph node
- `Page 103` → `Page 490`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

## 8. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting object nodes (for example Var.RUN) are reported as unresolved targets, not expanded into guessed procedures.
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

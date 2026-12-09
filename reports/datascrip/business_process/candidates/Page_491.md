# NAV Business Process: Page 491

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 491`
- Maximum call depth: `5`
- Procedures discovered: `5`
- CALL edges: `7`
- Procedures with condition analysis: `5`
- Table metadata loaded: `6`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 5 |
| Call edges | 7 |
| Tables referenced | 6 |
| Unresolved call targets | 0 |
| Table usage READ | 40 |
| Table usage RELATION | 1 |
| Table usage SOURCE | 2 |
| Table usage VAR | 9 |
| Source effect error | 2 |
| Source effect exit | 1 |
| Source effect record_filter | 3 |
| Source effect record_lookup | 10 |

## 3. Procedure call paths

### Page 491.SetColumns

- Depth: 0
- Call path: Page 491.SetColumns
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page491.txt:136` — `MatrixRecord.RESET;`
- **record_filter** — IF ((gCod_LocationFilter <> '') AND (NOT ShowInTransit)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page491.txt:138` — `MatrixRecord.SETFILTER(Code, gCod_LocationFilter)`
- **record_filter** — IF ((gCod_LocationFilter <> '') AND (NOT ShowInTransit)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page491.txt:141` — `MatrixRecord.SETRANGE("Use As In-Transit",ShowInTransit);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page491.txt:142` — `LocationCount := MatrixRecord.COUNT;`
- **record_lookup** — IF (MATRIX_CurrSetLength > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page491.txt:161` — `MatrixRecord.FIND;`

---

### Page 491.ShowColumnNameOnAfterValidate

- Depth: 0
- Call path: Page 491.ShowColumnNameOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 491.ShowInTransitOnAfterValidate

- Depth: 0
- Call path: Page 491.ShowInTransitOnAfterValidate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 9200.GenerateMatrixData

- Depth: 1
- Call path: Page 491.SetColumns → Codeunit 9200.GenerateMatrixData
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Source-level effects by branch**

- **exit** — IF (RecRef.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:316` — `EXIT;`
- **record_lookup** — CASE (SetWanted) = SetWanted::Initial (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:321` — `RecRef.FINDFIRST;`
- **record_lookup** — CASE (SetWanted) = SetWanted::Previous (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:325` — `RecRef.GET(RecRef.RECORDID);`
- **error** — CASE (SetWanted) = SetWanted::Previous → IF (NOT (Steps IN [-MaximumSetLength,0])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:328` — `ERROR(Text001);`
- **record_lookup** — CASE (SetWanted) = SetWanted::Same (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:333` — `RecRef.GET(RecRef.RECORDID);`
- **record_lookup** — CASE (SetWanted) = SetWanted::Next (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:338` — `RecRef.GET(RecRef.RECORDID);`
- **record_lookup** — CASE (SetWanted) = SetWanted::Next → IF (NOT (RecRef.NEXT(MaximumSetLength) = MaximumSetLength)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:341` — `RecRef.GET(RecRef.RECORDID);`
- **record_lookup** — CASE (SetWanted) = SetWanted::PreviousColumn (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:347` — `RecRef.GET(RecRef.RECORDID);`
- **error** — CASE (SetWanted) = SetWanted::PreviousColumn → IF (NOT (Steps IN [-1,0])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:350` — `ERROR(Text001);`
- **record_lookup** — CASE (SetWanted) = SetWanted::NextColumn (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:355` — `RecRef.GET(RecRef.RECORDID);`
- **record_lookup** — CASE (SetWanted) = SetWanted::NextColumn → IF (NOT (RecRef.NEXT(1) = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit9200.txt:358` — `RecRef.GET(RecRef.RECORDID);`

---

### Page 9231.Load

- Depth: 1
- Call path: Page 491 → Page 9231.Load
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Page 491.SetColumns

IF condition: (gCod_LocationFilter <> '') AND (NOT ShowInTransit)
- Source: Page491.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: gCod_LocationFilter, ShowInTransit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowColumnName
- Source: Page491.txt:151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((gCod_LocationFilter <> '') AND (NOT ShowInTransit)) = True
    - Unresolved incoming values: ShowColumnName
  - Incoming path 2: IF ((gCod_LocationFilter <> '') AND (NOT ShowInTransit)) = False
    - Unresolved incoming values: ShowColumnName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MATRIX_CurrSetLength > 0
- Source: Page491.txt:159
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((gCod_LocationFilter <> '') AND (NOT ShowInTransit)) = True -> IF (ShowColumnName) = True
    - MATRIX_CurrSetLength := 0 (source line 156)
  - Incoming path 2: IF ((gCod_LocationFilter <> '') AND (NOT ShowInTransit)) = False -> IF (ShowColumnName) = True
    - MATRIX_CurrSetLength := 0 (source line 156)
  - Incoming path 3: IF ((gCod_LocationFilter <> '') AND (NOT ShowInTransit)) = True -> IF (ShowColumnName) = False
    - MATRIX_CurrSetLength := 0 (source line 156)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 9200.GenerateMatrixData

IF condition: RecRef.ISEMPTY
- Source: Codeunit9200.txt:314
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecRef.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SetWanted
- Source: Codeunit9200.txt:319
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (Steps IN [-MaximumSetLength,0])
- Source: Codeunit9200.txt:327
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecRef.ISEMPTY) = False -> CASE SetWanted IN (SetWanted::Previous)
    - Steps := RecRef.NEXT(-MaximumSetLength) (source line 326)
      - Upstream MaximumSetLength has no tracked assignment on this path
    - Unresolved incoming values: MaximumSetLength
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (RecRef.NEXT(MaximumSetLength) = MaximumSetLength)
- Source: Codeunit9200.txt:339
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecRef.ISEMPTY) = False -> CASE SetWanted IN (SetWanted::Next)
    - Unresolved incoming values: MaximumSetLength
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (Steps IN [-1,0])
- Source: Codeunit9200.txt:349
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecRef.ISEMPTY) = False -> CASE SetWanted IN (SetWanted::PreviousColumn)
    - Steps := RecRef.NEXT(-1) (source line 348)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (RecRef.NEXT(1) = 1)
- Source: Codeunit9200.txt:356
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RecRef.ISEMPTY) = False -> CASE SetWanted IN (SetWanted::NextColumn)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrSetLength = 1
- Source: Codeunit9200.txt:370
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RecRef.ISEMPTY) = True -> CASE SetWanted IN (SetWanted::Initial)
    - Unresolved incoming values: CurrSetLength
  - Incoming path 2: IF (RecRef.ISEMPTY) = True -> CASE SetWanted IN (SetWanted::Previous) -> IF (NOT (Steps IN [-MaximumSetLength,0])) = True
    - Unresolved incoming values: CurrSetLength
  - Incoming path 3: IF (RecRef.ISEMPTY) = True -> CASE SetWanted IN (SetWanted::Previous) -> IF (NOT (Steps IN [-MaximumSetLength,0])) = False
    - Unresolved incoming values: CurrSetLength
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 14 — Location | READ | 7 | 0 |
| Table 27 — Item | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 6 | 1 |
| Table 349 — Dimension Value | READ | 23 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 14 — Location | RELATION | 1 | 1 |
| Table 27 — Item | SOURCE | 2 | 0 |
| Table 14 — Location | VAR | 3 | 0 |
| Table 27 — Item | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Page 491.SetColumns | CHANGED | Codeunit 9200.GenerateMatrixData | STANDARD_UNCHANGED |
| Page 491.ShowColumnNameOnAfterValidate | MODIFIED_STANDARD | Page 491.SetColumns | CHANGED |
| Page 491.ShowInTransitOnAfterValidate | MODIFIED_STANDARD | Page 491.SetColumns | CHANGED |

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

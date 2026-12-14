# NAV Business Process: Page 489

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 489`
- Maximum call depth: `5`
- Procedures discovered: `15`
- CALL edges: `15`
- Procedures with condition analysis: `15`
- Table metadata loaded: `43`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 15 |
| Call edges | 15 |
| Tables referenced | 42 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 3 |
| Table usage INSERT | 7 |
| Table usage READ | 230 |
| Table usage RELATION | 4 |
| Table usage SOURCE | 4 |
| Table usage VAR | 152 |
| Table usage WRITE | 11 |
| Source effect commit | 1 |
| Source effect exit | 12 |
| Source effect record_filter | 3 |
| Source effect record_lookup | 4 |
| Source effect record_write | 1 |

## 3. Procedure call paths

### Page 489.CurrentColumnNameOnAfterValida

- Depth: 0
- Call path: Page 489.CurrentColumnNameOnAfterValida
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 489.SetColumnLayoutName

- Depth: 0
- Call path: Page 489.SetColumnLayoutName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 8.CheckColumnName

- Depth: 1
- Call path: Page 489 → Codeunit 8.CheckColumnName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 333 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:144` — `ColumnLayoutName.GET(CurrentColumnName);`

---

### Codeunit 8.LookupColumnName

- Depth: 1
- Call path: Page 489 → Codeunit 8.LookupColumnName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (PAGE.RUNMODAL(0,ColumnLayoutName) <> ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:175` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:178` — `EXIT(TRUE);`

---

### Codeunit 8.OpenColumns

- Depth: 1
- Call path: Page 489 → Codeunit 8.OpenColumns
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 334 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:120` — `ColumnLayout.SETRANGE("Column Layout Name",CurrentColumnName);`

---

### Codeunit 8.SetColumnName

- Depth: 1
- Call path: Page 489.CurrentColumnNameOnAfterValida → Codeunit 8.SetColumnName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 334 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:149` — `ColumnLayout.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:151` — `ColumnLayout.SETRANGE("Column Layout Name",CurrentColumnName);`

---

### Table 1112.LookupCostCenterFilter

- Depth: 1
- Call path: Page 489 → Table 1112.LookupCostCenterFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ChartOfCostCenters.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table1112.txt:206` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table1112.txt:208` — `EXIT(FALSE)`

---

### Table 1113.LookupCostObjectFilter

- Depth: 1
- Call path: Page 489 → Table 1113.LookupCostObjectFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ChartOfCostObjects.RUNMODAL = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table1113.txt:176` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table1113.txt:178` — `EXIT(FALSE)`

---

### Codeunit 8.CheckColumnTemplateName

- Depth: 2
- Call path: Page 489 → Codeunit 8.OpenColumns → Codeunit 8.CheckColumnTemplateName
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 333 | INSERT | 1 |
| Table 333 | READ | 2 |
| Table 333 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (NOT ColumnLayoutName.GET(CurrentColumnName)) THEN → IF (NOT ColumnLayoutName.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:133` — `ColumnLayoutName.INSERT;`
- **commit** — IF (NOT ColumnLayoutName.GET(CurrentColumnName)) THEN → IF (NOT ColumnLayoutName.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8.txt:134` — `COMMIT;`

---

### Page 1122.GetSelectionFilter

- Depth: 2
- Call path: Page 489 → Table 1112.LookupCostCenterFilter → Page 1122.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page1122.txt:213` — `EXIT(SelectionFilterManagement.GetSelectionFilterForCostCenter(CostCenter));`

---

### Page 1123.GetSelectionFilter

- Depth: 2
- Call path: Page 489 → Table 1113.LookupCostObjectFilter → Page 1123.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page1123.txt:192` — `EXIT(SelectionFilterManagement.GetSelectionFilterForCostObject(CostObject));`

---

### Codeunit 46.GetSelectionFilterForCostCenter

- Depth: 3
- Call path: Page 489 → Table 1112.LookupCostCenterFilter → Page 1122.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCostCenter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:201` — `EXIT(GetSelectionFilter(RecRef,CostCenter.FIELDNO(Code)));`

---

### Codeunit 46.GetSelectionFilterForCostObject

- Depth: 3
- Call path: Page 489 → Table 1113.LookupCostObjectFilter → Page 1123.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCostObject
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:209` — `EXIT(GetSelectionFilter(RecRef,CostObject.FIELDNO(Code)));`

---

### Codeunit 46.GetSelectionFilter

- Depth: 4
- Call path: Page 489 → Table 1112.LookupCostCenterFilter → Page 1122.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCostCenter → Codeunit 46.GetSelectionFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:30` — `TempRecRefCount := TempRecRef.COUNT;`
- **record_lookup** — IF (TempRecRefCount > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:32` — `TempRecRef.FIND('-');`
- **record_lookup** — IF (TempRecRefCount > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:36` — `RecRef.FIND;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:67` — `EXIT(SelectionFilter);`

---

### Codeunit 46.AddQuotes

- Depth: 5
- Call path: Page 489 → Table 1112.LookupCostCenterFilter → Page 1122.GetSelectionFilter → Codeunit 46.GetSelectionFilterForCostCenter → Codeunit 46.GetSelectionFilter → Codeunit 46.AddQuotes
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:73` — `EXIT('''' + inString + '''');`

---

## 4. Condition-to-data lineage

### Codeunit 8.LookupColumnName

IF condition: PAGE.RUNMODAL(0,ColumnLayoutName) <> ACTION::LookupOK
- Source: Codeunit8.txt:174
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ColumnLayoutName, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1112.LookupCostCenterFilter

IF condition: ChartOfCostCenters.RUNMODAL = ACTION::LookupOK
- Source: Table1112.txt:204
- Table field references:
  - ChartOfCostCenters.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ChartOfCostCenters.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 1113.LookupCostObjectFilter

IF condition: ChartOfCostObjects.RUNMODAL = ACTION::LookupOK
- Source: Table1113.txt:174
- Table field references:
  - ChartOfCostObjects.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ChartOfCostObjects.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8.CheckColumnTemplateName

IF condition: NOT ColumnLayoutName.GET(CurrentColumnName)
- Source: Codeunit8.txt:128
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentColumnName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ColumnLayoutName.FINDFIRST
- Source: Codeunit8.txt:129
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ColumnLayoutName.GET(CurrentColumnName)) = True
    - Unresolved incoming values: ColumnLayoutName.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 46.GetSelectionFilter

IF condition: TempRecRefCount > 0
- Source: Codeunit46.txt:31
- Assignment provenance: path_specific; symbolic only, not evaluated
    - TempRecRefCount := TempRecRef.COUNT (source line 30)
      - Upstream TempRecRef.COUNT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempRecRef.FIND
- Source: Codeunit46.txt:47
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True
    - Unresolved incoming values: TempRecRef.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempRecRefCount = 0
- Source: Codeunit46.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False
    - TempRecRefCount := TempRecRefCount - 1 (source line 53)
      - Depends on TempRecRefCount assigned TempRecRefCount - 1 at line 53
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SelectionFilter <> ''
- Source: Codeunit46.txt:58
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True
    - Unresolved incoming values: SelectionFilter
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True
    - Unresolved incoming values: SelectionFilter
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False
    - Unresolved incoming values: SelectionFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FirstRecRef = LastRecRef
- Source: Codeunit46.txt:60
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True -> IF (SelectionFilter <> '') = True
    - Unresolved incoming values: FirstRecRef, LastRecRef
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True -> IF (SelectionFilter <> '') = True
    - LastRecRef := FORMAT(FieldRef.VALUE) (source line 52)
      - Upstream FieldRef.VALUE has no tracked assignment on this path
    - Unresolved incoming values: FirstRecRef
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False -> IF (SelectionFilter <> '') = True
    - LastRecRef := FORMAT(FieldRef.VALUE) (source line 52)
      - Upstream FieldRef.VALUE has no tracked assignment on this path
    - Unresolved incoming values: FirstRecRef
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempRecRefCount > 0
- Source: Codeunit46.txt:64
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = True -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - Incoming path 2: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = True -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - Incoming path 3: IF (TempRecRefCount > 0) = True -> IF (NOT TempRecRef.FIND) = False -> IF (TempRecRefCount = 0) = False -> IF (SelectionFilter <> '') = True -> IF (FirstRecRef = LastRecRef) = True
    - Unresolved incoming values: TempRecRefCount
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 85 — Acc. Schedule Line | DELETE | 1 | 0 |
| Table 1112 — Cost Center | DELETEALL | 1 | 0 |
| Table 1113 — Cost Object | DELETEALL | 1 | 0 |
| Table 334 — Column Layout | DELETEALL | 1 | 0 |
| Table 333 — Column Layout Name | INSERT | 1 | 0 |
| Table 334 — Column Layout | INSERT | 1 | 0 |
| Table 84 — Acc. Schedule Name | INSERT | 1 | 0 |
| Table 85 — Acc. Schedule Line | INSERT | 4 | 0 |
| Table 1103 — Cost Type | READ | 36 | 0 |
| Table 1104 — Cost Entry | READ | 14 | 0 |
| Table 1108 — Cost Accounting Setup | READ | 5 | 0 |
| Table 1109 — Cost Budget Entry | READ | 7 | 0 |
| Table 1112 — Cost Center | READ | 3 | 0 |
| Table 1113 — Cost Object | READ | 3 | 0 |
| Table 15 — G/L Account | READ | 30 | 0 |
| Table 17 — G/L Entry | READ | 4 | 0 |
| Table 333 — Column Layout Name | READ | 4 | 0 |
| Table 334 — Column Layout | READ | 16 | 0 |
| Table 349 — Dimension Value | READ | 6 | 0 |
| Table 363 — Analysis View | READ | 3 | 1 |
| Table 365 — Analysis View Entry | READ | 3 | 1 |
| Table 376 — G/L Account (Analysis View) | READ | 19 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 50 — Accounting Period | READ | 21 | 0 |
| Table 84 — Acc. Schedule Name | READ | 9 | 0 |
| Table 841 — Cash Flow Account | READ | 29 | 0 |
| Table 85 — Acc. Schedule Line | READ | 14 | 0 |
| Table 98 — General Ledger Setup | READ | 3 | 0 |
| Table 1103 — Cost Type | RELATION | 2 | 0 |
| Table 2000000120 — User | RELATION | 1 | 0 |
| Table 333 — Column Layout Name | RELATION | 1 | 0 |
| Table 1112 — Cost Center | SOURCE | 1 | 0 |
| Table 1113 — Cost Object | SOURCE | 1 | 0 |
| Table 334 — Column Layout | SOURCE | 1 | 0 |
| Table 85 — Acc. Schedule Line | SOURCE | 1 | 0 |
| Table 1103 — Cost Type | VAR | 9 | 0 |
| Table 1104 — Cost Entry | VAR | 3 | 0 |
| Table 1108 — Cost Accounting Setup | VAR | 5 | 0 |
| Table 1109 — Cost Budget Entry | VAR | 3 | 0 |
| Table 1110 — Cost Budget Name | VAR | 1 | 0 |
| Table 1112 — Cost Center | VAR | 7 | 0 |
| Table 1113 — Cost Object | VAR | 7 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 7 | 0 |
| Table 17 — G/L Entry | VAR | 3 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 220 — Business Unit | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 27 — Item | VAR | 1 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 333 — Column Layout Name | VAR | 4 | 0 |
| Table 334 — Column Layout | VAR | 21 | 0 |
| Table 340 — Customer Discount Group | VAR | 1 | 0 |
| Table 341 — Item Discount Group | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 4 | 0 |
| Table 363 — Analysis View | VAR | 1 | 0 |
| Table 365 — Analysis View Entry | VAR | 3 | 0 |
| Table 366 — Analysis View Budget Entry | VAR | 1 | 0 |
| Table 376 — G/L Account (Analysis View) | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 7 | 0 |
| Table 5071 — Campaign | VAR | 1 | 0 |
| Table 6 — Customer Price Group | VAR | 1 | 0 |
| Table 6504 — Serial No. Information | VAR | 1 | 0 |
| Table 6505 — Lot No. Information | VAR | 1 | 0 |
| Table 84 — Acc. Schedule Name | VAR | 5 | 0 |
| Table 840 — Cash Flow Forecast | VAR | 1 | 0 |
| Table 841 — Cash Flow Account | VAR | 7 | 0 |
| Table 847 — Cash Flow Forecast Entry | VAR | 1 | 0 |
| Table 85 — Acc. Schedule Line | VAR | 30 | 0 |
| Table 94 — Inventory Posting Group | VAR | 1 | 0 |
| Table 95 — G/L Budget Name | VAR | 1 | 0 |
| Table 96 — G/L Budget Entry | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 1112 — Cost Center | WRITE | 1 | 0 |
| Table 1113 — Cost Object | WRITE | 1 | 0 |
| Table 333 — Column Layout Name | WRITE | 1 | 0 |
| Table 334 — Column Layout | WRITE | 2 | 0 |
| Table 84 — Acc. Schedule Name | WRITE | 1 | 0 |
| Table 85 — Acc. Schedule Line | WRITE | 5 | 0 |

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

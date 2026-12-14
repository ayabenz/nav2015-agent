# NAV Business Process: Page 480

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 480`
- Maximum call depth: `5`
- Procedures discovered: `6`
- CALL edges: `4`
- Procedures with condition analysis: `6`
- Table metadata loaded: `50`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 6 |
| Call edges | 4 |
| Tables referenced | 35 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 2 |
| Table usage INSERT | 5 |
| Table usage MODIFY | 2 |
| Table usage READ | 79 |
| Table usage REF | 54 |
| Table usage RELATION | 4 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 5 |
| Table usage VAR | 12 |
| Table usage WRITE | 10 |
| Source effect exit | 4 |
| Source effect record_filter | 4 |
| Source effect record_lookup | 2 |
| Source effect record_validation | 1 |
| Source effect record_write | 4 |

## 3. Procedure call paths

### Page 480.GetDimensionID

- Depth: 0
- Call path: Page 480.GetDimensionID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page480.txt:66` — `EXIT(DimSetID);`

---

### Page 480.SetFormCaption

- Depth: 0
- Call path: Page 480.SetFormCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 408.GetDimensionSet

- Depth: 1
- Call path: Page 480 → Codeunit 408.GetDimensionSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:70` — `TempDimSetEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:76` — `TempDimSetEntry.INSERT;`

---

### Codeunit 408.GetDimensionSetID

- Depth: 1
- Call path: Page 480 → Codeunit 408.GetDimensionSetID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:63` — `EXIT(DimSetEntry.GetDimensionSetID(DimSetEntry2));`

---

### Table 480.GetDimensionSetID

- Depth: 2
- Call path: Page 480 → Codeunit 408.GetDimensionSetID → Table 480.GetDimensionSetID
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 481 | INSERT | 1 |
| Table 481 | MODIFY | 1 |
| Table 480 | READ | 6 |
| Table 481 | READ | 3 |
| Table 481 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (DimSetEntry."Dimension Set ID" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:90` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetEntry."Dimension Set ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:92` — `DimSetEntry.SETCURRENTKEY("Dimension Value ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:93` — `DimSetEntry.SETFILTER("Dimension Code",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:94` — `DimSetEntry.SETFILTER("Dimension Value Code",'<>%1','');`
- **exit** — IF (NOT DimSetEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:97` — `EXIT(0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:101-102` — `REPEAT
        DimSetEntry.TESTFIELD("Dimension Value ID");`
- **record_lookup** — IF (NOT Found) THEN → IF (NOT DimSetTreeNode.INSERT(TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:114` — `DimSetTreeNode.GET(DimSetTreeNode."Parent Dimension Set ID",DimSetTreeNode."Dimension Value ID");`
- **record_lookup** — IF (NOT DimSetTreeNode."In Use") THEN → IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:120` — `DimSetTreeNode.GET(DimSetTreeNode."Parent Dimension Set ID",DimSetTreeNode."Dimension Value ID");`
- **record_write** — IF (NOT DimSetTreeNode."In Use") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table480.txt:123` — `DimSetTreeNode.MODIFY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:129` — `EXIT(DimSetTreeNode."Dimension Set ID");`

---

### Table 480.InsertDimSetEntries

- Depth: 3
- Call path: Page 480 → Codeunit 408.GetDimensionSetID → Table 480.GetDimensionSetID → Table 480.InsertDimSetEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | INSERT | 1 |
| Table 480 | READ | 2 |
| Table 480 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table480.txt:141` — `DimSetEntry2.INSERT;`

---

## 4. Condition-to-data lineage

### Codeunit 408.GetDimensionSet

IF condition: FINDSET
- Source: Codeunit408.txt:73
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 480.GetDimensionSetID

IF condition: DimSetEntry."Dimension Set ID" > 0
- Source: Table480.txt:89
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Set ID [Field 1, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry."Dimension Set ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDSET
- Source: Table480.txt:96
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: Table480.txt:103
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True
    - Found := TRUE (source line 99)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True
    - Found := TRUE (source line 99)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False
    - Found := TRUE (source line 99)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")
- Source: Table480.txt:104
- Table field references:
  - DimSetTreeNode -> Table 481 (Dimension Set Tree Node).Dimension Set ID [Field 3, Integer]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value ID [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 100)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 100)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True
    - DimSetTreeNode."Dimension Set ID" := 0 (source line 100)
    - Unresolved incoming values: DimSetEntry."Dimension Value ID"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Found
- Source: Table480.txt:108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 105)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 105)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True
    - Found := FALSE (source line 105)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode.INSERT(TRUE)
- Source: Table480.txt:113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetTreeNode."In Use"
- Source: Table480.txt:117
- Table field references:
  - DimSetTreeNode -> Table 481 (Dimension Set Tree Node).In Use [Field 4, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 112)
  - Incoming path 2: IF (DimSetEntry."Dimension Set ID" > 0) = False -> IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 112)
  - Incoming path 3: IF (DimSetEntry."Dimension Set ID" > 0) = True -> IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True
    - DimSetTreeNode."In Use" := FALSE (source line 112)
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Found
- Source: Table480.txt:118
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 105)
  - Incoming path 2: IF (NOT DimSetEntry.FINDSET) = True -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 105)
  - Incoming path 3: IF (NOT DimSetEntry.FINDSET) = False -> IF (Found) = True -> IF (NOT DimSetTreeNode.GET(DimSetTreeNode."Dimension Set ID",DimSetEntry."Dimension Value ID")) = True -> IF (NOT Found) = True -> IF (NOT DimSetTreeNode.INSERT(TRUE)) = True -> IF (NOT DimSetTreeNode."In Use") = True
    - Found := FALSE (source line 105)
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 480.InsertDimSetEntries

IF condition: DimSetEntry.FINDSET
- Source: Table480.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 480 — Dimension Set Entry | DELETEALL | 1 | 0 |
| Table 352 — Default Dimension | INSERT | 1 | 0 |
| Table 480 — Dimension Set Entry | INSERT | 3 | 0 |
| Table 481 — Dimension Set Tree Node | INSERT | 1 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 0 |
| Table 481 — Dimension Set Tree Node | MODIFY | 1 | 0 |
| Table 349 — Dimension Value | READ | 3 | 0 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 25 | 0 |
| Table 480 — Dimension Set Entry | READ | 47 | 1 |
| Table 481 — Dimension Set Tree Node | READ | 3 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 1 | 0 |
| Table 15 — G/L Account | REF | 6 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 6 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 23 — Vendor | REF | 2 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 1 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5600 — Fixed Asset | REF | 3 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 1 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 99000754 — Work Center | REF | 1 | 0 |
| Table 348 — Dimension | RELATION | 3 | 0 |
| Table 349 — Dimension Value | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | SOURCE | 1 | 0 |
| Table 352 — Default Dimension | VALIDATE | 5 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 0 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 7 | 0 |
| Table 481 — Dimension Set Tree Node | VAR | 1 | 0 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 4 | 0 |
| Table 481 — Dimension Set Tree Node | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 408.GetDimensionSetID | MODIFIED_STANDARD | Table 480.GetDimensionSetID | STANDARD_UNCHANGED |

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

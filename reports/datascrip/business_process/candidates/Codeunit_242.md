# NAV Business Process: Codeunit 242

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 242`
- Maximum call depth: `5`
- Procedures discovered: `3`
- CALL edges: `4`
- Procedures with condition analysis: `3`
- Table metadata loaded: `18`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 3 |
| Call edges | 4 |
| Tables referenced | 16 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 1 |
| Table usage INSERT | 2 |
| Table usage MODIFY | 4 |
| Table usage READ | 41 |
| Table usage REF | 1 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 3 |
| Table usage VAR | 45 |
| Table usage WRITE | 8 |
| Source effect exit | 3 |
| Source effect message | 3 |
| Source effect object_run | 2 |
| Source effect record_lookup | 1 |
| Source effect record_validation | 1 |

## 3. Procedure call paths

### Codeunit 242.Code

- Depth: 0
- Call path: Codeunit 242.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 46 | READ | 2 |
| Table 7313 | READ | 2 |
| Table 82 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit242.txt:51-52` — `WITH ItemJnlLine DO BEGIN
        ItemJnlTemplate.GET("Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit242.txt:53` — `ItemJnlTemplate.TESTFIELD("Posting Report ID");`
- **exit** — IF (NOT CONFIRM(Text001,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit242.txt:58` — `EXIT;`
- **object_run** — IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit242.txt:66` — `REPORT.RUN(ItemJnlTemplate."Posting Report ID",FALSE,FALSE,ItemReg);`
- **object_run** — IF (WhseReg.GET(ItemJnlPostBatch.GetWhseRegNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit242.txt:71` — `REPORT.RUN(ItemJnlTemplate."Whse. Register Report ID",FALSE,FALSE,WhseReg);`
- **message** — IF ((ItemJnlPostBatch.GetItemRegNo = 0) AND
           (ItemJnlPostBatch.GetWhseRegNo = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit242.txt:77` — `MESSAGE(Text002)`
- **message** — IF ((ItemJnlPostBatch.GetItemRegNo = 0) AND
           (ItemJnlPostBatch.GetWhseRegNo = 0)) ELSE → IF (TempJnlBatchName = "Journal Batch Name") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit242.txt:80` — `MESSAGE(Text003)`
- **message** — IF ((ItemJnlPostBatch.GetItemRegNo = 0) AND
           (ItemJnlPostBatch.GetWhseRegNo = 0)) ELSE → IF (TempJnlBatchName = "Journal Batch Name") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit242.txt:82-85` — `MESSAGE(
              Text004 +
              Text005,
              "Journal Batch Name");`

---

### Codeunit 23.GetItemRegNo

- Depth: 1
- Call path: Codeunit 242.Code → Codeunit 23.GetItemRegNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit23.txt:695` — `EXIT(ItemRegNo);`

---

### Codeunit 23.GetWhseRegNo

- Depth: 1
- Call path: Codeunit 242.Code → Codeunit 23.GetWhseRegNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit23.txt:690` — `EXIT(WhseRegNo);`

---

## 4. Condition-to-data lineage

### Codeunit 242.Code

IF condition: ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')
- Source: Codeunit242.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text001,FALSE)
- Source: Codeunit242.txt:57
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True
    - Unresolved incoming values: Text001
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False
    - Unresolved incoming values: Text001
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)
- Source: Codeunit242.txt:64
- Table field references:
  - ItemJnlPostBatch.GetItemRegNo: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True
    - Unresolved incoming values: ItemJnlPostBatch.GetItemRegNo
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False -> IF (NOT CONFIRM(Text001,FALSE)) = True
    - Unresolved incoming values: ItemJnlPostBatch.GetItemRegNo
  - Incoming path 3: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = False
    - Unresolved incoming values: ItemJnlPostBatch.GetItemRegNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseReg.GET(ItemJnlPostBatch.GetWhseRegNo)
- Source: Codeunit242.txt:69
- Table field references:
  - ItemJnlPostBatch.GetWhseRegNo: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True
    - Unresolved incoming values: ItemJnlPostBatch.GetWhseRegNo
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True
    - Unresolved incoming values: ItemJnlPostBatch.GetWhseRegNo
  - Incoming path 3: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = False -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True
    - Unresolved incoming values: ItemJnlPostBatch.GetWhseRegNo
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlPostBatch.GetItemRegNo = 0) AND            (ItemJnlPostBatch.GetWhseRegNo = 0)
- Source: Codeunit242.txt:74
- Table field references:
  - ItemJnlPostBatch.GetItemRegNo: unresolved (record_variable_not_found)
  - ItemJnlPostBatch.GetWhseRegNo: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True -> IF (WhseReg.GET(ItemJnlPostBatch.GetWhseRegNo)) = True
    - Unresolved incoming values: ItemJnlPostBatch.GetItemRegNo, ItemJnlPostBatch.GetWhseRegNo
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True -> IF (WhseReg.GET(ItemJnlPostBatch.GetWhseRegNo)) = True
    - Unresolved incoming values: ItemJnlPostBatch.GetItemRegNo, ItemJnlPostBatch.GetWhseRegNo
  - Incoming path 3: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = False -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True -> IF (WhseReg.GET(ItemJnlPostBatch.GetWhseRegNo)) = True
    - Unresolved incoming values: ItemJnlPostBatch.GetItemRegNo, ItemJnlPostBatch.GetWhseRegNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempJnlBatchName = "Journal Batch Name"
- Source: Codeunit242.txt:79
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True -> IF (WhseReg.GET(ItemJnlPostBatch.GetWhseRegNo)) = True -> IF ((ItemJnlPostBatch.GetItemRegNo = 0) AND            (ItemJnlPostBatch.GetWhseRegNo = 0)) = False
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True -> IF (WhseReg.GET(ItemJnlPostBatch.GetWhseRegNo)) = True -> IF ((ItemJnlPostBatch.GetItemRegNo = 0) AND            (ItemJnlPostBatch.GetWhseRegNo = 0)) = False
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 3: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = False -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True -> IF (WhseReg.GET(ItemJnlPostBatch.GetWhseRegNo)) = True -> IF ((ItemJnlPostBatch.GetItemRegNo = 0) AND            (ItemJnlPostBatch.GetWhseRegNo = 0)) = False
    - Unresolved incoming values: TempJnlBatchName
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FIND('=><') OR (TempJnlBatchName <> "Journal Batch Name")
- Source: Codeunit242.txt:87
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True -> IF (WhseReg.GET(ItemJnlPostBatch.GetWhseRegNo)) = True -> IF ((ItemJnlPostBatch.GetItemRegNo = 0) AND            (ItemJnlPostBatch.GetWhseRegNo = 0)) = True
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True -> IF (WhseReg.GET(ItemJnlPostBatch.GetWhseRegNo)) = True -> IF ((ItemJnlPostBatch.GetItemRegNo = 0) AND            (ItemJnlPostBatch.GetWhseRegNo = 0)) = True
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 3: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT CONFIRM(Text001,FALSE)) = False -> IF (ItemReg.GET(ItemJnlPostBatch.GetItemRegNo)) = True -> IF (WhseReg.GET(ItemJnlPostBatch.GetWhseRegNo)) = True -> IF ((ItemJnlPostBatch.GetItemRegNo = 0) AND            (ItemJnlPostBatch.GetWhseRegNo = 0)) = True
    - Unresolved incoming values: TempJnlBatchName
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 233 — Item Journal Batch | DELETE | 1 | 0 |
| Table 83 — Item Journal Line | DELETEALL | 1 | 0 |
| Table 233 — Item Journal Batch | INSERT | 1 | 0 |
| Table 83 — Item Journal Line | INSERT | 1 | 0 |
| Table 27 — Item | MODIFY | 1 | 0 |
| Table 5700 — Stockkeeping Unit | MODIFY | 1 | 0 |
| Table 83 — Item Journal Line | MODIFY | 2 | 0 |
| Table 14 — Location | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 1 | 0 |
| Table 27 — Item | READ | 6 | 0 |
| Table 313 — Inventory Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 1 | 0 |
| Table 46 — Item Register | READ | 4 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 7312 — Warehouse Entry | READ | 1 | 0 |
| Table 7313 — Warehouse Register | READ | 4 | 0 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 16 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 5407 — Prod. Order Component | REF | 1 | 0 |
| Table 83 — Item Journal Line | SOURCE | 2 | 0 |
| Table 27 — Item | VALIDATE | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VALIDATE | 1 | 0 |
| Table 83 — Item Journal Line | VALIDATE | 1 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 27 — Item | VAR | 3 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 5 | 0 |
| Table 337 — Reservation Entry | VAR | 1 | 0 |
| Table 46 — Item Register | VAR | 2 | 0 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 1 | 0 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7313 — Warehouse Register | VAR | 2 | 0 |
| Table 82 — Item Journal Template | VAR | 3 | 0 |
| Table 83 — Item Journal Line | VAR | 20 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 233 — Item Journal Batch | WRITE | 2 | 0 |
| Table 27 — Item | WRITE | 1 | 0 |
| Table 5700 — Stockkeeping Unit | WRITE | 1 | 0 |
| Table 83 — Item Journal Line | WRITE | 4 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 242.Code | MODIFIED_STANDARD | Codeunit 23.GetItemRegNo | STANDARD_UNCHANGED |
| Codeunit 242.Code | MODIFIED_STANDARD | Codeunit 23.GetWhseRegNo | STANDARD_UNCHANGED |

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

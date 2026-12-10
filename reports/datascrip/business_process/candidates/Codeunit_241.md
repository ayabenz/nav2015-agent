# NAV Business Process: Codeunit 241

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 241`
- Maximum call depth: `5`
- Procedures discovered: `2`
- CALL edges: `2`
- Procedures with condition analysis: `2`
- Table metadata loaded: `2`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 2 |
| Call edges | 2 |
| Tables referenced | 2 |
| Unresolved call targets | 0 |
| Table usage READ | 1 |
| Table usage SOURCE | 1 |
| Table usage VAR | 2 |
| Source effect exit | 1 |
| Source effect message | 3 |
| Source effect record_lookup | 1 |
| Source effect record_validation | 1 |

## 3. Procedure call paths

### Codeunit 241.Code

- Depth: 0
- Call path: Codeunit 241.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 82 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit241.txt:48-49` — `WITH ItemJnlLine DO BEGIN
        ItemJnlTemplate.GET("Journal Template Name");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit241.txt:50` — `ItemJnlTemplate.TESTFIELD("Force Posting Report",FALSE);`
- **exit** — IF (NOT gVar_SkipConfirm) THEN → IF (NOT CONFIRM(Text001,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit241.txt:56` — `EXIT;`
- **message** — IF ("Line No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit241.txt:63` — `MESSAGE(Text002)`
- **message** — IF ("Line No." = 0) ELSE → IF (NOT gVar_SkipConfirm) THEN → IF (TempJnlBatchName = "Journal Batch Name") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit241.txt:67` — `MESSAGE(Text003)`
- **message** — IF ("Line No." = 0) ELSE → IF (NOT gVar_SkipConfirm) THEN → IF (TempJnlBatchName = "Journal Batch Name") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit241.txt:69-72` — `MESSAGE(
                Text004 +
                Text005,
                "Journal Batch Name");`

---

### Codeunit 241.SkipConfirmation

- Depth: 0
- Call path: Codeunit 241.SkipConfirmation
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 241.Code

IF condition: ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')
- Source: Codeunit241.txt:51
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT gVar_SkipConfirm
- Source: Codeunit241.txt:54
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True
    - Unresolved incoming values: gVar_SkipConfirm
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False
    - Unresolved incoming values: gVar_SkipConfirm
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text001,FALSE)
- Source: Codeunit241.txt:55
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT gVar_SkipConfirm) = True
    - Unresolved incoming values: Text001
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False -> IF (NOT gVar_SkipConfirm) = True
    - Unresolved incoming values: Text001
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." = 0
- Source: Codeunit241.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True
  - Incoming path 3: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT gVar_SkipConfirm
- Source: Codeunit241.txt:65
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Line No." = 0) = False
    - Unresolved incoming values: gVar_SkipConfirm
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Line No." = 0) = False
    - Unresolved incoming values: gVar_SkipConfirm
  - Incoming path 3: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = False -> IF ("Line No." = 0) = False
    - Unresolved incoming values: gVar_SkipConfirm
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempJnlBatchName = "Journal Batch Name"
- Source: Codeunit241.txt:66
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Line No." = 0) = False -> IF (NOT gVar_SkipConfirm) = True
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Line No." = 0) = False -> IF (NOT gVar_SkipConfirm) = True
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 3: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = False -> IF ("Line No." = 0) = False -> IF (NOT gVar_SkipConfirm) = True
    - Unresolved incoming values: TempJnlBatchName
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FIND('=><') OR (TempJnlBatchName <> "Journal Batch Name")
- Source: Codeunit241.txt:75
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Line No." = 0) = True
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 2: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = False -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = True -> IF ("Line No." = 0) = True
    - Unresolved incoming values: TempJnlBatchName
  - Incoming path 3: IF (ItemJnlTemplate.Recurring AND (GETFILTER("Posting Date") <> '')) = True -> IF (NOT gVar_SkipConfirm) = True -> IF (NOT CONFIRM(Text001,FALSE)) = False -> IF ("Line No." = 0) = True
    - Unresolved incoming values: TempJnlBatchName
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 82 — Item Journal Template | READ | 1 | 0 |
| Table 83 — Item Journal Line | SOURCE | 1 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 1 | 0 |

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

# NAV Business Process: Page 18

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 18`
- Maximum call depth: `2`
- Procedures discovered: `8`
- CALL edges: `6`
- Procedures with condition analysis: `8`
- Table metadata loaded: `40`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 8 |
| Call edges | 6 |
| Tables referenced | 40 |
| Unresolved call targets | 0 |
| Table usage READ | 11 |
| Table usage REF | 32 |
| Table usage SOURCE | 1 |
| Table usage VAR | 62 |
| Table usage WRITE | 2 |
| Source effect exit | 4 |
| Source effect object_run | 1 |
| Source effect record_filter | 1 |
| Source effect record_lookup | 4 |
| Source effect record_write | 1 |

## 3. Procedure call paths

### Page 18.FormatLine

- Depth: 0
- Call path: Page 18.FormatLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 18.GetSelectionFilter

- Depth: 0
- Call path: Page 18.GetSelectionFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page18.txt:221` — `EXIT(SelectionFilterManagement.GetSelectionFilterForGLAccount(GLAcc));`

---

### Page 18.SetSelection

- Depth: 0
- Call path: Page 18.SetSelection
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 100.CheckGLAcc

- Depth: 1
- Call path: Page 18 → Codeunit 100.CheckGLAcc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 46.GetSelectionFilterForGLAccount

- Depth: 1
- Call path: Page 18.GetSelectionFilter → Codeunit 46.GetSelectionFilterForGLAccount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit46.txt:121` — `EXIT(GetSelectionFilter(RecRef,GLAccount.FIELDNO("No.")));`

---

### Codeunit 100.CheckPostingGroups

- Depth: 2
- Call path: Page 18 → Codeunit 100.CheckGLAcc → Codeunit 100.CheckPostingGroups
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 180 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit100.txt:210` — `GLAccWhereUsed.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit100.txt:211` — `GLAcc.GET(GLAccNo);`

---

### Codeunit 100.ShowGLAccWhereUsed

- Depth: 2
- Call path: Page 18 → Codeunit 100.CheckGLAcc → Codeunit 100.ShowGLAccWhereUsed
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 180 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit100.txt:170` — `GLAccWhereUsed.SETCURRENTKEY("Table Name");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit100.txt:171` — `EXIT(PAGE.RUNMODAL(0,GLAccWhereUsed) = ACTION::LookupOK);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit100.txt:171` — `EXIT(PAGE.RUNMODAL(0,GLAccWhereUsed) = ACTION::LookupOK);`

---

### Codeunit 46.GetSelectionFilter

- Depth: 2
- Call path: Page 18.GetSelectionFilter → Codeunit 46.GetSelectionFilterForGLAccount → Codeunit 46.GetSelectionFilter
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

## 4. Condition-to-data lineage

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
| Table 15 — G/L Account | READ | 1 | 0 |
| Table 180 — G/L Account Where-Used | READ | 3 | 0 |
| Table 221 — Gen. Jnl. Allocation | READ | 3 | 0 |
| Table 232 — Gen. Journal Batch | READ | 1 | 0 |
| Table 5615 — FA Allocation | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 208 — Job Posting Group | REF | 2 | 0 |
| Table 221 — Gen. Jnl. Allocation | REF | 2 | 0 |
| Table 232 — Gen. Journal Batch | REF | 2 | 0 |
| Table 252 — General Posting Setup | REF | 2 | 0 |
| Table 277 — Bank Account Posting Group | REF | 2 | 0 |
| Table 289 — Payment Method | REF | 2 | 0 |
| Table 325 — VAT Posting Setup | REF | 2 | 0 |
| Table 4 — Currency | REF | 2 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5606 — FA Posting Group | REF | 2 | 0 |
| Table 5615 — FA Allocation | REF | 2 | 0 |
| Table 5813 — Inventory Posting Setup | REF | 2 | 0 |
| Table 5973 — Service Contract Account Group | REF | 2 | 0 |
| Table 80 — Gen. Journal Template | REF | 2 | 0 |
| Table 92 — Customer Posting Group | REF | 2 | 0 |
| Table 93 — Vendor Posting Group | REF | 2 | 0 |
| Table 15 — G/L Account | SOURCE | 1 | 0 |
| Table 1103 — Cost Type | VAR | 1 | 0 |
| Table 1110 — Cost Budget Name | VAR | 1 | 0 |
| Table 1112 — Cost Center | VAR | 1 | 0 |
| Table 1113 — Cost Object | VAR | 1 | 0 |
| Table 14 — Location | VAR | 1 | 0 |
| Table 15 — G/L Account | VAR | 5 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 180 — G/L Account Where-Used | VAR | 1 | 0 |
| Table 208 — Job Posting Group | VAR | 2 | 0 |
| Table 220 — Business Unit | VAR | 1 | 0 |
| Table 221 — Gen. Jnl. Allocation | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 232 — Gen. Journal Batch | VAR | 2 | 0 |
| Table 252 — General Posting Setup | VAR | 2 | 0 |
| Table 27 — Item | VAR | 1 | 0 |
| Table 277 — Bank Account Posting Group | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 2 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 340 — Customer Discount Group | VAR | 1 | 0 |
| Table 341 — Item Discount Group | VAR | 1 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 3 | 0 |
| Table 413 — IC Partner | VAR | 3 | 0 |
| Table 5071 — Campaign | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 2 | 0 |
| Table 5615 — FA Allocation | VAR | 2 | 0 |
| Table 5813 — Inventory Posting Setup | VAR | 2 | 0 |
| Table 5973 — Service Contract Account Group | VAR | 2 | 0 |
| Table 6 — Customer Price Group | VAR | 1 | 0 |
| Table 6504 — Serial No. Information | VAR | 1 | 0 |
| Table 6505 — Lot No. Information | VAR | 1 | 0 |
| Table 80 — Gen. Journal Template | VAR | 2 | 0 |
| Table 840 — Cash Flow Forecast | VAR | 1 | 0 |
| Table 841 — Cash Flow Account | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 2 | 0 |
| Table 93 — Vendor Posting Group | VAR | 2 | 0 |
| Table 94 — Inventory Posting Group | VAR | 1 | 0 |
| Table 95 — G/L Budget Name | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 180 — G/L Account Where-Used | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Page 18.GetSelectionFilter | MODIFIED_STANDARD | Codeunit 46.GetSelectionFilterForGLAccount | STANDARD_UNCHANGED |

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

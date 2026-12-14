# NAV Business Process: Codeunit 81

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 81`
- Maximum call depth: `5`
- Procedures discovered: `2`
- CALL edges: `2`
- Procedures with condition analysis: `2`
- Table metadata loaded: `3`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 2 |
| Call edges | 2 |
| Tables referenced | 3 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 1 |
| Table usage MODIFY | 1 |
| Table usage READ | 7 |
| Table usage SOURCE | 2 |
| Table usage VAR | 9 |
| Table usage WRITE | 2 |
| Source effect error | 1 |
| Source effect exit | 3 |
| Source effect message | 1 |
| Source effect object_run | 3 |
| Source effect record_lookup | 2 |

## 3. Procedure call paths

### Codeunit 81.Code

- Depth: 0
- Call path: Codeunit 81.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit81.txt:36` — `SalesSetup.GET;`
- **exit** — IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit81.txt:43` — `EXIT;`
- **exit** — IF (Selection = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit81.txt:54` — `EXIT;`
- **exit** — IF (NOT
               CONFIRM(
                 Text001,FALSE,
                 "Document Type")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit81.txt:64` — `EXIT;`
- **object_run** — IF (SalesSetup."Post with Job Queue") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit81.txt:71` — `CODEUNIT.RUN(CODEUNIT::"Sales-Post",SalesHeader);`

---

### Codeunit 88.EnqueueSalesDoc

- Depth: 1
- Call path: Codeunit 81.Code → Codeunit 88.EnqueueSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit88.txt:61` — `SalesSetup.GET;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit88.txt:62-64` — `WITH SalesHeader DO BEGIN
        IF NOT ("Job Queue Status" IN ["Job Queue Status"::" ","Job Queue Status"::Error]) THEN
          ERROR(WrongJobQueueStatus,"Document Type","No.");`
- **object_run** — IF (Status = Status::Open) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit88.txt:69` — `CODEUNIT.RUN(CODEUNIT::"Release Sales Document",SalesHeader);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit88.txt:95` — `CODEUNIT.RUN(CODEUNIT::"Job Queue - Enqueue",JobQueueEntry);`
- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit88.txt:96` — `MESSAGE(Confirmation,"Document Type","No.");`

---

## 4. Condition-to-data lineage

### Codeunit 81.Code

IF condition: Selection = 0
- Source: Codeunit81.txt:42
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Selection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Selection = 0
- Source: Codeunit81.txt:53
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True
    - Unresolved incoming values: Selection
  - Incoming path 2: IF (Selection = 0) = False
    - Unresolved incoming values: Selection
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                CONFIRM(                  Text001,FALSE,                  "Document Type")
- Source: Codeunit81.txt:59
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True -> IF (Selection = 0) = True
    - Unresolved incoming values: Text001
  - Incoming path 2: IF (Selection = 0) = False -> IF (Selection = 0) = True
    - Unresolved incoming values: Text001
  - Incoming path 3: IF (Selection = 0) = True -> IF (Selection = 0) = False
    - Unresolved incoming values: Text001
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Post with Job Queue"
- Source: Codeunit81.txt:68
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Post with Job Queue [Field 38, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Selection = 0) = True -> IF (Selection = 0) = True -> IF (NOT                CONFIRM(                  Text001,FALSE,                  "Document Type")) = True
    - Unresolved incoming values: SalesSetup."Post with Job Queue"
  - Incoming path 2: IF (Selection = 0) = False -> IF (Selection = 0) = True -> IF (NOT                CONFIRM(                  Text001,FALSE,                  "Document Type")) = True
    - Unresolved incoming values: SalesSetup."Post with Job Queue"
  - Incoming path 3: IF (Selection = 0) = True -> IF (Selection = 0) = False -> IF (NOT                CONFIRM(                  Text001,FALSE,                  "Document Type")) = True
    - Unresolved incoming values: SalesSetup."Post with Job Queue"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 88.EnqueueSalesDoc

IF condition: Status = Status::Open
- Source: Codeunit88.txt:68
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Print Posted Documents"
- Source: Codeunit88.txt:85
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status = Status::Open) = True
  - Incoming path 2: IF (Status = Status::Open) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 472 — Job Queue Entry | DELETEALL | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 0 |
| Table 36 — Sales Header | READ | 2 | 0 |
| Table 472 — Job Queue Entry | READ | 3 | 0 |
| Table 36 — Sales Header | SOURCE | 1 | 0 |
| Table 472 — Job Queue Entry | SOURCE | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 0 |
| Table 36 — Sales Header | VAR | 5 | 0 |
| Table 472 — Job Queue Entry | VAR | 2 | 0 |
| Table 36 — Sales Header | WRITE | 1 | 0 |
| Table 472 — Job Queue Entry | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 81.Code | CHANGED | Codeunit 88.EnqueueSalesDoc | STANDARD_UNCHANGED |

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

# NAV Business Process: Codeunit 5762

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5762`
- Maximum call depth: `5`
- Procedures discovered: `6`
- CALL edges: `6`
- Procedures with condition analysis: `6`
- Table metadata loaded: `35`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 6 |
| Call edges | 6 |
| Tables referenced | 33 |
| Unresolved call targets | 0 |
| Table usage DELETE | 2 |
| Table usage INSERT | 9 |
| Table usage MODIFY | 12 |
| Table usage READ | 93 |
| Table usage REF | 16 |
| Table usage SOURCE | 3 |
| Table usage VALIDATE | 19 |
| Table usage VAR | 82 |
| Table usage WRITE | 23 |
| Source effect exit | 4 |
| Source effect message | 1 |
| Source effect record_filter | 4 |
| Source effect record_lookup | 3 |

## 3. Procedure call paths

### Codeunit 5762.Code

- Depth: 0
- Call path: Codeunit 5762.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 1 |

---

### Codeunit 5760.GetFirstPutAwayDocument

- Depth: 1
- Call path: Codeunit 5762.Code → Codeunit 5760.GetFirstPutAwayDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:628` — `EXIT(CreatePutAway.GetFirstPutAwayDocument(WhseActivHeader));`

---

### Codeunit 5760.GetNextPutAwayDocument

- Depth: 1
- Call path: Codeunit 5762.Code → Codeunit 5760.GetNextPutAwayDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:633` — `EXIT(CreatePutAway.GetNextPutAwayDocument(WhseActivHeader));`

---

### Codeunit 5760.GetResultMessage

- Depth: 1
- Call path: Codeunit 5762.Code → Codeunit 5760.GetResultMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5760.txt:422` — `MESSAGE(MessageText,CounterSourceDocOK,CounterSourceDocTotal,CounterPutAways);`

---

### Codeunit 7313.GetFirstPutAwayDocument

- Depth: 2
- Call path: Codeunit 5762.Code → Codeunit 5760.GetFirstPutAwayDocument → Codeunit 7313.GetFirstPutAwayDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:703` — `Found := TempWhseActivHeader.FIND('-');`
- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:706` — `WhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:707` — `WhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- **record_lookup** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:708` — `Found := WhseActivLine.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:710` — `EXIT(Found);`

---

### Codeunit 7313.GetNextPutAwayDocument

- Depth: 2
- Call path: Codeunit 5762.Code → Codeunit 5760.GetNextPutAwayDocument → Codeunit 7313.GetNextPutAwayDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:721` — `WhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:722` — `WhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- **record_lookup** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:723` — `Found := WhseActivLine.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:725` — `EXIT(Found);`

---

## 4. Condition-to-data lineage

### Codeunit 5760.GetResultMessage

IF condition: CounterPutAways > 0
- Source: Codeunit5760.txt:420
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CounterPutAways
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetFirstPutAwayDocument

IF condition: Found
- Source: Codeunit7313.txt:704
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Found := TempWhseActivHeader.FIND('-') (source line 703)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetNextPutAwayDocument

IF condition: Found
- Source: Codeunit7313.txt:719
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Found := TempWhseActivHeader.NEXT <> 0 (source line 718)
      - Upstream TempWhseActivHeader.NEXT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 7316 — Warehouse Receipt Header | DELETE | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | DELETE | 1 | 0 |
| Table 5766 — Warehouse Activity Header | INSERT | 1 | 0 |
| Table 5767 — Warehouse Activity Line | INSERT | 2 | 0 |
| Table 5770 — Warehouse Comment Line | INSERT | 1 | 0 |
| Table 6509 — Whse. Item Entry Relation | INSERT | 2 | 0 |
| Table 7302 — Bin Content | INSERT | 1 | 0 |
| Table 7318 — Posted Whse. Receipt Header | INSERT | 1 | 0 |
| Table 7324 — Whse. Put-away Request | INSERT | 1 | 0 |
| Table 36 — Sales Header | MODIFY | 1 | 0 |
| Table 37 — Sales Line | MODIFY | 1 | 0 |
| Table 38 — Purchase Header | MODIFY | 1 | 0 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 50032 — Penerimaan Barang Line | MODIFY | 1 | 1 |
| Table 50033 — Penerimaan Barang Application | MODIFY | 1 | 1 |
| Table 5740 — Transfer Header | MODIFY | 1 | 0 |
| Table 5741 — Transfer Line | MODIFY | 1 | 0 |
| Table 5767 — Warehouse Activity Line | MODIFY | 1 | 1 |
| Table 7316 — Warehouse Receipt Header | MODIFY | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | MODIFY | 1 | 0 |
| Table 14 — Location | READ | 3 | 1 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 2 | 1 |
| Table 36 — Sales Header | READ | 1 | 0 |
| Table 37 — Sales Line | READ | 4 | 0 |
| Table 38 — Purchase Header | READ | 1 | 0 |
| Table 39 — Purchase Line | READ | 4 | 0 |
| Table 50032 — Penerimaan Barang Line | READ | 3 | 1 |
| Table 50033 — Penerimaan Barang Application | READ | 4 | 1 |
| Table 5404 — Item Unit of Measure | READ | 7 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 1 | 0 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 4 | 0 |
| Table 5765 — Warehouse Request | READ | 1 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 1 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 11 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 5 | 0 |
| Table 6507 — Item Entry Relation | READ | 2 | 0 |
| Table 7302 — Bin Content | READ | 5 | 0 |
| Table 7307 — Put-away Template Header | READ | 6 | 0 |
| Table 7308 — Put-away Template Line | READ | 3 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 6 | 1 |
| Table 7318 — Posted Whse. Receipt Header | READ | 2 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 4 | 0 |
| Table 7354 — Bin | READ | 7 | 0 |
| Table 37 — Sales Line | REF | 4 | 0 |
| Table 39 — Purchase Line | REF | 4 | 0 |
| Table 5741 — Transfer Line | REF | 4 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | SOURCE | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | SOURCE | 1 | 0 |
| Table 36 — Sales Header | VALIDATE | 1 | 0 |
| Table 37 — Sales Line | VALIDATE | 4 | 0 |
| Table 38 — Purchase Header | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 4 | 0 |
| Table 50032 — Penerimaan Barang Line | VALIDATE | 2 | 1 |
| Table 5740 — Transfer Header | VALIDATE | 1 | 0 |
| Table 5741 — Transfer Line | VALIDATE | 2 | 0 |
| Table 5766 — Warehouse Activity Header | VALIDATE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VALIDATE | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VALIDATE | 2 | 0 |
| Table 14 — Location | VAR | 3 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 50032 — Penerimaan Barang Line | VAR | 1 | 1 |
| Table 50033 — Penerimaan Barang Application | VAR | 1 | 1 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 0 |
| Table 5740 — Transfer Header | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 8 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 7 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 1 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 3 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7307 — Put-away Template Header | VAR | 1 | 0 |
| Table 7308 — Put-away Template Line | VAR | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 5 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 9 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 7 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 11 | 0 |
| Table 7324 — Whse. Put-away Request | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 2 | 0 |
| Table 36 — Sales Header | WRITE | 1 | 0 |
| Table 37 — Sales Line | WRITE | 1 | 0 |
| Table 38 — Purchase Header | WRITE | 1 | 0 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 50032 — Penerimaan Barang Line | WRITE | 1 | 1 |
| Table 50033 — Penerimaan Barang Application | WRITE | 1 | 1 |
| Table 5740 — Transfer Header | WRITE | 1 | 0 |
| Table 5741 — Transfer Line | WRITE | 1 | 0 |
| Table 5766 — Warehouse Activity Header | WRITE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | WRITE | 3 | 0 |
| Table 5770 — Warehouse Comment Line | WRITE | 1 | 0 |
| Table 6509 — Whse. Item Entry Relation | WRITE | 2 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7316 — Warehouse Receipt Header | WRITE | 3 | 0 |
| Table 7317 — Warehouse Receipt Line | WRITE | 2 | 0 |
| Table 7318 — Posted Whse. Receipt Header | WRITE | 1 | 0 |
| Table 7324 — Whse. Put-away Request | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5762.Code | CHANGED | Codeunit 5760.GetFirstPutAwayDocument | MODIFIED_STANDARD |
| Codeunit 5762.Code | CHANGED | Codeunit 5760.GetNextPutAwayDocument | MODIFIED_STANDARD |
| Codeunit 5762.Code | CHANGED | Codeunit 5760.GetResultMessage | MODIFIED_STANDARD |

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

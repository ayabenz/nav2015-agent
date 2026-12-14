# NAV Business Process: Report 5808

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 5808`
- Maximum call depth: `5`
- Procedures discovered: `11`
- CALL edges: `12`
- Procedures with condition analysis: `11`
- Table metadata loaded: `7`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 11 |
| Call edges | 12 |
| Tables referenced | 7 |
| Unresolved call targets | 0 |
| Table usage MODIFY | 1 |
| Table usage READ | 22 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 1 |
| Table usage VAR | 31 |
| Table usage WRITE | 1 |
| Source effect exit | 8 |
| Source effect record_filter | 6 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Report 5808.CalcRemainingQty

- Depth: 0
- Call path: Report 5808.CalcRemainingQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report5808.txt:322` — `EXIT;`

---

### Report 5808.CalcUnitCost

- Depth: 0
- Call path: Report 5808.CalcUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5808.InitializeRequest

- Depth: 0
- Call path: Report 5808.InitializeRequest
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 5808.SumUnitCost

- Depth: 0
- Call path: Report 5808.SumUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5804.CalculateAverageCost

- Depth: 1
- Call path: Report 5808 → Codeunit 5804.CalculateAverageCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (AverageQty <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:242` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:244` — `EXIT(TRUE);`

---

### Codeunit 5804.CalculateCostAmt

- Depth: 2
- Call path: Report 5808 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateCostAmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Actual) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:278` — `EXIT("Cost Amount (Actual)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:281` — `EXIT("Cost Amount (Expected)");`

---

### Codeunit 5804.CalculateCostAmtACY

- Depth: 2
- Call path: Report 5808 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateCostAmtACY
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Actual) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:293` — `EXIT("Cost Amount (Actual) (ACY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:296` — `EXIT("Cost Amount (Expected) (ACY)");`

---

### Codeunit 5804.CalculateQuantity

- Depth: 2
- Call path: Report 5808 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:266` — `EXIT("Item Ledger Entry Quantity");`

---

### Codeunit 5804.ExcludeOpenOutbndCosts

- Depth: 2
- Call path: Report 5808 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.ExcludeOpenOutbndCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:305-306` — `WITH OpenValueEntry DO BEGIN
        OpenItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:307` — `OpenItemLedgEntry.SETRANGE("Item No.",Item."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:308` — `OpenItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:309` — `OpenItemLedgEntry.SETRANGE(Positive,FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:310` — `OpenItemLedgEntry.SETFILTER("Location Code",Item.GETFILTER("Location Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:311` — `OpenItemLedgEntry.SETFILTER("Variant Code",Item.GETFILTER("Variant Filter"));`

---

### Codeunit 5804.GetGLSetup

- Depth: 2
- Call path: Report 5808 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.GetGLSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:357` — `GLSetup.GET;`

---

### Codeunit 5804.SetFilters

- Depth: 3
- Call path: Report 5808 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateCostAmt → Codeunit 5804.SetFilters
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Report 5808.CalcUnitCost

IF condition: FIND('-')
- Source: Report5808.txt:335
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateAverageCost

IF condition: CalledFromAdjustment
- Source: Codeunit5804.txt:224
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <> 0
- Source: Codeunit5804.txt:228
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 226)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 226
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 226)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 226
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageCost < 0
- Source: Codeunit5804.txt:230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 229)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 229
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 229)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 229
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)
- Source: Codeunit5804.txt:235
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = False
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <= 0
- Source: Codeunit5804.txt:241
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - Incoming path 3: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = False -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmt

IF condition: Actual
- Source: Codeunit5804.txt:276
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmtACY

IF condition: Actual
- Source: Codeunit5804.txt:291
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.ExcludeOpenOutbndCosts

IF condition: OpenItemLedgEntry.FIND('-')
- Source: Codeunit5804.txt:313
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5804.txt:316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OpenItemLedgEntry.FIND('-')) = True
  - Incoming path 2: IF (OpenItemLedgEntry.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Codeunit5804.txt:356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 27 — Item | MODIFY | 1 | 0 |
| Table 27 — Item | READ | 10 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 10 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 27 — Item | SOURCE | 1 | 0 |
| Table 32 — Item Ledger Entry | SOURCE | 1 | 0 |
| Table 27 — Item | VALIDATE | 1 | 0 |
| Table 27 — Item | VAR | 15 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 3 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 8 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 27 — Item | WRITE | 1 | 0 |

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

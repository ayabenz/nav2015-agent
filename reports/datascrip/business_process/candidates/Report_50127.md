# NAV Business Process: Report 50127

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50127`
- Maximum call depth: `5`
- Procedures discovered: `7`
- CALL edges: `7`
- Procedures with condition analysis: `7`
- Table metadata loaded: `7`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 7 |
| Call edges | 7 |
| Tables referenced | 7 |
| Unresolved call targets | 0 |
| Table usage MODIFY | 1 |
| Table usage READ | 35 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 1 |
| Table usage VAR | 38 |
| Table usage WRITE | 1 |
| Source effect exit | 8 |

## 3. Procedure call paths

### Report 50127.CalculateAverageCost

- Depth: 0
- Call path: Report 50127.CalculateAverageCost
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50127.txt:368` — `EXIT(TRUE);`

---

### Report 50127.CalculateQuantity

- Depth: 0
- Call path: Report 50127.CalculateQuantity
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Actual) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50127.txt:380` — `EXIT("Invoiced Quantity")`
- **exit** — IF (Actual) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50127.txt:381` — `EXIT("Item Ledger Entry Quantity");`

---

### Report 50127.InvAndShipDiffers

- Depth: 0
- Call path: Report 50127.InvAndShipDiffers
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50127.txt:335-338` — `WITH "Item Ledger Entry" DO
        EXIT(
          (QtyOnHand + RcdIncreases - ShipDecreases) <>
          (InvoicedQty + InvIncreases - InvDecreases));`

---

### Report 50127.SetFilters

- Depth: 0
- Call path: Report 50127.SetFilters
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5804.CalculateCostAmt

- Depth: 1
- Call path: Report 50127.CalculateAverageCost → Codeunit 5804.CalculateCostAmt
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

- Depth: 1
- Call path: Report 50127.CalculateAverageCost → Codeunit 5804.CalculateCostAmtACY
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

### Codeunit 5804.SetFilters

- Depth: 2
- Call path: Report 50127.CalculateAverageCost → Codeunit 5804.CalculateCostAmt → Codeunit 5804.SetFilters
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Report 50127.CalculateAverageCost

IF condition: QtyItem = 0
- Source: Report50127.txt:351
- Assignment provenance: path_specific; symbolic only, not evaluated
    - QtyItem := CalculateQuantity(Item, FALSE) (source line 350)
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyItem <> 0
- Source: Report50127.txt:354
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyItem = 0) = True
    - QtyItem := CalculateQuantity(Item, TRUE) (source line 352)
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (QtyItem = 0) = False
    - QtyItem := CalculateQuantity(Item, FALSE) (source line 350)
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageCost = 0
- Source: Report50127.txt:357
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyItem = 0) = True -> IF (QtyItem <> 0) = True
    - AverageCost := (AverageCost + ItemCostManagement.CalculateCostAmt(Item,TRUE) + ItemCostManagement.CalculateCostAmt(Item,FALSE)) / QtyItem (source line 356)
      - Depends on AverageCost assigned (AverageCost + ItemCostManagement.CalculateCostAmt(Item,TRUE) + ItemCostManagement.CalculateCostAmt(Item,FALSE)) / QtyItem at line 356
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (QtyItem = 0) = False -> IF (QtyItem <> 0) = True
    - AverageCost := (AverageCost + ItemCostManagement.CalculateCostAmt(Item,TRUE) + ItemCostManagement.CalculateCostAmt(Item,FALSE)) / QtyItem (source line 356)
      - Depends on AverageCost assigned (AverageCost + ItemCostManagement.CalculateCostAmt(Item,TRUE) + ItemCostManagement.CalculateCostAmt(Item,FALSE)) / QtyItem at line 356
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageCost < 0
- Source: Report50127.txt:359
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyItem = 0) = True -> IF (QtyItem <> 0) = True -> IF (AverageCost = 0) = True
    - AverageCost := (AverageCost + ItemCostManagement.CalculateCostAmt(Item,TRUE)) / QtyItem (source line 358)
      - Depends on AverageCost assigned (AverageCost + ItemCostManagement.CalculateCostAmt(Item,TRUE)) / QtyItem at line 358
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (QtyItem = 0) = False -> IF (QtyItem <> 0) = True -> IF (AverageCost = 0) = True
    - AverageCost := (AverageCost + ItemCostManagement.CalculateCostAmt(Item,TRUE)) / QtyItem (source line 358)
      - Depends on AverageCost assigned (AverageCost + ItemCostManagement.CalculateCostAmt(Item,TRUE)) / QtyItem at line 358
      - Upstream Item has no tracked assignment on this path
  - Incoming path 3: IF (QtyItem = 0) = True -> IF (QtyItem <> 0) = True -> IF (AverageCost = 0) = False
    - AverageCost := (AverageCost + ItemCostManagement.CalculateCostAmt(Item,TRUE) + ItemCostManagement.CalculateCostAmt(Item,FALSE)) / QtyItem (source line 356)
      - Depends on AverageCost assigned (AverageCost + ItemCostManagement.CalculateCostAmt(Item,TRUE) + ItemCostManagement.CalculateCostAmt(Item,FALSE)) / QtyItem at line 356
      - Upstream Item has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyItem <> 0
- Source: Report50127.txt:363
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyItem = 0) = True -> IF (QtyItem <> 0) = True -> IF (AverageCost = 0) = True -> IF (AverageCost < 0) = True
    - Unresolved incoming values: QtyItem
  - Incoming path 2: IF (QtyItem = 0) = False -> IF (QtyItem <> 0) = True -> IF (AverageCost = 0) = True -> IF (AverageCost < 0) = True
    - Unresolved incoming values: QtyItem
  - Incoming path 3: IF (QtyItem = 0) = True -> IF (QtyItem <> 0) = True -> IF (AverageCost = 0) = False -> IF (AverageCost < 0) = True
    - Unresolved incoming values: QtyItem
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageCostACY < 0
- Source: Report50127.txt:365
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyItem = 0) = True -> IF (QtyItem <> 0) = True -> IF (AverageCost = 0) = True -> IF (AverageCost < 0) = True -> IF (QtyItem <> 0) = True
    - AverageCostACY := (AverageCostACY + ItemCostManagement.CalculateCostAmtACY(Item,TRUE) + ItemCostManagement.CalculateCostAmtACY(Item,FALSE)) / QtyItem (source line 364)
      - Depends on AverageCostACY assigned (AverageCostACY + ItemCostManagement.CalculateCostAmtACY(Item,TRUE) + ItemCostManagement.CalculateCostAmtACY(Item,FALSE)) / QtyItem at line 364
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (QtyItem = 0) = False -> IF (QtyItem <> 0) = True -> IF (AverageCost = 0) = True -> IF (AverageCost < 0) = True -> IF (QtyItem <> 0) = True
    - AverageCostACY := (AverageCostACY + ItemCostManagement.CalculateCostAmtACY(Item,TRUE) + ItemCostManagement.CalculateCostAmtACY(Item,FALSE)) / QtyItem (source line 364)
      - Depends on AverageCostACY assigned (AverageCostACY + ItemCostManagement.CalculateCostAmtACY(Item,TRUE) + ItemCostManagement.CalculateCostAmtACY(Item,FALSE)) / QtyItem at line 364
      - Upstream Item has no tracked assignment on this path
  - Incoming path 3: IF (QtyItem = 0) = True -> IF (QtyItem <> 0) = True -> IF (AverageCost = 0) = False -> IF (AverageCost < 0) = True -> IF (QtyItem <> 0) = True
    - AverageCostACY := (AverageCostACY + ItemCostManagement.CalculateCostAmtACY(Item,TRUE) + ItemCostManagement.CalculateCostAmtACY(Item,FALSE)) / QtyItem (source line 364)
      - Depends on AverageCostACY assigned (AverageCostACY + ItemCostManagement.CalculateCostAmtACY(Item,TRUE) + ItemCostManagement.CalculateCostAmtACY(Item,FALSE)) / QtyItem at line 364
      - Upstream Item has no tracked assignment on this path
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50127.CalculateQuantity

IF condition: Actual
- Source: Report50127.txt:379
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50127.SetFilters

IF condition: Actual
- Source: Report50127.txt:391
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 27 — Item | MODIFY | 1 | 0 |
| Table 27 — Item | READ | 14 | 1 |
| Table 313 — Inventory Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 10 | 0 |
| Table 5802 — Value Entry | READ | 9 | 1 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 32 — Item Ledger Entry | SOURCE | 1 | 1 |
| Table 27 — Item | VALIDATE | 1 | 0 |
| Table 27 — Item | VAR | 19 | 1 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 3 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 11 | 1 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 27 — Item | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Report 50127.CalculateAverageCost | CUSTOM | Codeunit 5804.CalculateCostAmt | STANDARD_UNCHANGED |
| Report 50127.CalculateAverageCost | CUSTOM | Codeunit 5804.CalculateCostAmtACY | STANDARD_UNCHANGED |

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

# NAV Business Process: Codeunit 5400

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5400`
- Maximum call depth: `2`
- Procedures discovered: `6`
- CALL edges: `3`
- Procedures with condition analysis: `6`
- Table metadata loaded: `1`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 6 |
| Call edges | 3 |
| Tables referenced | 1 |
| Unresolved call targets | 0 |
| Table usage READ | 15 |
| Table usage VAR | 9 |
| Source effect exit | 6 |
| Source effect record_calculation | 10 |
| Source effect record_filter | 5 |
| Source effect record_validation | 1 |

## 3. Procedure call paths

### Codeunit 5400.AdjustReorderQty

- Depth: 0
- Call path: Codeunit 5400.AdjustReorderQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (OrderQty <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865679` — `EXIT(0);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865695` — `EXIT(DeltaQty);`

---

### Codeunit 5400.CalcAvailableQty

- Depth: 0
- Call path: Codeunit 5400.CalcAvailableQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865612-2865626` — `EXIT(
          Inventory +
          "Qty. on Purch. Order" -
          "Qty. on Sales Order" -
          "Scheduled Need (Qty.)" +
          "Planned Order Receipt (Qty.)" +
          "Scheduled Receipt (Qty.)" -
          "Trans. Ord. Shipment (Qty.)" +
          "Qty. in Transit" +
          "Trans. Ord. Receipt (Qty.)" -
          "Qty. on Service Order" -
          "Qty. on Job Order" -
          "Qty. on Purch. Return" +
          "Qty. on Assembly Order" +
          "Qty. on Sales Return");`

---

### Codeunit 5400.CalcReorderQty

- Depth: 0
- Call path: Codeunit 5400.CalcReorderQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — CASE (Item."Reordering Policy") = Item."Reordering Policy"::"Fixed Reorder Qty." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865712` — `Item.TESTFIELD("Reorder Quantity");`

---

### Codeunit 5400.ExpectedQtyOnHand

- Depth: 0
- Call path: Codeunit 5400.ExpectedQtyOnHand
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865578` — `EXIT(CalcAvailableQty(Item,FALSE,0D) - ExtraNetNeed);`

---

### Codeunit 5400.GetItemReorderQty

- Depth: 0
- Call path: Codeunit 5400.GetItemReorderQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") ELSE → IF (ReorderQty <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865664` — `EXIT(0);`

---

### Codeunit 5400.NewExpectedQtyOnHand

- Depth: 0
- Call path: Codeunit 5400.NewExpectedQtyOnHand
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 15 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865729` — `Item.SETFILTER("Location Filter",LocationFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865730` — `Item.SETRANGE("Owner Filter",OwnerFilter);`
- **record_calculation** — IF (Item."Include Inventory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865733` — `Item.CALCFIELDS(Inventory);`
- **record_filter** — IF (CalcAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865737` — `Item.SETRANGE("Date Filter",0D,PlannedOrderReceiptDate);`
- **record_calculation** — IF (CalcAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865739-2865744` — `Item.CALCFIELDS(
          "Qty. on Sales Order",
          "Qty. on Assembly Order",
          "Scheduled Need (Qty.)",
          "Trans. Ord. Shipment (Qty.)",
          "Qty. on Service Order");`
- **record_filter** — IF (CalcAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865756` — `Item.SETRANGE("Date Filter",0D,NewItem.GETRANGEMAX("Date Filter"));`
- **record_calculation** — IF (CalcAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865757` — `Item.CALCFIELDS("Qty. on Purch. Order");`
- **record_calculation** — IF (CalcAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865758` — `Item.CALCFIELDS( "Scheduled Receipt (Qty.)");`
- **record_calculation** — IF (CalcAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865759` — `Item.CALCFIELDS( "Qty. in Transit");`
- **record_calculation** — IF (CalcAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865760` — `Item.CALCFIELDS( "Trans. Ord. Receipt (Qty.)");`
- **record_calculation** — IF (CalcAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865761` — `Item.CALCFIELDS("Qty P2B Line (Item Journal)");`
- **record_calculation** — IF (CalcAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865762` — `Item.CALCFIELDS("Qty P2B Line (Other)");`
- **record_calculation** — IF (CalcAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865765-2865772` — `Item.CALCFIELDS(
          "Qty. on Purch. Order",
          "Scheduled Receipt (Qty.)",
          "Qty. in Transit",
          "Trans. Ord. Receipt (Qty.)"
          ,"Qty P2B Line (Item Journal)"
          ,"Qty P2B Line (Other)"
          );`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865785` — `Item.SETRANGE("Date Filter",0D,NewItem.GETRANGEMAX("Date Filter"));`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865787-2865796` — `Item.CALCFIELDS(
        "Qty. on Purch. Order",
        "Qty. on Sales Order",
        "Qty. on Assembly Order",
        "Scheduled Need (Qty.)",
        "Scheduled Receipt (Qty.)",
        "Qty. in Transit",
        "Trans. Ord. Receipt (Qty.)",
        "Trans. Ord. Shipment (Qty.)",
        "Qty. on Service Order");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865798-2865810` — `EXIT(
        Item."Qty. On Ownshp. Ledg. Entry" +
        //Item.Inventory +
        Item."Qty. on Purch. Order" -
        Item."Qty. on Sales Order" -
        Item."Qty. on Assembly Order" -
        Item."Scheduled Need (Qty.)" +
        Item."Scheduled Receipt (Qty.)" -
        Item."Trans. Ord. Shipment (Qty.)" +
        Item."Qty. in Transit" +
        Item."Trans. Ord. Receipt (Qty.)" -
        Item."Qty. on Service Order" -
        ExtraNetNeed);`

---

## 4. Condition-to-data lineage

### Codeunit 5400.AdjustReorderQty

IF condition: OrderQty <= 0
- Source: AllObjects.txt:2865678
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OrderQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Maximum Order Quantity" < OrderQty) AND          (Item."Maximum Order Quantity" <> 0)
- Source: AllObjects.txt:2865681
- Table field references:
  - Item -> Table 27 (Item).Maximum Order Quantity [Field 5412, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OrderQty <= 0) = True
    - Unresolved incoming values: Item."Maximum Order Quantity", OrderQty
  - Incoming path 2: IF (OrderQty <= 0) = False
    - Unresolved incoming values: Item."Maximum Order Quantity", OrderQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Minimum Order Quantity" > (OrderQty + DeltaQty)
- Source: AllObjects.txt:2865688
- Table field references:
  - Item -> Table 27 (Item).Minimum Order Quantity [Field 5411, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OrderQty <= 0) = True -> IF ((Item."Maximum Order Quantity" < OrderQty) AND          (Item."Maximum Order Quantity" <> 0)) = True
    - DeltaQty := Item."Maximum Order Quantity" - OrderQty (source line 2865685)
      - Upstream Item."Maximum Order Quantity" has no tracked assignment on this path
      - Upstream OrderQty has no tracked assignment on this path
    - Unresolved incoming values: Item."Minimum Order Quantity", OrderQty
  - Incoming path 2: IF (OrderQty <= 0) = False -> IF ((Item."Maximum Order Quantity" < OrderQty) AND          (Item."Maximum Order Quantity" <> 0)) = True
    - DeltaQty := Item."Maximum Order Quantity" - OrderQty (source line 2865685)
      - Upstream Item."Maximum Order Quantity" has no tracked assignment on this path
      - Upstream OrderQty has no tracked assignment on this path
    - Unresolved incoming values: Item."Minimum Order Quantity", OrderQty
  - Incoming path 3: IF (OrderQty <= 0) = True -> IF ((Item."Maximum Order Quantity" < OrderQty) AND          (Item."Maximum Order Quantity" <> 0)) = False
    - DeltaQty := 0 (source line 2865687)
    - Unresolved incoming values: Item."Minimum Order Quantity", OrderQty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Multiple" <> 0
- Source: AllObjects.txt:2865691
- Table field references:
  - Item -> Table 27 (Item).Order Multiple [Field 5414, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OrderQty <= 0) = True -> IF ((Item."Maximum Order Quantity" < OrderQty) AND          (Item."Maximum Order Quantity" <> 0)) = True -> IF (Item."Minimum Order Quantity" > (OrderQty + DeltaQty)) = True
    - Unresolved incoming values: Item."Order Multiple"
  - Incoming path 2: IF (OrderQty <= 0) = False -> IF ((Item."Maximum Order Quantity" < OrderQty) AND          (Item."Maximum Order Quantity" <> 0)) = True -> IF (Item."Minimum Order Quantity" > (OrderQty + DeltaQty)) = True
    - Unresolved incoming values: Item."Order Multiple"
  - Incoming path 3: IF (OrderQty <= 0) = True -> IF ((Item."Maximum Order Quantity" < OrderQty) AND          (Item."Maximum Order Quantity" <> 0)) = False -> IF (Item."Minimum Order Quantity" > (OrderQty + DeltaQty)) = True
    - Unresolved incoming values: Item."Order Multiple"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5400.CalcAvailableQty

IF condition: GETFILTER("Location Filter") <> ''
- Source: AllObjects.txt:2865598
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAvailable
- Source: AllObjects.txt:2865601
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GETFILTER("Location Filter") <> '') = True
    - Unresolved incoming values: CalcAvailable
  - Incoming path 2: IF (GETFILTER("Location Filter") <> '') = False
    - Unresolved incoming values: CalcAvailable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5400.CalcReorderQty

CASE condition: Item."Reordering Policy"
- Source: AllObjects.txt:2865702
- Table field references:
  - Item -> Table 27 (Item).Reordering Policy [Field 5440, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Maximum Inventory" < Item."Reorder Point"
- Source: AllObjects.txt:2865705
- Table field references:
  - Item -> Table 27 (Item).Maximum Inventory [Field 35, Decimal]
  - Item -> Table 27 (Item).Reorder Point [Field 34, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Item."Reordering Policy" IN (Item."Reordering Policy"::"Maximum Qty.")
    - Unresolved incoming values: Item."Maximum Inventory", Item."Reorder Point"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5400.ExpectedQtyOnHand

IF condition: CalcAvailable
- Source: AllObjects.txt:2865575
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcAvailable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5400.GetItemReorderQty

IF condition: Item."Reordering Policy" = Item."Reordering Policy"::" "
- Source: AllObjects.txt:2865632
- Table field references:
  - Item -> Table 27 (Item).Reordering Policy [Field 5440, Option]
- Option member: Reordering Policy:: - unverified; allowed values: [, Fixed Reorder Qty., Maximum Qty., Order, Lot-for-Lot]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Reordering Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Maximum Inventory" <= 0
- Source: AllObjects.txt:2865633
- Table field references:
  - Item -> Table 27 (Item).Maximum Inventory [Field 35, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") = True
    - Unresolved incoming values: Item."Maximum Inventory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailable > 0
- Source: AllObjects.txt:2865634
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") = True -> IF (Item."Maximum Inventory" <= 0) = True
    - Unresolved incoming values: QtyAvailable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Reorder Quantity" > 0
- Source: AllObjects.txt:2865636
- Table field references:
  - Item -> Table 27 (Item).Reorder Quantity [Field 36, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") = True -> IF (Item."Maximum Inventory" <= 0) = True -> IF (QtyAvailable > 0) = True
    - Unresolved incoming values: Item."Reorder Quantity"
  - Incoming path 2: IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") = True -> IF (Item."Maximum Inventory" <= 0) = True -> IF (QtyAvailable > 0) = False
    - Unresolved incoming values: Item."Reorder Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Reorder Point" > Item."Maximum Inventory") OR              ((QtyAvailable + Item."Reorder Quantity") > Item."Maximum Inventory")
- Source: AllObjects.txt:2865644
- Table field references:
  - Item -> Table 27 (Item).Reorder Point [Field 34, Decimal]
  - Item -> Table 27 (Item).Maximum Inventory [Field 35, Decimal]
  - Item -> Table 27 (Item).Reorder Quantity [Field 36, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") = True -> IF (Item."Maximum Inventory" <= 0) = False
    - Unresolved incoming values: Item."Reorder Point", Item."Maximum Inventory", QtyAvailable, Item."Reorder Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Reorder Quantity" > 0
- Source: AllObjects.txt:2865649
- Table field references:
  - Item -> Table 27 (Item).Reorder Quantity [Field 36, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") = True -> IF (Item."Maximum Inventory" <= 0) = False -> IF ((Item."Reorder Point" > Item."Maximum Inventory") OR              ((QtyAvailable + Item."Reorder Qu…) = False
    - Unresolved incoming values: Item."Reorder Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Reorder Point" > Item."Safety Stock Quantity"
- Source: AllObjects.txt:2865656
- Table field references:
  - Item -> Table 27 (Item).Reorder Point [Field 34, Decimal]
  - Item -> Table 27 (Item).Safety Stock Quantity [Field 5413, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") = False
    - Unresolved incoming values: Item."Reorder Point", Item."Safety Stock Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailable > 0
- Source: AllObjects.txt:2865657
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") = False -> IF (Item."Reorder Point" > Item."Safety Stock Quantity") = True
    - Unresolved incoming values: QtyAvailable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReorderQty <= 0
- Source: AllObjects.txt:2865663
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") = False -> IF (Item."Reorder Point" > Item."Safety Stock Quantity") = True -> IF (QtyAvailable > 0) = True
    - ReorderQty := Item."Reorder Point" - QtyAvailable (source line 2865659)
      - Upstream Item."Reorder Point" has no tracked assignment on this path
      - Depends on QtyAvailable assigned 0 at line 2865658
  - Incoming path 2: IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") = False -> IF (Item."Reorder Point" > Item."Safety Stock Quantity") = True -> IF (QtyAvailable > 0) = False
    - ReorderQty := Item."Reorder Point" - QtyAvailable (source line 2865659)
      - Upstream Item."Reorder Point" has no tracked assignment on this path
      - Upstream QtyAvailable has no tracked assignment on this path
  - Incoming path 3: IF (Item."Reordering Policy" = Item."Reordering Policy"::" ") = False -> IF (Item."Reorder Point" > Item."Safety Stock Quantity") = False
    - ReorderQty := -QtyAvailable (source line 2865661)
      - Upstream QtyAvailable has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5400.NewExpectedQtyOnHand

IF condition: Item."Include Inventory"
- Source: AllObjects.txt:2865732
- Table field references:
  - Item -> Table 27 (Item).Include Inventory [Field 5441, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Include Inventory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcAvailable
- Source: AllObjects.txt:2865735
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Include Inventory") = True
    - Unresolved incoming values: CalcAvailable
  - Incoming path 2: IF (Item."Include Inventory") = False
    - Unresolved incoming values: CalcAvailable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 27 — Item | READ | 15 | 1 |
| Table 27 — Item | VAR | 9 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

## 8. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting object nodes (for example Var.RUN) are reported as unresolved targets, not expanded into guessed procedures.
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

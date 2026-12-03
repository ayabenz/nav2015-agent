# NAV Business Process: Report 50083

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50083`
- Maximum call depth: `2`
- Procedures discovered: `5`
- CALL edges: `5`
- Procedures with condition analysis: `5`
- Table metadata loaded: `10`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 5 |
| Call edges | 5 |
| Tables referenced | 12 |
| Unresolved call targets | 0 |
| Table usage READ | 29 |
| Table usage SOURCE | 5 |
| Table usage VAR | 13 |
| Source effect error | 2 |
| Source effect exit | 5 |
| Source effect record_filter | 22 |

## 3. Procedure call paths

### Report 50083.ValidateGroup

- Depth: 0
- Call path: Report 50083.ValidateGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042394` — `ILETemp.SETFILTER("Salesperson Code", Sales);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042395` — `ILETemp.SETFILTER("Document No.", DocNo);`
- **record_filter** — IF (ItemFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042397` — `ILETemp.SETFILTER("Item No.", ItemFilter);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042399` — `EXIT(ILETemp.FINDFIRST);`

---

### Report 50083.ValidateGroupNew

- Depth: 0
- Call path: Report 50083.ValidateGroupNew
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042360` — `QryRekapGroup.SETFILTER(filter_trh_sales, Sales);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042361` — `QryRekapGroup.SETFILTER(filter_trh_no, DocNo);`
- **record_filter** — IF (ItemFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042363` — `QryRekapGroup.SETFILTER(filter_itemno, ItemFilter);`
- **exit** — IF (IS_VALID AND (sisa <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042373` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042379` — `EXIT(LResult);`

---

### Report 50083.ValidateGroupOld

- Depth: 0
- Call path: Report 50083.ValidateGroupOld
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 9 |
| Table 5747 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042294` — `TransRecLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042295` — `TransRecLine.SETCURRENTKEY("Document No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042296` — `TransRecLine.SETFILTER("Document No.",DocNo);`
- **record_filter** — IF ((ItemFilter <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042298` — `TransRecLine.SETFILTER("Item No.",ItemFilter);`
- **record_filter** — IF (LResult AND (ShowAll = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042312` — `ItemLedgEntry.SETRANGE("Document Type", ItemLedgEntry."Document Type"::"Transfer Receipt");`
- **record_filter** — IF (LResult AND (ShowAll = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042313` — `ItemLedgEntry.SETRANGE("Location Code", TransRecLine."In-Transit Code");`
- **record_filter** — IF (LResult AND (ShowAll = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042314` — `ItemLedgEntry.SETRANGE("Document No.", TransRecLine."Document No.");`
- **record_filter** — IF (LResult AND (ShowAll = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042315` — `ItemLedgEntry.SETRANGE("Document Line No.", TransRecLine."Line No.");`
- **record_filter** — IF (LResult AND (ShowAll = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042320` — `ItemLedgEntry3.SETRANGE("Applies-to Entry",ItemLedgEntry."Entry No." + 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042334` — `EXIT(LResult);`

---

### Report 50083.ValidateReport

- Depth: 0
- Call path: Report 50083.ValidateReport
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 3 |
| Table 5722 | READ | 2 |
| Table 5723 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF ((ItemCategoryFilter <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042255` — `ItemCategory.SETFILTER(Code,ItemCategoryFilter);`
- **error** — IF ((ItemCategoryFilter <> '')) THEN → IF (ItemCategory.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042257` — `ERROR('Item Category Filter not valid !');`
- **record_filter** — IF ((ProductGroupFilter <> '')) THEN → IF ((ItemCategoryFilter <> 'ALL Product Group')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042266` — `ProductGroup.SETFILTER("Item Category Code", ItemCategoryFilter);`
- **record_filter** — IF ((ProductGroupFilter <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042267` — `ProductGroup.SETFILTER(Code,ProductGroupFilter);`
- **error** — IF ((ProductGroupFilter <> '')) THEN → IF (ProductGroup.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042269` — `ERROR('Product Group Filter not valid !');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042277` — `ItemGlobal.SETCURRENTKEY("Item Category Code","Product Group Code");`
- **record_filter** — IF (ItemCategoryAll = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042279` — `ItemGlobal.SETFILTER("Item Category Code",ItemCategoryFilter);`
- **record_filter** — IF (ProductGroupAll = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042281` — `ItemGlobal.SETFILTER("Product Group Code",ProductGroupFilter);`

---

### Report 50083.ValidItem

- Depth: 0
- Call path: Report 50083.ValidItem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042343` — `ItemGlobal.SETRANGE("No.",ItemNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2042344` — `EXIT(ItemGlobal.FINDFIRST);`

---

## 4. Condition-to-data lineage

### Report 50083.ValidateGroup

IF condition: ItemFilter <> ''
- Source: AllObjects.txt:2042396
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50083.ValidateGroupNew

IF condition: ItemFilter <> ''
- Source: AllObjects.txt:2042362
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IS_VALID AND (sisa <> 0)
- Source: AllObjects.txt:2042371
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemFilter <> '') = True
    - sisa := ABS(QryRekapGroup.itempinjam_qty) - ABS(QryRekapGroup.itemkembali_qty) (source line 2042370)
      - Upstream QryRekapGroup.itempinjam_qty has no tracked assignment on this path
      - Upstream QryRekapGroup.itemkembali_qty has no tracked assignment on this path
    - Unresolved incoming values: IS_VALID
  - Incoming path 2: IF (ItemFilter <> '') = False
    - sisa := ABS(QryRekapGroup.itempinjam_qty) - ABS(QryRekapGroup.itemkembali_qty) (source line 2042370)
      - Upstream QryRekapGroup.itempinjam_qty has no tracked assignment on this path
      - Upstream QryRekapGroup.itemkembali_qty has no tracked assignment on this path
    - Unresolved incoming values: IS_VALID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50083.ValidateGroupOld

IF condition: (ItemFilter <> '')
- Source: AllObjects.txt:2042297
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransRecLine.FINDFIRST
- Source: AllObjects.txt:2042300
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemFilter <> '')) = True
    - Unresolved incoming values: TransRecLine.FINDFIRST
  - Incoming path 2: IF ((ItemFilter <> '')) = False
    - Unresolved incoming values: TransRecLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResult AND (ShowAll = FALSE)
- Source: AllObjects.txt:2042304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = True
    - Unresolved incoming values: LResult, ShowAll
  - Incoming path 2: IF ((ItemFilter <> '')) = False -> IF (TransRecLine.FINDFIRST) = True
    - Unresolved incoming values: LResult, ShowAll
  - Incoming path 3: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = False
    - LResult := FALSE (source line 2042293)
    - Unresolved incoming values: ShowAll
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDFIRST
- Source: AllObjects.txt:2042316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = True -> IF (LResult AND (ShowAll = FALSE)) = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST
  - Incoming path 2: IF ((ItemFilter <> '')) = False -> IF (TransRecLine.FINDFIRST) = True -> IF (LResult AND (ShowAll = FALSE)) = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST
  - Incoming path 3: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = False -> IF (LResult AND (ShowAll = FALSE)) = True
    - Unresolved incoming values: ItemLedgEntry.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry3.FINDFIRST
- Source: AllObjects.txt:2042321
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = True -> IF (LResult AND (ShowAll = FALSE)) = True -> IF (ItemLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: ItemLedgEntry3.FINDFIRST
  - Incoming path 2: IF ((ItemFilter <> '')) = False -> IF (TransRecLine.FINDFIRST) = True -> IF (LResult AND (ShowAll = FALSE)) = True -> IF (ItemLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: ItemLedgEntry3.FINDFIRST
  - Incoming path 3: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = False -> IF (LResult AND (ShowAll = FALSE)) = True -> IF (ItemLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: ItemLedgEntry3.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (QuantityRet = 0)
- Source: AllObjects.txt:2042328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = True -> IF (LResult AND (ShowAll = FALSE)) = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (ItemLedgEntry3.FINDFIRST) = True
    - QuantityRet := TrQty - InvQty (source line 2042326)
      - Depends on TrQty assigned 0 at line 2042306
      - Depends on InvQty assigned 0 at line 2042308
  - Incoming path 2: IF ((ItemFilter <> '')) = False -> IF (TransRecLine.FINDFIRST) = True -> IF (LResult AND (ShowAll = FALSE)) = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (ItemLedgEntry3.FINDFIRST) = True
    - QuantityRet := TrQty - InvQty (source line 2042326)
      - Depends on TrQty assigned 0 at line 2042306
      - Depends on InvQty assigned 0 at line 2042308
  - Incoming path 3: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = False -> IF (LResult AND (ShowAll = FALSE)) = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (ItemLedgEntry3.FINDFIRST) = True
    - QuantityRet := TrQty - InvQty (source line 2042326)
      - Depends on TrQty assigned 0 at line 2042306
      - Depends on InvQty assigned 0 at line 2042308
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50083.ValidateReport

IF condition: (ItemCategoryFilter <> '')
- Source: AllObjects.txt:2042254
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 2042253)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategory.ISEMPTY
- Source: AllObjects.txt:2042256
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryFilter <> '')) = True
    - Unresolved incoming values: ItemCategory.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ProductGroupFilter <> '')
- Source: AllObjects.txt:2042264
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2042263)
  - Incoming path 2: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2042263)
  - Incoming path 3: IF ((ItemCategoryFilter <> '')) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2042263)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemCategoryFilter <> 'ALL Product Group')
- Source: AllObjects.txt:2042265
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter <> '')) = True
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 2: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = False -> IF ((ProductGroupFilter <> '')) = True
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 3: IF ((ItemCategoryFilter <> '')) = False -> IF ((ProductGroupFilter <> '')) = True
    - Unresolved incoming values: ItemCategoryFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroup.ISEMPTY
- Source: AllObjects.txt:2042268
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter <> '')) = True -> IF ((ItemCategoryFilter <> 'ALL Product Group')) = True
    - Unresolved incoming values: ProductGroup.ISEMPTY
  - Incoming path 2: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = False -> IF ((ProductGroupFilter <> '')) = True -> IF ((ItemCategoryFilter <> 'ALL Product Group')) = True
    - Unresolved incoming values: ProductGroup.ISEMPTY
  - Incoming path 3: IF ((ItemCategoryFilter <> '')) = False -> IF ((ProductGroupFilter <> '')) = True -> IF ((ItemCategoryFilter <> 'ALL Product Group')) = True
    - Unresolved incoming values: ProductGroup.ISEMPTY
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategoryAll = FALSE
- Source: AllObjects.txt:2042278
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter <> '')) = True -> IF ((ItemCategoryFilter <> 'ALL Product Group')) = True -> IF (ProductGroup.ISEMPTY) = True
    - Unresolved incoming values: ItemCategoryAll
  - Incoming path 2: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = False -> IF ((ProductGroupFilter <> '')) = True -> IF ((ItemCategoryFilter <> 'ALL Product Group')) = True -> IF (ProductGroup.ISEMPTY) = True
    - Unresolved incoming values: ItemCategoryAll
  - Incoming path 3: IF ((ItemCategoryFilter <> '')) = False -> IF ((ProductGroupFilter <> '')) = True -> IF ((ItemCategoryFilter <> 'ALL Product Group')) = True -> IF (ProductGroup.ISEMPTY) = True
    - Unresolved incoming values: ItemCategoryAll
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroupAll = FALSE
- Source: AllObjects.txt:2042280
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter <> '')) = True -> IF ((ItemCategoryFilter <> 'ALL Product Group')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (ItemCategoryAll = FALSE) = True
    - Unresolved incoming values: ProductGroupAll
  - Incoming path 2: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = False -> IF ((ProductGroupFilter <> '')) = True -> IF ((ItemCategoryFilter <> 'ALL Product Group')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (ItemCategoryAll = FALSE) = True
    - Unresolved incoming values: ProductGroupAll
  - Incoming path 3: IF ((ItemCategoryFilter <> '')) = False -> IF ((ProductGroupFilter <> '')) = True -> IF ((ItemCategoryFilter <> 'ALL Product Group')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (ItemCategoryAll = FALSE) = True
    - Unresolved incoming values: ProductGroupAll
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 18 — Customer | READ | 1 | 1 |
| Table 27 — Item | READ | 5 | 1 |
| Table 32 — Item Ledger Entry | READ | 9 | 1 |
| Table 5722 — Item Category | READ | 2 | 1 |
| Table 5723 — Product Group | READ | 5 | 1 |
| Table 5744 — Transfer Shipment Header | READ | 2 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 5 | 1 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 50067 — Outstanding Loan | SOURCE | 1 | 1 |
| Table 5746 — Transfer Receipt Header | SOURCE | 1 | 1 |
| Table 5747 — Transfer Receipt Line | SOURCE | 1 | 1 |
| Table 5748 — Inventory Comment Line | SOURCE | 1 | 1 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 27 — Item | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 4 | 1 |
| Table 50014 — P2B Line | VAR | 1 | 1 |
| Table 5722 — Item Category | VAR | 1 | 1 |
| Table 5723 — Product Group | VAR | 2 | 1 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 1 |
| Table 5745 — Transfer Shipment Line | VAR | 1 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 1 |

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

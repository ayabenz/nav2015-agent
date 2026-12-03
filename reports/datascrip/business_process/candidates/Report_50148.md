# NAV Business Process: Report 50148

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50148`
- Maximum call depth: `2`
- Procedures discovered: `5`
- CALL edges: `5`
- Procedures with condition analysis: `5`
- Table metadata loaded: `7`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 5 |
| Call edges | 5 |
| Tables referenced | 10 |
| Unresolved call targets | 0 |
| Table usage READ | 30 |
| Table usage SOURCE | 5 |
| Table usage VAR | 11 |
| Source effect error | 2 |
| Source effect exit | 5 |
| Source effect record_filter | 21 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Report 50148.ValidateGroup

- Depth: 0
- Call path: Report 50148.ValidateGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182408` — `ILETemp.SETFILTER("Salesperson Code", Sales);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182409` — `ILETemp.SETFILTER("Document No.", DocNo);`
- **record_filter** — IF (ItemFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182411` — `ILETemp.SETFILTER("Item No.", ItemFilter);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182413` — `EXIT(ILETemp.FINDFIRST);`

---

### Report 50148.ValidateGroupNew

- Depth: 0
- Call path: Report 50148.ValidateGroupNew
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182374` — `QryRekapGroup.SETFILTER(filter_trh_sales, Sales);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182375` — `QryRekapGroup.SETFILTER(filter_trh_no, DocNo);`
- **record_filter** — IF (ItemFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182377` — `QryRekapGroup.SETFILTER(filter_itemno, ItemFilter);`
- **exit** — IF (IS_VALID AND (sisa <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182387` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182393` — `EXIT(LResult);`

---

### Report 50148.ValidateGroupOld

- Depth: 0
- Call path: Report 50148.ValidateGroupOld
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
  - Evidence: `AllObjects.txt:2182310` — `TransRecLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182311` — `TransRecLine.SETCURRENTKEY("Document No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182312` — `TransRecLine.SETFILTER("Document No.",DocNo);`
- **record_filter** — IF ((ItemFilter <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182314` — `TransRecLine.SETFILTER("Item No.",ItemFilter);`
- **record_filter** — IF (LResult AND (ShowAll = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182328` — `ItemLedgEntry.SETRANGE("Document Type", ItemLedgEntry."Document Type"::"Transfer Receipt");`
- **record_filter** — IF (LResult AND (ShowAll = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182329` — `ItemLedgEntry.SETRANGE("Location Code", TransRecLine."In-Transit Code");`
- **record_filter** — IF (LResult AND (ShowAll = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182330` — `ItemLedgEntry.SETRANGE("Document No.", TransRecLine."Document No.");`
- **record_filter** — IF (LResult AND (ShowAll = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182331` — `ItemLedgEntry.SETRANGE("Document Line No.", TransRecLine."Line No.");`
- **record_filter** — IF (LResult AND (ShowAll = FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182336` — `ItemLedgEntry3.SETRANGE("Applies-to Entry",ItemLedgEntry."Entry No." + 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182350` — `EXIT(LResult);`

---

### Report 50148.ValidateReport

- Depth: 0
- Call path: Report 50148.ValidateReport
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
  - Evidence: `AllObjects.txt:2182271` — `ItemCategory.SETFILTER(Code,ItemCategoryFilter);`
- **error** — IF ((ItemCategoryFilter <> '')) THEN → IF (ItemCategory.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182273` — `ERROR('Item Category Filter not valid !');`
- **record_filter** — IF ((ProductGroupFilter <> '')) THEN → IF ((ItemCategoryFilter <> 'ALL Product Group')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182282` — `ProductGroup.SETFILTER("Item Category Code", ItemCategoryFilter);`
- **record_filter** — IF ((ProductGroupFilter <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182283` — `ProductGroup.SETFILTER(Code,ProductGroupFilter);`
- **error** — IF ((ProductGroupFilter <> '')) THEN → IF (ProductGroup.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182285` — `ERROR('Product Group Filter not valid !');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182293` — `ItemGlobal.SETCURRENTKEY("Item Category Code","Product Group Code");`
- **record_filter** — IF (ItemCategoryAll = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182295` — `ItemGlobal.SETFILTER("Item Category Code",ItemCategoryFilter);`
- **record_filter** — IF (ProductGroupAll = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182297` — `ItemGlobal.SETFILTER("Product Group Code",ProductGroupFilter);`

---

### Report 50148.ValidItem

- Depth: 0
- Call path: Report 50148.ValidItem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182359` — `EXIT(ItemGlobal.GET(ItemNo));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2182359` — `EXIT(ItemGlobal.GET(ItemNo));`

---

## 4. Condition-to-data lineage

### Report 50148.ValidateGroup

IF condition: ItemFilter <> ''
- Source: AllObjects.txt:2182410
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50148.ValidateGroupNew

IF condition: ItemFilter <> ''
- Source: AllObjects.txt:2182376
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IS_VALID AND (sisa <> 0)
- Source: AllObjects.txt:2182385
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemFilter <> '') = True
    - sisa := ABS(QryRekapGroup.itempinjam_qty) - ABS(QryRekapGroup.itemkembali_qty) (source line 2182384)
      - Upstream QryRekapGroup.itempinjam_qty has no tracked assignment on this path
      - Upstream QryRekapGroup.itemkembali_qty has no tracked assignment on this path
    - Unresolved incoming values: IS_VALID
  - Incoming path 2: IF (ItemFilter <> '') = False
    - sisa := ABS(QryRekapGroup.itempinjam_qty) - ABS(QryRekapGroup.itemkembali_qty) (source line 2182384)
      - Upstream QryRekapGroup.itempinjam_qty has no tracked assignment on this path
      - Upstream QryRekapGroup.itemkembali_qty has no tracked assignment on this path
    - Unresolved incoming values: IS_VALID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50148.ValidateGroupOld

IF condition: (ItemFilter <> '')
- Source: AllObjects.txt:2182313
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransRecLine.FINDFIRST
- Source: AllObjects.txt:2182316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemFilter <> '')) = True
    - Unresolved incoming values: TransRecLine.FINDFIRST
  - Incoming path 2: IF ((ItemFilter <> '')) = False
    - Unresolved incoming values: TransRecLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResult AND (ShowAll = FALSE)
- Source: AllObjects.txt:2182320
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = True
    - Unresolved incoming values: LResult, ShowAll
  - Incoming path 2: IF ((ItemFilter <> '')) = False -> IF (TransRecLine.FINDFIRST) = True
    - Unresolved incoming values: LResult, ShowAll
  - Incoming path 3: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = False
    - LResult := FALSE (source line 2182309)
    - Unresolved incoming values: ShowAll
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDFIRST
- Source: AllObjects.txt:2182332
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
- Source: AllObjects.txt:2182337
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
- Source: AllObjects.txt:2182344
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = True -> IF (LResult AND (ShowAll = FALSE)) = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (ItemLedgEntry3.FINDFIRST) = True
    - QuantityRet := TrQty - InvQty (source line 2182342)
      - Depends on TrQty assigned 0 at line 2182322
      - Depends on InvQty assigned 0 at line 2182324
  - Incoming path 2: IF ((ItemFilter <> '')) = False -> IF (TransRecLine.FINDFIRST) = True -> IF (LResult AND (ShowAll = FALSE)) = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (ItemLedgEntry3.FINDFIRST) = True
    - QuantityRet := TrQty - InvQty (source line 2182342)
      - Depends on TrQty assigned 0 at line 2182322
      - Depends on InvQty assigned 0 at line 2182324
  - Incoming path 3: IF ((ItemFilter <> '')) = True -> IF (TransRecLine.FINDFIRST) = False -> IF (LResult AND (ShowAll = FALSE)) = True -> IF (ItemLedgEntry.FINDFIRST) = True -> IF (ItemLedgEntry3.FINDFIRST) = True
    - QuantityRet := TrQty - InvQty (source line 2182342)
      - Depends on TrQty assigned 0 at line 2182322
      - Depends on InvQty assigned 0 at line 2182324
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50148.ValidateReport

IF condition: (ItemCategoryFilter <> '')
- Source: AllObjects.txt:2182270
- Assignment provenance: path_specific; symbolic only, not evaluated
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 2182269)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategory.ISEMPTY
- Source: AllObjects.txt:2182272
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryFilter <> '')) = True
    - Unresolved incoming values: ItemCategory.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ProductGroupFilter <> '')
- Source: AllObjects.txt:2182280
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2182279)
  - Incoming path 2: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2182279)
  - Incoming path 3: IF ((ItemCategoryFilter <> '')) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2182279)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemCategoryFilter <> 'ALL Product Group')
- Source: AllObjects.txt:2182281
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter <> '')) = True
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 2: IF ((ItemCategoryFilter <> '')) = True -> IF (ItemCategory.ISEMPTY) = False -> IF ((ProductGroupFilter <> '')) = True
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 3: IF ((ItemCategoryFilter <> '')) = False -> IF ((ProductGroupFilter <> '')) = True
    - Unresolved incoming values: ItemCategoryFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroup.ISEMPTY
- Source: AllObjects.txt:2182284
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
- Source: AllObjects.txt:2182294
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
- Source: AllObjects.txt:2182296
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
| Table 27 — Item | READ | 4 | 1 |
| Table 32 — Item Ledger Entry | READ | 15 | 1 |
| Table 5722 — Item Category | READ | 2 | 1 |
| Table 5723 — Product Group | READ | 3 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 5 | 1 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 50067 — Outstanding Loan | SOURCE | 1 | 1 |
| Table 5746 — Transfer Receipt Header | SOURCE | 1 | 1 |
| Table 5747 — Transfer Receipt Line | SOURCE | 1 | 1 |
| Table 5748 — Inventory Comment Line | SOURCE | 1 | 1 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 27 — Item | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 5 | 1 |
| Table 5722 — Item Category | VAR | 1 | 1 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 1 |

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

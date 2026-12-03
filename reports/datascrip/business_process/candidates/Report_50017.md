# NAV Business Process: Report 50017

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50017`
- Maximum call depth: `2`
- Procedures discovered: `10`
- CALL edges: `11`
- Procedures with condition analysis: `10`
- Table metadata loaded: `23`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 10 |
| Call edges | 11 |
| Tables referenced | 27 |
| Unresolved call targets | 0 |
| Table usage READ | 77 |
| Table usage REF | 6 |
| Table usage SOURCE | 3 |
| Table usage VAR | 27 |
| Source effect error | 3 |
| Source effect exit | 15 |
| Source effect record_filter | 20 |

## 3. Procedure call paths

### Report 50017.ExistChargeItem

- Depth: 0
- Call path: Report 50017.ExistChargeItem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((ItemCategoryAll) AND (ProductGroupAll)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862653` — `EXIT(Result)`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862661` — `EXIT(Result);`

---

### Report 50017.ExistGLAccount

- Depth: 0
- Call path: Report 50017.ExistGLAccount
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862666` — `GLAccountGlobal.SETRANGE("No.",ItemNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862667` — `EXIT(NOT GLAccountGlobal.ISEMPTY);`

---

### Report 50017.ExistItem

- Depth: 0
- Call path: Report 50017.ExistItem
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
  - Evidence: `AllObjects.txt:1862525` — `gItem.SETRANGE("No.",ItemNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862526` — `EXIT(NOT gItem.ISEMPTY);`

---

### Report 50017.ExistResource

- Depth: 0
- Call path: Report 50017.ExistResource
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862642` — `gResource.SETRANGE("No.", ResourceNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862643` — `EXIT(NOT gResource.ISEMPTY);`

---

### Report 50017.FindArea

- Depth: 0
- Call path: Report 50017.FindArea
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 349 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862618` — `Area.SETRANGE(Code,PCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862619` — `EXIT(NOT Area.ISEMPTY);`

---

### Report 50017.FindItemCategory

- Depth: 0
- Call path: Report 50017.FindItemCategory
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5722 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862624` — `ItemCategory.SETRANGE(Code,PCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862625` — `EXIT(NOT ItemCategory.ISEMPTY);`

---

### Report 50017.FindProductGroup

- Depth: 0
- Call path: Report 50017.FindProductGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5722 | READ | 2 |
| Table 5723 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862631` — `ItemCategory.SETRANGE(Code,PItemCategoryCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862634` — `ProductGroup.SETRANGE("Item Category Code",PItemCategoryCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862635` — `ProductGroup.SETRANGE(Code,PProductGroupCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862637` — `EXIT((NOT ProductGroup.ISEMPTY) AND (NOT ItemCategory.ISEMPTY));`

---

### Report 50017.ValidateReport

- Depth: 0
- Call path: Report 50017.ValidateReport
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | READ | 3 |
| Table 27 | READ | 4 |
| Table 349 | READ | 3 |
| Table 5722 | READ | 2 |
| Table 5723 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862534` — `Area.SETRANGE("Dimension Code", 'AREA');`
- **record_filter** — IF (AreaFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862537` — `Area.SETFILTER(Code,AreaFilter);`
- **error** — IF (Area.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862540` — `ERROR('Area Filter not valid !')`
- **record_filter** — IF (ItemCategoryFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862554` — `ItemCategory.SETFILTER(Code,ItemCategoryFilter);`
- **error** — IF (ItemCategory.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862558` — `ERROR('Item Category Filter not valid !')`
- **record_filter** — IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) THEN → IF ((ItemCategoryFilter <> 'ALL PRODUCT GROUP')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862573` — `ProductGroup.SETFILTER("Item Category Code",ItemCategoryFilter);`
- **record_filter** — IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) THEN → IF ((ProductGroupFilter <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862575` — `ProductGroup.SETFILTER(Code,ProductGroupFilter);`
- **error** — IF (ProductGroup.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862579` — `ERROR('Product Group Filter not valid !')`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("No.") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862593` — `gItem.SETFILTER("No.", Item.GETFILTER("No."));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Global Dimension 1 Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862595` — `gItem.SETFILTER("Global Dimension 1 Code", Item.GETFILTER("Global Dimension 1 Code"));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Item Category Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862597` — `gItem.SETFILTER("Item Category Code", Item.GETFILTER("Item Category Code"));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Product Group Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862599` — `gItem.SETFILTER("Product Group Code", Item.GETFILTER("Product Group Code"));`
- **record_filter** — IF (Item.GETFILTER("Global Dimension 1 Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862607` — `gResource.SETFILTER("Global Dimension 1 Code", Item.GETFILTER("Global Dimension 1 Code"));`
- **record_filter** — IF (Item.GETFILTER("Item Category Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862610` — `gResource.SETFILTER("Item Category Code", Item.GETFILTER("Item Category Code"));`
- **record_filter** — IF (Item.GETFILTER("Product Group Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1862612` — `gResource.SETFILTER("Product Group Code", Item.GETFILTER("Product Group Code"));`

---

### Codeunit 1.MakeDateFilter

- Depth: 1
- Call path: Report 50017 → Codeunit 1.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2743879` — `EXIT(TextManagement.MakeDateFilter(DateFilterText));`

---

### Codeunit 41.MakeDateFilter

- Depth: 2
- Call path: Report 50017 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — IF (DateFilterText = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761351` — `EXIT(0);`
- **exit** — IF (StringPosition = 0) THEN → IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761356` — `EXIT(i);`
- **exit** — IF (StringPosition = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761362` — `EXIT(0);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761368` — `EXIT(i);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761377` — `EXIT(StringPosition + i - 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2761382` — `EXIT(0);`

---

## 4. Condition-to-data lineage

### Report 50017.ExistChargeItem

IF condition: (ItemCategoryAll) AND (ProductGroupAll)
- Source: AllObjects.txt:1862652
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemCategoryAll) AND (NOT ProductGroupAll)
- Source: AllObjects.txt:1862654
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT ItemCategoryAll) AND (ProductGroupAll)
- Source: AllObjects.txt:1862656
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False -> IF ((ItemCategoryAll) AND (NOT ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT ItemCategoryAll) AND (NOT ProductGroupAll)
- Source: AllObjects.txt:1862658
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False -> IF ((ItemCategoryAll) AND (NOT ProductGroupAll)) = False -> IF ((NOT ItemCategoryAll) AND (ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50017.ValidateReport

IF condition: AreaFilter <> ''
- Source: AllObjects.txt:1862536
- Assignment provenance: path_specific; symbolic only, not evaluated
    - AreaFilter := Item.GETFILTER("Global Dimension 2 Code") (source line 1862535)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Area.ISEMPTY
- Source: AllObjects.txt:1862539
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True
    - Unresolved incoming values: Area.ISEMPTY
  - Incoming path 2: IF (AreaFilter <> '') = False
    - Unresolved incoming values: Area.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AreaFilter = ''
- Source: AllObjects.txt:1862542
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False
    - AreaFilter := Item.GETFILTER("Global Dimension 2 Code") (source line 1862535)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = False
    - AreaFilter := Item.GETFILTER("Global Dimension 2 Code") (source line 1862535)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategoryFilter <> ''
- Source: AllObjects.txt:1862552
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 1862551)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 1862551)
  - Incoming path 3: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 1862551)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategory.ISEMPTY
- Source: AllObjects.txt:1862557
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True
    - Unresolved incoming values: ItemCategory.ISEMPTY
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True
    - Unresolved incoming values: ItemCategory.ISEMPTY
  - Incoming path 3: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True
    - Unresolved incoming values: ItemCategory.ISEMPTY
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategoryFilter = ''
- Source: AllObjects.txt:1862560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = False
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 1862551)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = False
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 1862551)
  - Incoming path 3: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = False
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 1862551)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')
- Source: AllObjects.txt:1862570
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 1862569)
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 1862569)
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 3: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 1862569)
    - Unresolved incoming values: ItemCategoryFilter
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemCategoryFilter <> 'ALL PRODUCT GROUP')
- Source: AllObjects.txt:1862572
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 3: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True
    - Unresolved incoming values: ItemCategoryFilter
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ProductGroupFilter <> '')
- Source: AllObjects.txt:1862574
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL PRODUCT GROUP')) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 1862569)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL PRODUCT GROUP')) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 1862569)
  - Incoming path 3: IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL PRODUCT GROUP')) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 1862569)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroup.ISEMPTY
- Source: AllObjects.txt:1862578
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ProductGroup.ISEMPTY
  - Incoming path 2: CASE 
    - Unresolved incoming values: ProductGroup.ISEMPTY
  - Incoming path 3: CASE 
    - Unresolved incoming values: ProductGroup.ISEMPTY
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroupFilter = ''
- Source: AllObjects.txt:1862581
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ProductGroup.ISEMPTY) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 1862569)
  - Incoming path 2: CASE  -> IF (ProductGroup.ISEMPTY) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 1862569)
  - Incoming path 3: CASE  -> IF (ProductGroup.ISEMPTY) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 1862569)
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTERS <> ''
- Source: AllObjects.txt:1862590
- Table field references:
  - Item.GETFILTERS: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE 
    - Unresolved incoming values: Item.GETFILTERS
  - Incoming path 2: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE 
    - Unresolved incoming values: Item.GETFILTERS
  - Incoming path 3: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE 
    - Unresolved incoming values: Item.GETFILTERS
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("No.") <> ''
- Source: AllObjects.txt:1862592
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True
  - Incoming path 2: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True
  - Incoming path 3: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Global Dimension 1 Code") <> ''
- Source: AllObjects.txt:1862594
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE 
  - Incoming path 2: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE 
  - Incoming path 3: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Item Category Code") <> ''
- Source: AllObjects.txt:1862596
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE 
  - Incoming path 2: CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE 
  - Incoming path 3: CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Product Group Code") <> ''
- Source: AllObjects.txt:1862598
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE  -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> CASE 
  - Incoming path 2: IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE  -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> CASE 
  - Incoming path 3: IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE  -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Global Dimension 1 Code") <> ''
- Source: AllObjects.txt:1862606
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> CASE  -> IF (Item.GETFILTER("Product Group Code") <> '') = True -> CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Item Category Code") <> ''
- Source: AllObjects.txt:1862609
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Product Group Code") <> ''
- Source: AllObjects.txt:1862611
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateFilter

IF condition: DateFilterText = ''
- Source: AllObjects.txt:2761350
- Assignment provenance: path_specific; symbolic only, not evaluated
    - DateFilterText := DELCHR(DateFilterText,'<>') (source line 2761349)
      - Depends on DateFilterText assigned DELCHR(DateFilterText,'<>') at line 2761349
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StringPosition = 0
- Source: AllObjects.txt:2761353
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True
    - StringPosition := STRPOS(DateFilterText,'..') (source line 2761352)
      - Upstream DateFilterText has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False
    - StringPosition := STRPOS(DateFilterText,'..') (source line 2761352)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: AllObjects.txt:2761355
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 2761354)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 2761354)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761357
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False
    - Unresolved incoming values: OK
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date1 = Date2
- Source: AllObjects.txt:2761358
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True
    - Unresolved incoming values: Date1, Date2
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: AllObjects.txt:2761367
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 2761366)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761369
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: AllObjects.txt:2761376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 2761375)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: AllObjects.txt:2761378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 112 — Sales Invoice Header | READ | 2 | 1 |
| Table 113 — Sales Invoice Line | READ | 5 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 1 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 5 | 1 |
| Table 15 — G/L Account | READ | 2 | 1 |
| Table 156 — Resource | READ | 5 | 1 |
| Table 21 — Cust. Ledger Entry | READ | 14 | 1 |
| Table 27 — Item | READ | 6 | 1 |
| Table 3 — Payment Terms | READ | 2 | 1 |
| Table 349 — Dimension Value | READ | 5 | 1 |
| Table 50 — Accounting Period | READ | 11 | 0 |
| Table 5722 — Item Category | READ | 6 | 1 |
| Table 5723 — Product Group | READ | 6 | 1 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 78 — Printer Selection | READ | 4 | 0 |
| Table 79 — Company Information | READ | 1 | 0 |
| Table 91 — User Setup | READ | 1 | 1 |
| Table 9150 — My Customer | REF | 2 | 0 |
| Table 9151 — My Vendor | REF | 2 | 0 |
| Table 9152 — My Item | REF | 2 | 0 |
| Table 13 — Salesperson/Purchaser | SOURCE | 1 | 1 |
| Table 21 — Cust. Ledger Entry | SOURCE | 1 | 1 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 112 — Sales Invoice Header | VAR | 2 | 1 |
| Table 113 — Sales Invoice Line | VAR | 1 | 1 |
| Table 114 — Sales Cr.Memo Header | VAR | 1 | 1 |
| Table 115 — Sales Cr.Memo Line | VAR | 1 | 1 |
| Table 15 — G/L Account | VAR | 1 | 1 |
| Table 156 — Resource | VAR | 1 | 1 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 21 — Cust. Ledger Entry | VAR | 3 | 1 |
| Table 254 — VAT Entry | VAR | 1 | 1 |
| Table 27 — Item | VAR | 2 | 1 |
| Table 3 — Payment Terms | VAR | 1 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 1 | 1 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 1 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 1 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 78 — Printer Selection | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 9650 — Custom Report Layout | VAR | 1 | 0 |
| Table 9651 — Report Layout Selection | VAR | 1 | 0 |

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

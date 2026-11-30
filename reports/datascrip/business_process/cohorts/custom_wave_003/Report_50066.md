# NAV Business Process: Report 50066

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50066`
- Maximum call depth: `2`
- Procedures discovered: `11`
- CALL edges: `12`
- Procedures with condition analysis: `11`
- Table metadata loaded: `22`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 11 |
| Call edges | 12 |
| Tables referenced | 26 |
| Unresolved call targets | 0 |
| Table usage READ | 72 |
| Table usage REF | 6 |
| Table usage SOURCE | 3 |
| Table usage VAR | 29 |
| Source effect error | 3 |
| Source effect exit | 15 |
| Source effect record_filter | 18 |
| Source effect record_write | 6 |

## 3. Procedure call paths

### Report 50066.ExistChargeItem

- Depth: 0
- Call path: Report 50066.ExistChargeItem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((ItemCategoryAll) AND (ProductGroupAll)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019769` — `EXIT(Result)`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019777` — `EXIT(Result);`

---

### Report 50066.ExistGLAccount

- Depth: 0
- Call path: Report 50066.ExistGLAccount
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
  - Evidence: `AllObjects.txt:2019782` — `GLAccountGlobal.SETRANGE("No.",ItemNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019783` — `EXIT(NOT GLAccountGlobal.ISEMPTY);`

---

### Report 50066.ExistItem

- Depth: 0
- Call path: Report 50066.ExistItem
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
  - Evidence: `AllObjects.txt:2019609` — `gItem.SETRANGE("No.",ItemNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019610` — `EXIT(NOT gItem.ISEMPTY);`

---

### Report 50066.ExistResource

- Depth: 0
- Call path: Report 50066.ExistResource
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
  - Evidence: `AllObjects.txt:2019758` — `gResource.SETRANGE("No.", ResourceNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019759` — `EXIT(NOT gResource.ISEMPTY);`

---

### Report 50066.FindArea

- Depth: 0
- Call path: Report 50066.FindArea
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
  - Evidence: `AllObjects.txt:2019697` — `Area.SETRANGE(Code,PCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019698` — `EXIT(NOT Area.ISEMPTY);`

---

### Report 50066.FindItemCategory

- Depth: 0
- Call path: Report 50066.FindItemCategory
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
  - Evidence: `AllObjects.txt:2019703` — `ItemCategory.SETRANGE(Code,PCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019704` — `EXIT(NOT ItemCategory.ISEMPTY);`

---

### Report 50066.FindProductGroup

- Depth: 0
- Call path: Report 50066.FindProductGroup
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
  - Evidence: `AllObjects.txt:2019710` — `ItemCategory.SETRANGE(Code,PItemCategoryCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019713` — `ProductGroup.SETRANGE("Item Category Code",PItemCategoryCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019714` — `ProductGroup.SETRANGE(Code,PProductGroupCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019716` — `EXIT((NOT ProductGroup.ISEMPTY) AND (NOT ItemCategory.ISEMPTY));`

---

### Report 50066.UpdateTotalGroup

- Depth: 0
- Call path: Report 50066.UpdateTotalGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019724` — `CurrencyTotalBuffer.MODIFY;`
- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) THEN → IF (CurrencyTotalBuffer2.GET(Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019728` — `CurrencyTotalBuffer2.MODIFY;`
- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) THEN → IF (CurrencyTotalBuffer4.GET(Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019733` — `CurrencyTotalBuffer4.MODIFY;`
- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019740` — `CurrencyTotalBuffer.INSERT;`
- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019747` — `CurrencyTotalBuffer2.INSERT;`
- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019751` — `CurrencyTotalBuffer4.INSERT;`

---

### Report 50066.ValidateReport

- Depth: 0
- Call path: Report 50066.ValidateReport
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | READ | 1 |
| Table 27 | READ | 4 |
| Table 349 | READ | 3 |
| Table 5722 | READ | 2 |
| Table 5723 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019618` — `Area.SETRANGE("Dimension Code", 'AREA');`
- **record_filter** — IF (AreaFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019621` — `Area.SETFILTER(Code,AreaFilter);`
- **error** — IF (Area.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019624` — `ERROR('Area Filter not valid !')`
- **record_filter** — IF (ItemCategoryFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019638` — `ItemCategory.SETFILTER(Code,ItemCategoryFilter);`
- **error** — IF (ItemCategory.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019642` — `ERROR('Item Category Filter not valid !')`
- **record_filter** — IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) THEN → IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019657` — `ProductGroup.SETFILTER("Item Category Code",ItemCategoryFilter);`
- **record_filter** — IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) THEN → IF ((ProductGroupFilter <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019659` — `ProductGroup.SETFILTER(Code,ProductGroupFilter);`
- **error** — IF (ProductGroup.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019663` — `ERROR('Product Group Filter not valid !')`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("No.") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019677` — `gItem.SETFILTER("No.", Item.GETFILTER("No."));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Global Dimension 1 Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019679` — `gItem.SETFILTER("Global Dimension 1 Code", Item.GETFILTER("Global Dimension 1 Code"));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Item Category Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019681` — `gItem.SETFILTER("Item Category Code", Item.GETFILTER("Item Category Code"));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Product Group Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019683` — `gItem.SETFILTER("Product Group Code", Item.GETFILTER("Product Group Code"));`
- **record_filter** — IF (Item.GETFILTER("Global Dimension 1 Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2019691` — `gResource.SETFILTER("Global Dimension 1 Code", Item.GETFILTER("Global Dimension 1 Code"));`

---

### Codeunit 1.MakeDateFilter

- Depth: 1
- Call path: Report 50066 → Codeunit 1.MakeDateFilter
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
- Call path: Report 50066 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter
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

### Report 50066.ExistChargeItem

IF condition: (ItemCategoryAll) AND (ProductGroupAll)
- Source: AllObjects.txt:2019768
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemCategoryAll) AND (NOT ProductGroupAll)
- Source: AllObjects.txt:2019770
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT ItemCategoryAll) AND (ProductGroupAll)
- Source: AllObjects.txt:2019772
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False -> IF ((ItemCategoryAll) AND (NOT ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT ItemCategoryAll) AND (NOT ProductGroupAll)
- Source: AllObjects.txt:2019774
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False -> IF ((ItemCategoryAll) AND (NOT ProductGroupAll)) = False -> IF ((NOT ItemCategoryAll) AND (ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50066.UpdateTotalGroup

IF condition: CurrencyTotalBuffer.GET(Code)
- Source: AllObjects.txt:2019721
- Table field references:
  - CurrencyTotalBuffer.GET: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyTotalBuffer2.GET(Code)
- Source: AllObjects.txt:2019726
- Table field references:
  - CurrencyTotalBuffer2.GET: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyTotalBuffer.GET(Code)) = True
    - Unresolved incoming values: Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyTotalBuffer4.GET(Code)
- Source: AllObjects.txt:2019731
- Table field references:
  - CurrencyTotalBuffer4.GET: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyTotalBuffer.GET(Code)) = True -> IF (CurrencyTotalBuffer2.GET(Code)) = True
    - Unresolved incoming values: Code
  - Incoming path 2: IF (CurrencyTotalBuffer.GET(Code)) = True -> IF (CurrencyTotalBuffer2.GET(Code)) = False
    - Unresolved incoming values: Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50066.ValidateReport

IF condition: AreaFilter <> ''
- Source: AllObjects.txt:2019620
- Assignment provenance: path_specific; symbolic only, not evaluated
    - AreaFilter := Item.GETFILTER("Global Dimension 2 Code") (source line 2019619)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Area.ISEMPTY
- Source: AllObjects.txt:2019623
- Table field references:
  - Area.ISEMPTY: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True
    - Unresolved incoming values: Area.ISEMPTY
  - Incoming path 2: IF (AreaFilter <> '') = False
    - Unresolved incoming values: Area.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AreaFilter = ''
- Source: AllObjects.txt:2019626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False
    - AreaFilter := Item.GETFILTER("Global Dimension 2 Code") (source line 2019619)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = False
    - AreaFilter := Item.GETFILTER("Global Dimension 2 Code") (source line 2019619)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategoryFilter <> ''
- Source: AllObjects.txt:2019636
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 2019635)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 2019635)
  - Incoming path 3: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 2019635)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategory.ISEMPTY
- Source: AllObjects.txt:2019641
- Table field references:
  - ItemCategory.ISEMPTY: unresolved (field_not_found)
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
- Source: AllObjects.txt:2019644
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = False
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 2019635)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = False
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 2019635)
  - Incoming path 3: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = False
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 2019635)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')
- Source: AllObjects.txt:2019654
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2019653)
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2019653)
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 3: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2019653)
    - Unresolved incoming values: ItemCategoryFilter
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemCategoryFilter <> 'ALL ITEM CATEGORY')
- Source: AllObjects.txt:2019656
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
- Source: AllObjects.txt:2019658
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2019653)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2019653)
  - Incoming path 3: IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2019653)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroup.ISEMPTY
- Source: AllObjects.txt:2019662
- Table field references:
  - ProductGroup.ISEMPTY: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True
    - Unresolved incoming values: ProductGroup.ISEMPTY
  - Incoming path 2: IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True
    - Unresolved incoming values: ProductGroup.ISEMPTY
  - Incoming path 3: IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True
    - Unresolved incoming values: ProductGroup.ISEMPTY
  - 177 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroupFilter = ''
- Source: AllObjects.txt:2019665
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2019653)
  - Incoming path 2: IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2019653)
  - Incoming path 3: IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 2019653)
  - 177 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTERS <> ''
- Source: AllObjects.txt:2019674
- Table field references:
  - Item.GETFILTERS: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True
    - Unresolved incoming values: Item.GETFILTERS
  - Incoming path 2: IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True
    - Unresolved incoming values: Item.GETFILTERS
  - Incoming path 3: IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True
    - Unresolved incoming values: Item.GETFILTERS
  - 537 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("No.") <> ''
- Source: AllObjects.txt:2019676
- Table field references:
  - Item.GETFILTER: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True
  - Incoming path 2: IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True
  - Incoming path 3: IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True
  - 537 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Global Dimension 1 Code") <> ''
- Source: AllObjects.txt:2019678
- Table field references:
  - Item.GETFILTER: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True
  - Incoming path 2: IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True
  - Incoming path 3: IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True
  - 1077 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Item Category Code") <> ''
- Source: AllObjects.txt:2019680
- Table field references:
  - Item.GETFILTER: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True
  - Incoming path 2: IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True
  - Incoming path 3: IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True -> IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True
  - 2157 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Product Group Code") <> ''
- Source: AllObjects.txt:2019682
- Table field references:
  - Item.GETFILTER: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (Item.GETFILTER("Item Category Code") <> '') = True
  - Incoming path 2: IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (Item.GETFILTER("Item Category Code") <> '') = True
  - Incoming path 3: IF ((ProductGroupFilter <> '')) = True -> IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (Item.GETFILTER("Item Category Code") <> '') = True
  - 4317 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Global Dimension 1 Code") <> ''
- Source: AllObjects.txt:2019690
- Table field references:
  - Item.GETFILTER: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> IF (Item.GETFILTER("Product Group Code") <> '') = True
  - Incoming path 2: IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> IF (Item.GETFILTER("Product Group Code") <> '') = True
  - Incoming path 3: IF (ProductGroup.ISEMPTY) = True -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> IF (Item.GETFILTER("Product Group Code") <> '') = True
  - 9177 additional incoming paths omitted.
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
| Table 113 — Sales Invoice Line | READ | 3 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 1 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 3 | 1 |
| Table 15 — G/L Account | READ | 2 | 1 |
| Table 156 — Resource | READ | 3 | 1 |
| Table 18 — Customer | READ | 1 | 1 |
| Table 21 — Cust. Ledger Entry | READ | 9 | 1 |
| Table 254 — VAT Entry | READ | 3 | 1 |
| Table 27 — Item | READ | 8 | 1 |
| Table 349 — Dimension Value | READ | 5 | 1 |
| Table 50 — Accounting Period | READ | 11 | 0 |
| Table 5722 — Item Category | READ | 6 | 1 |
| Table 5723 — Product Group | READ | 8 | 1 |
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
| Table 156 — Resource | VAR | 2 | 1 |
| Table 18 — Customer | VAR | 1 | 1 |
| Table 21 — Cust. Ledger Entry | VAR | 2 | 1 |
| Table 254 — VAT Entry | VAR | 1 | 1 |
| Table 27 — Item | VAR | 4 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 379 — Detailed Cust. Ledg. Entry | VAR | 1 | 1 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 1 |
| Table 5723 — Product Group | VAR | 2 | 1 |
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

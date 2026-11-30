# NAV Business Process: Report 50066

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50066`
- Maximum call depth: 2
- Procedures discovered: 11
- CALL edges: 12
- Procedures with condition analysis: 11
- Table metadata loaded: 22
- Traversal truncated: False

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

## 4. Aggregate table usage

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

## 5. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 6. Custom/standard NAV boundaries

No cross-origin procedure CALL transitions were found in the traced subgraph.

## 7. Evidence limitations

- Only CALL edges already present in the dependency graph are traversed.
- CALL edges targeting object nodes (for example Var.RUN) are reported as unresolved targets, not expanded into guessed procedures.
- Calls absent from the graph, dynamic dispatch, triggers and implicit side effects are not discovered.
- Missing or ambiguous source exports are reported rather than inferred.
- Depth is measured in procedure-call edges; starting all procedures of an object begins at depth zero.
- Each procedure has one shortest first-discovered call_path; alternate paths are retained in call_edges, not collapsed into a single asserted execution path.
- Branch-effect counts are syntactic source occurrences, not execution counts.
- A source-level MODIFY/INSERT/DELETE is not proof that the database change committed.
- Record filter and snapshot conclusions require explicit supported input values; absent values remain unknown.

## 8. Reproducibility

The companion JSON file contains the full trace payload, including source-resolution status,
condition trees, assignment/filter analysis, graph edges, and branch-effect evidence.

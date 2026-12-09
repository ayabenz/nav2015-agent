# NAV Business Process: Report 50061

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50061`
- Maximum call depth: `5`
- Procedures discovered: `19`
- CALL edges: `26`
- Procedures with condition analysis: `19`
- Table metadata loaded: `29`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 19 |
| Call edges | 26 |
| Tables referenced | 26 |
| Unresolved call targets | 0 |
| Table usage READ | 78 |
| Table usage REF | 6 |
| Table usage SOURCE | 3 |
| Table usage VAR | 29 |
| Source effect error | 4 |
| Source effect exit | 26 |
| Source effect record_filter | 24 |
| Source effect record_lookup | 4 |
| Source effect record_write | 6 |

## 3. Procedure call paths

### Report 50061.ExistChargeItem

- Depth: 0
- Call path: Report 50061.ExistChargeItem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((ItemCategoryAll) AND (ProductGroupAll)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:1000` — `EXIT(Result)`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50061.txt:1008` — `EXIT(Result);`

---

### Report 50061.ExistGLAccount

- Depth: 0
- Call path: Report 50061.ExistGLAccount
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
  - Evidence: `Report50061.txt:1013` — `GLAccountGlobal.SETRANGE("No.",ItemNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50061.txt:1014` — `EXIT(NOT GLAccountGlobal.ISEMPTY);`

---

### Report 50061.ExistItem

- Depth: 0
- Call path: Report 50061.ExistItem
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
  - Evidence: `Report50061.txt:830` — `gItem.SETRANGE("No.",ItemNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50061.txt:831` — `EXIT(NOT gItem.ISEMPTY);`

---

### Report 50061.ExistResource

- Depth: 0
- Call path: Report 50061.ExistResource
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
  - Evidence: `Report50061.txt:989` — `gResource.SETRANGE("No.", ResourceNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50061.txt:990` — `EXIT(NOT gResource.ISEMPTY);`

---

### Report 50061.FindArea

- Depth: 0
- Call path: Report 50061.FindArea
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
  - Evidence: `Report50061.txt:928` — `Area.SETRANGE(Code,PCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50061.txt:929` — `EXIT(NOT Area.ISEMPTY);`

---

### Report 50061.FindItemCategory

- Depth: 0
- Call path: Report 50061.FindItemCategory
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
  - Evidence: `Report50061.txt:934` — `ItemCategory.SETRANGE(Code,PCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50061.txt:935` — `EXIT(NOT ItemCategory.ISEMPTY);`

---

### Report 50061.FindProductGroup

- Depth: 0
- Call path: Report 50061.FindProductGroup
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
  - Evidence: `Report50061.txt:941` — `ItemCategory.SETRANGE(Code,PItemCategoryCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50061.txt:944` — `ProductGroup.SETRANGE("Item Category Code",PItemCategoryCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50061.txt:945` — `ProductGroup.SETRANGE(Code,PProductGroupCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50061.txt:947` — `EXIT((NOT ProductGroup.ISEMPTY) AND (NOT ItemCategory.ISEMPTY));`

---

### Report 50061.UpdateTotalGroup

- Depth: 0
- Call path: Report 50061.UpdateTotalGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:955` — `CurrencyTotalBuffer.MODIFY;`
- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) THEN → IF (CurrencyTotalBuffer2.GET(Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:959` — `CurrencyTotalBuffer2.MODIFY;`
- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) THEN → IF (CurrencyTotalBuffer4.GET(Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:964` — `CurrencyTotalBuffer4.MODIFY;`
- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:971` — `CurrencyTotalBuffer.INSERT;`
- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:978` — `CurrencyTotalBuffer2.INSERT;`
- **record_write** — IF (CurrencyTotalBuffer.GET(Code)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:982` — `CurrencyTotalBuffer4.INSERT;`

---

### Report 50061.ValidateReport

- Depth: 0
- Call path: Report 50061.ValidateReport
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
  - Evidence: `Report50061.txt:839` — `Area.SETRANGE("Dimension Code", 'AREA');`
- **record_filter** — IF (AreaFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:842` — `Area.SETFILTER(Code,AreaFilter);`
- **error** — IF (Area.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:845` — `ERROR('Area Filter not valid !')`
- **record_filter** — IF (ItemCategoryFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:859` — `ItemCategory.SETFILTER(Code,ItemCategoryFilter);`
- **error** — IF (ItemCategory.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:863` — `ERROR('Item Category Filter not valid !')`
- **record_filter** — IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) THEN → IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:878` — `ProductGroup.SETFILTER("Item Category Code",ItemCategoryFilter);`
- **record_filter** — IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) THEN → IF ((ProductGroupFilter <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:880` — `ProductGroup.SETFILTER(Code,ProductGroupFilter);`
- **error** — IF (ProductGroup.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:884` — `ERROR('Product Group Filter not valid !')`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("No.") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:898` — `gItem.SETFILTER("No.", Item.GETFILTER("No."));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Global Dimension 1 Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:900` — `gItem.SETFILTER("Global Dimension 1 Code", Item.GETFILTER("Global Dimension 1 Code"));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Item Category Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:902` — `gItem.SETFILTER("Item Category Code", Item.GETFILTER("Item Category Code"));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Product Group Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:904` — `gItem.SETFILTER("Product Group Code", Item.GETFILTER("Product Group Code"));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Global Dimension 1 Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:915` — `gResource.SETFILTER("Global Dimension 1 Code", Item.GETFILTER("Global Dimension 1 Code"));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Item Category Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:917` — `gResource.SETFILTER("Item Category Code", Item.GETFILTER("Item Category Code"));`
- **record_filter** — IF (Item.GETFILTERS <> '') THEN → IF (Item.GETFILTER("Product Group Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50061.txt:919` — `gResource.SETFILTER("Product Group Code", Item.GETFILTER("Product Group Code"));`

---

### Codeunit 1.MakeDateFilter

- Depth: 1
- Call path: Report 50061 → Codeunit 1.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit1.txt:113` — `EXIT(TextManagement.MakeDateFilter(DateFilterText));`

---

### Codeunit 41.MakeDateFilter

- Depth: 2
- Call path: Report 50061 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — IF (DateFilterText = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:300` — `EXIT(0);`
- **exit** — IF (StringPosition = 0) THEN → IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:305` — `EXIT(i);`
- **exit** — IF (StringPosition = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:311` — `EXIT(0);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:317` — `EXIT(i);`
- **exit** — IF (i <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:326` — `EXIT(StringPosition + i - 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:331` — `EXIT(0);`

---

### Codeunit 41.MakeDateFilter2

- Depth: 3
- Call path: Report 50061 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:404` — `EXIT(Position);`

---

### Codeunit 41.ReadCharacter

- Depth: 3
- Call path: Report 50061 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.ReadCharacter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 41.FindDate

- Depth: 4
- Call path: Report 50061 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:543` — `EXIT(TRUE);`

---

### Codeunit 41.FindDates

- Depth: 4
- Call path: Report 50061 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindDates
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:559` — `EXIT(TRUE);`

---

### Codeunit 41.FindPeriod

- Depth: 4
- Call path: Report 50061 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — IF (FindYear) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:491` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE)`
- **record_filter** — IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:493` — `AccountingPeriod.SETRANGE("New Fiscal Year");`
- **record_lookup** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:503` — `AccountingPeriod.FINDFIRST`
- **record_filter** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:505` — `AccountingPeriod.SETRANGE("New Fiscal Year",TRUE);`
- **record_lookup** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:507` — `AccountingPeriod.FIND('=<');`
- **record_filter** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN → IF (FindYear) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:508` — `AccountingPeriod.SETRANGE("New Fiscal Year");`
- **record_lookup** — IF (Sign = '') THEN → IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:513` — `AccountingPeriod.FIND('=<');`
- **exit** — IF (Sign = '') ELSE → IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:517` — `EXIT(TRUE);`
- **record_lookup** — IF (Sign = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:521` — `AccountingPeriod.FIND('=<');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:532` — `EXIT(TRUE);`

---

### Codeunit 41.FindText

- Depth: 4
- Call path: Report 50061 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Position = Position2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:569` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:571` — `EXIT(TRUE);`

---

### Codeunit 41.ReadNumeral

- Depth: 5
- Call path: Report 50061 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod → Codeunit 41.ReadNumeral
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Position2 = Position) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:591` — `EXIT(FALSE);`
- **error** — IF ((Numeral < 1) OR (Numeral > 999)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:597` — `ERROR(NumeralOutOfRangeError);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:598` — `EXIT(TRUE);`

---

### Codeunit 41.ReadSymbol

- Depth: 5
- Call path: Report 50061 → Codeunit 1.MakeDateFilter → Codeunit 41.MakeDateFilter → Codeunit 41.MakeDateFilter2 → Codeunit 41.FindPeriod → Codeunit 41.ReadSymbol
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Token <> COPYSTR(Text,Position,STRLEN(Token))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:577` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit41.txt:580` — `EXIT(TRUE);`

---

## 4. Condition-to-data lineage

### Report 50061.ExistChargeItem

IF condition: (ItemCategoryAll) AND (ProductGroupAll)
- Source: Report50061.txt:999
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemCategoryAll) AND (NOT ProductGroupAll)
- Source: Report50061.txt:1001
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT ItemCategoryAll) AND (ProductGroupAll)
- Source: Report50061.txt:1003
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False -> IF ((ItemCategoryAll) AND (NOT ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT ItemCategoryAll) AND (NOT ProductGroupAll)
- Source: Report50061.txt:1005
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False -> IF ((ItemCategoryAll) AND (NOT ProductGroupAll)) = False -> IF ((NOT ItemCategoryAll) AND (ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50061.UpdateTotalGroup

IF condition: CurrencyTotalBuffer.GET(Code)
- Source: Report50061.txt:952
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyTotalBuffer2.GET(Code)
- Source: Report50061.txt:957
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyTotalBuffer.GET(Code)) = True
    - Unresolved incoming values: Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyTotalBuffer4.GET(Code)
- Source: Report50061.txt:962
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrencyTotalBuffer.GET(Code)) = True -> IF (CurrencyTotalBuffer2.GET(Code)) = True
    - Unresolved incoming values: Code
  - Incoming path 2: IF (CurrencyTotalBuffer.GET(Code)) = True -> IF (CurrencyTotalBuffer2.GET(Code)) = False
    - Unresolved incoming values: Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50061.ValidateReport

IF condition: AreaFilter <> ''
- Source: Report50061.txt:841
- Assignment provenance: path_specific; symbolic only, not evaluated
    - AreaFilter := Item.GETFILTER("Global Dimension 2 Code") (source line 840)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Area.ISEMPTY
- Source: Report50061.txt:844
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True
    - Unresolved incoming values: Area.ISEMPTY
  - Incoming path 2: IF (AreaFilter <> '') = False
    - Unresolved incoming values: Area.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AreaFilter = ''
- Source: Report50061.txt:847
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False
    - AreaFilter := Item.GETFILTER("Global Dimension 2 Code") (source line 840)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = False
    - AreaFilter := Item.GETFILTER("Global Dimension 2 Code") (source line 840)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategoryFilter <> ''
- Source: Report50061.txt:857
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 856)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 856)
  - Incoming path 3: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 856)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategory.ISEMPTY
- Source: Report50061.txt:862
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
- Source: Report50061.txt:865
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = False
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 856)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = False
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 856)
  - Incoming path 3: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = False
    - ItemCategoryFilter := Item.GETFILTER("Item Category Code") (source line 856)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')
- Source: Report50061.txt:875
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 874)
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 874)
    - Unresolved incoming values: ItemCategoryFilter
  - Incoming path 3: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 874)
    - Unresolved incoming values: ItemCategoryFilter
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemCategoryFilter <> 'ALL ITEM CATEGORY')
- Source: Report50061.txt:877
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
- Source: Report50061.txt:879
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AreaFilter <> '') = True -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 874)
  - Incoming path 2: IF (AreaFilter <> '') = False -> IF (Area.ISEMPTY) = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 874)
  - Incoming path 3: IF (Area.ISEMPTY) = False -> IF (AreaFilter = '') = True -> IF (ItemCategoryFilter <> '') = True -> IF (ItemCategory.ISEMPTY) = True -> IF ((ProductGroupFilter<>'') OR (ItemCategoryFilter<>'')) = True -> IF ((ItemCategoryFilter <> 'ALL ITEM CATEGORY')) = True
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 874)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroup.ISEMPTY
- Source: Report50061.txt:883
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
- Source: Report50061.txt:886
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ProductGroup.ISEMPTY) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 874)
  - Incoming path 2: CASE  -> IF (ProductGroup.ISEMPTY) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 874)
  - Incoming path 3: CASE  -> IF (ProductGroup.ISEMPTY) = False
    - ProductGroupFilter := Item.GETFILTER("Product Group Code") (source line 874)
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTERS <> ''
- Source: Report50061.txt:895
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
- Source: Report50061.txt:897
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True
  - Incoming path 2: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True
  - Incoming path 3: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Global Dimension 1 Code") <> ''
- Source: Report50061.txt:899
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE 
  - Incoming path 2: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE 
  - Incoming path 3: CASE  -> IF (ProductGroup.ISEMPTY) = True -> CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Item Category Code") <> ''
- Source: Report50061.txt:901
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE 
  - Incoming path 2: CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE 
  - Incoming path 3: CASE  -> IF (Item.GETFILTERS <> '') = True -> IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Product Group Code") <> ''
- Source: Report50061.txt:903
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE  -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> CASE 
  - Incoming path 2: IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE  -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> CASE 
  - Incoming path 3: IF (Item.GETFILTER("No.") <> '') = True -> CASE  -> IF (Item.GETFILTER("Global Dimension 1 Code") <> '') = True -> CASE  -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTERS <> ''
- Source: Report50061.txt:912
- Table field references:
  - Item.GETFILTERS: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Item.GETFILTER("Item Category Code") <> '') = True -> CASE  -> IF (Item.GETFILTER("Product Group Code") <> '') = True -> CASE  -> CASE 
    - Unresolved incoming values: Item.GETFILTERS
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Item.GETFILTERS
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Item.GETFILTERS
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Global Dimension 1 Code") <> ''
- Source: Report50061.txt:914
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GETFILTER("Item Category Code") <> '') = True -> CASE  -> IF (Item.GETFILTER("Product Group Code") <> '') = True -> CASE  -> CASE  -> IF (Item.GETFILTERS <> '') = True
  - Incoming path 2: CASE  -> CASE  -> IF (Item.GETFILTERS <> '') = True
  - Incoming path 3: CASE  -> CASE  -> IF (Item.GETFILTERS <> '') = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Item Category Code") <> ''
- Source: Report50061.txt:916
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Product Group Code") <> ''
- Source: Report50061.txt:918
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateFilter

IF condition: DateFilterText = ''
- Source: Codeunit41.txt:299
- Assignment provenance: path_specific; symbolic only, not evaluated
    - DateFilterText := DELCHR(DateFilterText,'<>') (source line 298)
      - Depends on DateFilterText assigned DELCHR(DateFilterText,'<>') at line 298
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StringPosition = 0
- Source: Codeunit41.txt:302
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True
    - StringPosition := STRPOS(DateFilterText,'..') (source line 301)
      - Upstream DateFilterText has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False
    - StringPosition := STRPOS(DateFilterText,'..') (source line 301)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i <> 0
- Source: Codeunit41.txt:304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 303)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True
    - i := MakeDateFilter2(OK,Date1,Date2,DateFilterText) (source line 303)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Codeunit41.txt:306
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
- Source: Codeunit41.txt:307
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
- Source: Codeunit41.txt:316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 315)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (DateFilterText = '') = False -> IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 315)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (DateFilterText = '') = True -> IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text1) (source line 315)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Codeunit41.txt:318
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
- Source: Codeunit41.txt:325
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 324)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 2: IF (StringPosition = 0) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 324)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - Incoming path 3: IF (StringPosition = 0) = True -> IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True
    - i := MakeDateFilter2(OK,Date1,Date2,Text2) (source line 324)
      - Upstream OK has no tracked assignment on this path
      - Upstream Date1 has no tracked assignment on this path
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Codeunit41.txt:327
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 2: IF (i <> 0) = True -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - Incoming path 3: IF (i <> 0) = False -> IF (OK) = True -> IF (Date1 = Date2) = True -> IF (i <> 0) = True -> IF (OK) = True -> IF (i <> 0) = True
    - Unresolved incoming values: OK
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.MakeDateFilter2

IF condition: EVALUATE(DateFormula,DateFilterText)
- Source: Codeunit41.txt:342
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DateFormula, DateFilterText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position = 0
- Source: Codeunit41.txt:347
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = False
    - Position := STRPOS(DateFilterText,'+') (source line 346)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position > 0
- Source: Codeunit41.txt:350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True
    - Position := STRPOS(DateFilterText,'-') (source line 348)
      - Upstream DateFilterText has no tracked assignment on this path
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False
    - Position := STRPOS(DateFilterText,'+') (source line 346)
      - Upstream DateFilterText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EVALUATE(DateFormula,RemainderOfText)
- Source: Codeunit41.txt:352
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True
    - RemainderOfText := DELCHR(COPYSTR(DateFilterText,Position)) (source line 351)
      - Upstream DateFilterText has no tracked assignment on this path
      - Upstream Position has no tracked assignment on this path
    - Unresolved incoming values: DateFormula
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True
    - RemainderOfText := DELCHR(COPYSTR(DateFilterText,Position)) (source line 351)
      - Upstream DateFilterText has no tracked assignment on this path
      - Upstream Position has no tracked assignment on this path
    - Unresolved incoming values: DateFormula
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PartOfText <> ''
- Source: Codeunit41.txt:363
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True
    - Unresolved incoming values: PartOfText
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True
    - Unresolved incoming values: PartOfText
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True
    - Unresolved incoming values: PartOfText
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PartOfText
- Source: Codeunit41.txt:364
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)
- Source: Codeunit41.txt:387
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = False
    - Unresolved incoming values: DateFilterText, Date1
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False
    - Unresolved incoming values: DateFilterText, Date1
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False
    - Unresolved incoming values: DateFilterText, Date1
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainderOfText <> ''
- Source: Codeunit41.txt:392
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = False -> IF ((DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)) = False
    - Unresolved incoming values: RemainderOfText
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = True -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False -> IF ((DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)) = False
    - Unresolved incoming values: RemainderOfText
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = False -> IF (Position = 0) = False -> IF (Position > 0) = True -> IF (EVALUATE(DateFormula,RemainderOfText)) = True -> IF (PartOfText <> '') = False -> IF ((DateFilterText <> '') AND EVALUATE(Date1,DateFilterText)) = False
    - Unresolved incoming values: RemainderOfText
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK AND (RemainderOfText <> '')
- Source: Codeunit41.txt:400
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = True -> CASE PartOfText IN (COPYSTR('PERIOD',1,STRLEN(PartOfText)),COPYSTR(PeriodText,1,STRLEN(PartOfText)))
    - Unresolved incoming values: OK, RemainderOfText
  - Incoming path 2: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = True -> CASE PartOfText IN (COPYSTR('YEAR',1,STRLEN(PartOfText)),COPYSTR(YearText,1,STRLEN(PartOfText)))
    - Unresolved incoming values: OK, RemainderOfText
  - Incoming path 3: IF (EVALUATE(DateFormula,DateFilterText)) = True -> IF (PartOfText <> '') = True -> CASE PartOfText IN (COPYSTR('TODAY',1,STRLEN(PartOfText)),COPYSTR(TodayText,1,STRLEN(PartOfText)))
    - Unresolved incoming values: OK, RemainderOfText
  - 95 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.FindDate

IF condition: Position > Length
- Source: Codeunit41.txt:541
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.FindDates

IF condition: Position > Length
- Source: Codeunit41.txt:557
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.FindPeriod

IF condition: FindYear
- Source: Codeunit41.txt:490
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FindYear
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadSymbol('+',DateFilterText,Position,Length)
- Source: Codeunit41.txt:495
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True
    - Unresolved incoming values: DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False
    - Unresolved incoming values: DateFilterText, Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadSymbol('-',DateFilterText,Position,Length)
- Source: Codeunit41.txt:498
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False
    - Unresolved incoming values: DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False
    - Unresolved incoming values: DateFilterText, Position, Length
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sign = ''
- Source: Codeunit41.txt:500
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True
    - Sign := '+' (source line 496)
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True
    - Sign := '+' (source line 496)
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True
    - Sign := '-' (source line 499)
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReadNumeral(Numeral,DateFilterText,Position,Length)
- Source: Codeunit41.txt:501
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindYear
- Source: Codeunit41.txt:502
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: FindYear
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: FindYear
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: FindYear
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReadNumeral(Numeral,DateFilterText,Position,Length)
- Source: Codeunit41.txt:516
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False
    - Unresolved incoming values: Numeral, DateFilterText, Position, Length
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sign = '-'
- Source: Codeunit41.txt:518
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False -> IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: Sign
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False -> IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: Sign
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = False -> IF (NOT ReadNumeral(Numeral,DateFilterText,Position,Length)) = True
    - Unresolved incoming values: Sign
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AccountingPeriod.NEXT = 0
- Source: Codeunit41.txt:525
- Table field references:
  - AccountingPeriod.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True
    - Unresolved incoming values: AccountingPeriod.NEXT
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True
    - Unresolved incoming values: AccountingPeriod.NEXT
  - Incoming path 3: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True
    - Unresolved incoming values: AccountingPeriod.NEXT
  - 39 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position > Length
- Source: Codeunit41.txt:530
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FindYear) = True -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True -> IF (AccountingPeriod.NEXT = 0) = True
    - Unresolved incoming values: Position, Length
  - Incoming path 2: IF (FindYear) = False -> IF (ReadSymbol('+',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True -> IF (AccountingPeriod.NEXT = 0) = True
    - Unresolved incoming values: Position, Length
  - Incoming path 3: IF (ReadSymbol('+',DateFilterText,Position,Length)) = False -> IF (ReadSymbol('-',DateFilterText,Position,Length)) = True -> IF (Sign = '') = True -> IF (ReadNumeral(Numeral,DateFilterText,Position,Length)) = True -> IF (FindYear) = True -> IF (AccountingPeriod.NEXT = 0) = True
    - Unresolved incoming values: Position, Length
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.FindText

IF condition: Position = Position2
- Source: Codeunit41.txt:568
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position, Position2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.ReadNumeral

IF condition: Position2 = Position
- Source: Codeunit41.txt:590
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Position2, Position
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Numeral < 1) OR (Numeral > 999)
- Source: Codeunit41.txt:596
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Position2 = Position) = True
    - Unresolved incoming values: Numeral
  - Incoming path 2: IF (Position2 = Position) = False
    - Unresolved incoming values: Numeral
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 41.ReadSymbol

IF condition: Token <> COPYSTR(Text,Position,STRLEN(Token))
- Source: Codeunit41.txt:576
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Token, Text, Position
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

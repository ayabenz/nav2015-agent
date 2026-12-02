# NAV Business Process: Report 50039

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50039`
- Maximum call depth: `2`
- Procedures discovered: `8`
- CALL edges: `8`
- Procedures with condition analysis: `8`
- Table metadata loaded: `0`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 8 |
| Call edges | 8 |
| Tables referenced | 13 |
| Unresolved call targets | 0 |
| Table usage READ | 61 |
| Table usage SOURCE | 6 |
| Table usage VAR | 16 |
| Source effect error | 1 |
| Source effect exit | 3 |
| Source effect record_filter | 30 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Report 50039.CreateExcelbook

- Depth: 0
- Call path: Report 50039.CreateExcelbook
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1940063` — `ERROR('');`

---

### Report 50039.MakeExcelDataBody

- Depth: 0
- Call path: Report 50039.MakeExcelDataBody
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50039.MakeExcelDataHeader

- Depth: 0
- Call path: Report 50039.MakeExcelDataHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50039.MakeExcelInfo

- Depth: 0
- Call path: Report 50039.MakeExcelInfo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50039.ValidateItemCategory

- Depth: 0
- Call path: Report 50039.ValidateItemCategory
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5723 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939852` — `LProductGroup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939855` — `LProductGroup.SETCURRENTKEY("Item Category Code",Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939856` — `LProductGroup.SETFILTER("Item Category Code",PCode);`
- **record_filter** — IF (ProductGroupCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939858` — `LProductGroup.SETFILTER(Code,ProductGroupCode);`

---

### Report 50039.ValidateProductGroup

- Depth: 0
- Call path: Report 50039.ValidateProductGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 27

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | READ | 6 |
| Table 203 | READ | 9 |
| Table 27 | READ | 6 |
| Table 5802 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939881` — `LItem.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939882` — `LItem.SETCURRENTKEY("Global Dimension 1 Code","Item Category Code","Product Group Code");`
- **record_filter** — IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939886` — `LItem.SETFILTER("Global Dimension 1 Code", LItem.GETFILTER("Global Dimension 1 Code"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939887` — `LItem.SETFILTER("Product Group Code",PProductGroupCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939888` — `LItem.SETFILTER("Item Category Code",PItemCategoryCode);`
- **record_filter** — IF (LItem.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939890-1939891` — `REPEAT
         LValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939892-1939895` — `LValueEntry.SETCURRENTKEY(
         "Item No.","Posting Date","Entry Type","Item Ledger Entry Type","Expected Cost",
         "Undo Shipment",Adjustment,"Salespers./Purch. Code","Source No.",
         "Global Dimension 1 Code","Global Dimension 2 Code");`
- **record_filter** — IF (ProductGroupCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939897` — `LValueEntry.SETFILTER(LValueEntry."Global Dimension 1 Code",GlobalDim1);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939898` — `LValueEntry.SETFILTER(LValueEntry."Global Dimension 2 Code",GlobalDim2);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939899` — `LValueEntry.SETRANGE(LValueEntry."Item Ledger Entry Type",LValueEntry."Item Ledger Entry Type"::Sale);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939900` — `LValueEntry.SETRANGE(LValueEntry."Expected Cost",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939901` — `LValueEntry.SETRANGE("Item No.",LItem."No.");`
- **record_filter** — IF (ValueEntryPostingDateFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939903` — `LValueEntry.SETFILTER("Posting Date",ValueEntryPostingDateFilter);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939915` — `LResource.RESET;`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939916` — `LResource.SETCURRENTKEY("Global Dimension 1 Code","Item Category Code","Product Group Code");`
- **record_filter** — IF (RESULT = FALSE) THEN → IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939920` — `LResource.SETFILTER("Global Dimension 1 Code", LResource.GETFILTER("Global Dimension 1 Code"));`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939921` — `LResource.SETFILTER("Product Group Code",PProductGroupCode);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939922` — `LResource.SETFILTER("Item Category Code",PItemCategoryCode);`
- **record_filter** — IF (RESULT = FALSE) THEN → IF (LResource.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939924-1939925` — `REPEAT
         LResLedgerEntry.RESET;`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939926-1939927` — `LResLedgerEntry.SETCURRENTKEY("Resource No.","Posting Date",
         "Global Dimension 1 Code","Global Dimension 2 Code","Source No.");`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939928` — `LResLedgerEntry.SETFILTER(LResLedgerEntry."Posting Date",ValueEntryPostingDateFilter);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939929` — `LResLedgerEntry.SETFILTER(LResLedgerEntry."Global Dimension 1 Code",GlobalDim1);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939930` — `LResLedgerEntry.SETFILTER(LResLedgerEntry."Global Dimension 2 Code",GlobalDim2);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939931` — `LResLedgerEntry.SETRANGE(LResLedgerEntry."Entry Type",LResLedgerEntry."Entry Type"::Sale);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939932` — `LResLedgerEntry.SETRANGE("Resource No.",LResource."No.");`
- **record_filter** — IF (RESULT = FALSE) THEN → IF (ValueEntryPostingDateFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939934` — `LResLedgerEntry.SETFILTER("Posting Date",ValueEntryPostingDateFilter);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1939944` — `EXIT(RESULT);`

---

### Codeunit 5700.GetSalesFilter

- Depth: 1
- Call path: Report 50039 → Codeunit 5700.GetSalesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881322` — `EXIT(GetSalesFilter2(USERID));`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 2
- Call path: Report 50039 → Codeunit 5700.GetSalesFilter → Codeunit 5700.GetSalesFilter2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 91 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotSalesUserSetup) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881338` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2881346` — `EXIT(SalesUserRespCenter);`

---

## 4. Condition-to-data lineage

### Report 50039.MakeExcelDataBody

CASE condition: Tipe
- Source: AllObjects.txt:1940018
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsReportFormat
- Source: AllObjects.txt:1940022
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Tipe IN ('1')
    - Unresolved incoming values: IsReportFormat
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsReportFormat
- Source: AllObjects.txt:1940040
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Tipe IN ('2')
    - Unresolved incoming values: IsReportFormat
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50039.MakeExcelDataHeader

IF condition: NOT IsReportFormat
- Source: AllObjects.txt:1940000
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsReportFormat
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50039.MakeExcelInfo

IF condition: ValueEntryFilter <> ''
- Source: AllObjects.txt:1939968
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueEntryFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategoryCode <> ''
- Source: AllObjects.txt:1939974
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryFilter <> '') = True
    - Unresolved incoming values: ItemCategoryCode
  - Incoming path 2: IF (ValueEntryFilter <> '') = False
    - Unresolved incoming values: ItemCategoryCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroupCode <> ''
- Source: AllObjects.txt:1939981
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryFilter <> '') = True -> IF (ItemCategoryCode <> '') = True
    - Unresolved incoming values: ProductGroupCode
  - Incoming path 2: IF (ValueEntryFilter <> '') = False -> IF (ItemCategoryCode <> '') = True
    - Unresolved incoming values: ProductGroupCode
  - Incoming path 3: IF (ValueEntryFilter <> '') = True -> IF (ItemCategoryCode <> '') = False
    - Unresolved incoming values: ProductGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EliminasiPCM
- Source: AllObjects.txt:1939989
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryFilter <> '') = True -> IF (ItemCategoryCode <> '') = True -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: EliminasiPCM
  - Incoming path 2: IF (ValueEntryFilter <> '') = False -> IF (ItemCategoryCode <> '') = True -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: EliminasiPCM
  - Incoming path 3: IF (ValueEntryFilter <> '') = True -> IF (ItemCategoryCode <> '') = False -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: EliminasiPCM
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50039.ValidateItemCategory

IF condition: ProductGroupCode <> ''
- Source: AllObjects.txt:1939857
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProductGroupCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LProductGroup.FIND('-')
- Source: AllObjects.txt:1939859
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroupCode <> '') = True
  - Incoming path 2: IF (ProductGroupCode <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50039.ValidateProductGroup

IF condition: LItem.GETFILTER("Global Dimension 1 Code") <> ''
- Source: AllObjects.txt:1939885
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItem.FIND('-')
- Source: AllObjects.txt:1939889
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroupCode <> ''
- Source: AllObjects.txt:1939896
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FIND('-')) = True
    - Unresolved incoming values: ProductGroupCode
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LItem.FIND('-')) = True
    - Unresolved incoming values: ProductGroupCode
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FIND('-')) = False
    - Unresolved incoming values: ProductGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntryPostingDateFilter <> ''
- Source: AllObjects.txt:1939902
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FIND('-')) = True -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LItem.FIND('-')) = True -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FIND('-')) = False -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LValueEntry.FIND('-')
- Source: AllObjects.txt:1939904
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FIND('-')) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LItem.FIND('-')) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FIND('-')) = False -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)
- Source: AllObjects.txt:1939910
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FIND('-')) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True
    - Unresolved incoming values: LTotalQty, LTotalAdjustedCost, LTotalAmount
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LItem.FIND('-')) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True
    - Unresolved incoming values: LTotalQty, LTotalAdjustedCost, LTotalAmount
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FIND('-')) = False -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True
    - Unresolved incoming values: LTotalQty, LTotalAdjustedCost, LTotalAmount
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RESULT = FALSE
- Source: AllObjects.txt:1939913
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FIND('-')) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True
    - Unresolved incoming values: RESULT
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LItem.FIND('-')) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True
    - Unresolved incoming values: RESULT
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FIND('-')) = False -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True
    - Unresolved incoming values: RESULT
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource.GETFILTER("Global Dimension 1 Code") <> ''
- Source: AllObjects.txt:1939919
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.FIND('-')) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True
  - Incoming path 2: IF (LItem.FIND('-')) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True
  - Incoming path 3: IF (LItem.FIND('-')) = False -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource.FIND('-')
- Source: AllObjects.txt:1939923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True
  - Incoming path 2: IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True
  - Incoming path 3: IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntryPostingDateFilter <> ''
- Source: AllObjects.txt:1939933
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LResource.FIND('-')) = True
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - Incoming path 2: IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LResource.FIND('-')) = True
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - Incoming path 3: IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LResource.FIND('-')) = True
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - 253 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResLedgerEntry.FIND('-')
- Source: AllObjects.txt:1939935
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LResource.FIND('-')) = True -> IF (ValueEntryPostingDateFilter <> '') = True
  - Incoming path 2: IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LResource.FIND('-')) = True -> IF (ValueEntryPostingDateFilter <> '') = True
  - Incoming path 3: IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LResource.FIND('-')) = True -> IF (ValueEntryPostingDateFilter <> '') = True
  - 509 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LTotalQty <> 0)
- Source: AllObjects.txt:1939940
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LResource.FIND('-')) = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LResLedgerEntry.FIND('-')) = True
    - Unresolved incoming values: LTotalQty
  - Incoming path 2: IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LResource.FIND('-')) = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LResLedgerEntry.FIND('-')) = True
    - Unresolved incoming values: LTotalQty
  - Incoming path 3: IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LResource.FIND('-')) = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LResLedgerEntry.FIND('-')) = True
    - Unresolved incoming values: LTotalQty
  - 1021 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetSalesFilter2

IF condition: NOT HasGotSalesUserSetup
- Source: AllObjects.txt:2881337
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotSalesUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: AllObjects.txt:2881341
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Sales Resp. Ctr. Filter" <> ''
- Source: AllObjects.txt:2881342
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True -> IF (UserSetup.GET(UserCode) AND (UserCode <> '')) = True
    - Unresolved incoming values: UserSetup."Sales Resp. Ctr. Filter"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 156 — Resource | READ | 6 | 1 |
| Table 203 — Res. Ledger Entry | READ | 9 | 1 |
| Table 27 — Item | READ | 6 | 1 |
| Table 32 — Item Ledger Entry | READ | 1 | 1 |
| Table 349 — Dimension Value | READ | 4 | 1 |
| Table 50022 — KPC Zone | READ | 4 | 1 |
| Table 5714 — Responsibility Center | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 7 | 1 |
| Table 5802 — Value Entry | READ | 9 | 1 |
| Table 7301 — Warehouse Employee | READ | 3 | 1 |
| Table 79 — Company Information | READ | 4 | 1 |
| Table 91 — User Setup | READ | 7 | 1 |
| Table 156 — Resource | SOURCE | 1 | 1 |
| Table 203 — Res. Ledger Entry | SOURCE | 1 | 1 |
| Table 27 — Item | SOURCE | 1 | 1 |
| Table 5722 — Item Category | SOURCE | 1 | 1 |
| Table 5723 — Product Group | SOURCE | 1 | 1 |
| Table 5802 — Value Entry | SOURCE | 1 | 1 |
| Table 156 — Resource | VAR | 1 | 1 |
| Table 203 — Res. Ledger Entry | VAR | 1 | 1 |
| Table 27 — Item | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 1 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 50022 — KPC Zone | VAR | 1 | 1 |
| Table 5714 — Responsibility Center | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 1 |
| Table 5723 — Product Group | VAR | 2 | 1 |
| Table 5802 — Value Entry | VAR | 1 | 1 |
| Table 7301 — Warehouse Employee | VAR | 1 | 1 |
| Table 79 — Company Information | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 3 | 0 |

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

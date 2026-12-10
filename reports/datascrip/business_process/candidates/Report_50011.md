# NAV Business Process: Report 50011

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50011`
- Maximum call depth: `5`
- Procedures discovered: `9`
- CALL edges: `8`
- Procedures with condition analysis: `9`
- Table metadata loaded: `15`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 9 |
| Call edges | 8 |
| Tables referenced | 14 |
| Unresolved call targets | 0 |
| Table usage READ | 62 |
| Table usage SOURCE | 6 |
| Table usage VAR | 18 |
| Source effect error | 1 |
| Source effect exit | 3 |
| Source effect record_filter | 31 |
| Source effect record_lookup | 1 |

## 3. Procedure call paths

### Report 50011.CreateExcelbook

- Depth: 0
- Call path: Report 50011.CreateExcelbook
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:953` — `ERROR('');`

---

### Report 50011.MakeExcelDataBody

- Depth: 0
- Call path: Report 50011.MakeExcelDataBody
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50011.MakeExcelDataHeader

- Depth: 0
- Call path: Report 50011.MakeExcelDataHeader
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50011.MakeExcelInfo

- Depth: 0
- Call path: Report 50011.MakeExcelInfo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50011.ValidateItem

- Depth: 0
- Call path: Report 50011.ValidateItem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50011.ValidateItemCategory

- Depth: 0
- Call path: Report 50011.ValidateItemCategory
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
  - Evidence: `Report50011.txt:731` — `LProductGroup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:734` — `LProductGroup.SETCURRENTKEY("Item Category Code",Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:735` — `LProductGroup.SETFILTER("Item Category Code",PCode);`
- **record_filter** — IF (ProductGroupCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:737` — `LProductGroup.SETFILTER(Code,ProductGroupCode);`

---

### Report 50011.ValidateProductGroup

- Depth: 0
- Call path: Report 50011.ValidateProductGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 28

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | READ | 6 |
| Table 203 | READ | 9 |
| Table 27 | READ | 7 |
| Table 5802 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:760` — `LItem.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:761` — `LItem.SETCURRENTKEY("Global Dimension 1 Code","Item Category Code","Product Group Code");`
- **record_filter** — IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:765` — `LItem.SETFILTER("Global Dimension 1 Code", LItem.GETFILTER("Global Dimension 1 Code"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:766` — `LItem.SETFILTER("Product Group Code",PProductGroupCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:767` — `LItem.SETFILTER("Item Category Code",PItemCategoryCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:768` — `LItem.SETFILTER("Brand Code", BrandCode);`
- **record_filter** — IF (LItem.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:770-771` — `REPEAT
         LValueEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:772-775` — `LValueEntry.SETCURRENTKEY(
         "Item No.","Posting Date","Entry Type","Item Ledger Entry Type","Expected Cost",
         "Undo Shipment",Adjustment,"Salespers./Purch. Code","Source No.",
         "Global Dimension 1 Code","Global Dimension 2 Code");`
- **record_filter** — IF (ProductGroupCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:777` — `LValueEntry.SETFILTER(LValueEntry."Global Dimension 1 Code",GlobalDim1);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:778` — `LValueEntry.SETFILTER(LValueEntry."Global Dimension 2 Code",GlobalDim2);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:779` — `LValueEntry.SETRANGE(LValueEntry."Item Ledger Entry Type",LValueEntry."Item Ledger Entry Type"::Sale);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:780` — `LValueEntry.SETRANGE(LValueEntry."Expected Cost",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:781` — `LValueEntry.SETRANGE("Item No.",LItem."No.");`
- **record_filter** — IF (ValueEntryPostingDateFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:783` — `LValueEntry.SETFILTER("Posting Date",ValueEntryPostingDateFilter);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:795` — `LResource.RESET;`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:796` — `LResource.SETCURRENTKEY("Global Dimension 1 Code","Item Category Code","Product Group Code");`
- **record_filter** — IF (RESULT = FALSE) THEN → IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:800` — `LResource.SETFILTER("Global Dimension 1 Code", LResource.GETFILTER("Global Dimension 1 Code"));`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:801` — `LResource.SETFILTER("Product Group Code",PProductGroupCode);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:802` — `LResource.SETFILTER("Item Category Code",PItemCategoryCode);`
- **record_filter** — IF (RESULT = FALSE) THEN → IF (LResource.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:804-805` — `REPEAT
         LResLedgerEntry.RESET;`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:806-807` — `LResLedgerEntry.SETCURRENTKEY("Resource No.","Posting Date",
         "Global Dimension 1 Code","Global Dimension 2 Code","Source No.");`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:808` — `LResLedgerEntry.SETFILTER(LResLedgerEntry."Posting Date",ValueEntryPostingDateFilter);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:809` — `LResLedgerEntry.SETFILTER(LResLedgerEntry."Global Dimension 1 Code",GlobalDim1);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:810` — `LResLedgerEntry.SETFILTER(LResLedgerEntry."Global Dimension 2 Code",GlobalDim2);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:811` — `LResLedgerEntry.SETRANGE(LResLedgerEntry."Entry Type",LResLedgerEntry."Entry Type"::Sale);`
- **record_filter** — IF (RESULT = FALSE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:812` — `LResLedgerEntry.SETRANGE("Resource No.",LResource."No.");`
- **record_filter** — IF (RESULT = FALSE) THEN → IF (ValueEntryPostingDateFilter <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50011.txt:814` — `LResLedgerEntry.SETFILTER("Posting Date",ValueEntryPostingDateFilter);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50011.txt:824` — `EXIT(RESULT);`

---

### Codeunit 5700.GetSalesFilter

- Depth: 1
- Call path: Report 50011 → Codeunit 5700.GetSalesFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:39` — `EXIT(GetSalesFilter2(USERID));`

---

### Codeunit 5700.GetSalesFilter2

- Depth: 2
- Call path: Report 50011 → Codeunit 5700.GetSalesFilter → Codeunit 5700.GetSalesFilter2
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
  - Evidence: `Codeunit5700.txt:55` — `CompanyInfo.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5700.txt:63` — `EXIT(SalesUserRespCenter);`

---

## 4. Condition-to-data lineage

### Report 50011.MakeExcelDataBody

CASE condition: Tipe
- Source: Report50011.txt:908
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsReportFormat
- Source: Report50011.txt:912
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Tipe IN ('1')
    - Unresolved incoming values: IsReportFormat
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsReportFormat
- Source: Report50011.txt:930
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Tipe IN ('2')
    - Unresolved incoming values: IsReportFormat
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50011.MakeExcelDataHeader

IF condition: NOT IsReportFormat
- Source: Report50011.txt:889
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: IsReportFormat
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50011.MakeExcelInfo

IF condition: ValueEntryFilter <> ''
- Source: Report50011.txt:848
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueEntryFilter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemCategoryCode <> ''
- Source: Report50011.txt:854
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryFilter <> '') = True
    - Unresolved incoming values: ItemCategoryCode
  - Incoming path 2: IF (ValueEntryFilter <> '') = False
    - Unresolved incoming values: ItemCategoryCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroupCode <> ''
- Source: Report50011.txt:861
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryFilter <> '') = True -> IF (ItemCategoryCode <> '') = True
    - Unresolved incoming values: ProductGroupCode
  - Incoming path 2: IF (ValueEntryFilter <> '') = False -> IF (ItemCategoryCode <> '') = True
    - Unresolved incoming values: ProductGroupCode
  - Incoming path 3: IF (ValueEntryFilter <> '') = True -> IF (ItemCategoryCode <> '') = False
    - Unresolved incoming values: ProductGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BrandCode <> ''
- Source: Report50011.txt:869
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryFilter <> '') = True -> IF (ItemCategoryCode <> '') = True -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: BrandCode
  - Incoming path 2: IF (ValueEntryFilter <> '') = False -> IF (ItemCategoryCode <> '') = True -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: BrandCode
  - Incoming path 3: IF (ValueEntryFilter <> '') = True -> IF (ItemCategoryCode <> '') = False -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: BrandCode
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EliminasiPCM
- Source: Report50011.txt:878
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryFilter <> '') = True -> IF (ItemCategoryCode <> '') = True -> IF (ProductGroupCode <> '') = True -> IF (BrandCode <> '') = True
    - Unresolved incoming values: EliminasiPCM
  - Incoming path 2: IF (ValueEntryFilter <> '') = False -> IF (ItemCategoryCode <> '') = True -> IF (ProductGroupCode <> '') = True -> IF (BrandCode <> '') = True
    - Unresolved incoming values: EliminasiPCM
  - Incoming path 3: IF (ValueEntryFilter <> '') = True -> IF (ItemCategoryCode <> '') = False -> IF (ProductGroupCode <> '') = True -> IF (BrandCode <> '') = True
    - Unresolved incoming values: EliminasiPCM
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50011.ValidateItemCategory

IF condition: ProductGroupCode <> ''
- Source: Report50011.txt:736
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProductGroupCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LProductGroup.FIND('-')
- Source: Report50011.txt:738
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroupCode <> '') = True
  - Incoming path 2: IF (ProductGroupCode <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50011.ValidateProductGroup

IF condition: LItem.GETFILTER("Global Dimension 1 Code") <> ''
- Source: Report50011.txt:764
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItem.FINDFIRST
- Source: Report50011.txt:769
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True
    - Unresolved incoming values: LItem.FINDFIRST
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False
    - Unresolved incoming values: LItem.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroupCode <> ''
- Source: Report50011.txt:776
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FINDFIRST) = True
    - Unresolved incoming values: ProductGroupCode
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LItem.FINDFIRST) = True
    - Unresolved incoming values: ProductGroupCode
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FINDFIRST) = False
    - Unresolved incoming values: ProductGroupCode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntryPostingDateFilter <> ''
- Source: Report50011.txt:782
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FINDFIRST) = True -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LItem.FINDFIRST) = True -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FINDFIRST) = False -> IF (ProductGroupCode <> '') = True
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LValueEntry.FIND('-')
- Source: Report50011.txt:784
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FINDFIRST) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LItem.FINDFIRST) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FINDFIRST) = False -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)
- Source: Report50011.txt:790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FINDFIRST) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True
    - Unresolved incoming values: LTotalQty, LTotalAdjustedCost, LTotalAmount
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LItem.FINDFIRST) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True
    - Unresolved incoming values: LTotalQty, LTotalAdjustedCost, LTotalAmount
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FINDFIRST) = False -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True
    - Unresolved incoming values: LTotalQty, LTotalAdjustedCost, LTotalAmount
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RESULT = FALSE
- Source: Report50011.txt:793
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FINDFIRST) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True
    - Unresolved incoming values: RESULT
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LItem.FINDFIRST) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True
    - Unresolved incoming values: RESULT
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LItem.FINDFIRST) = False -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True
    - Unresolved incoming values: RESULT
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource.GETFILTER("Global Dimension 1 Code") <> ''
- Source: Report50011.txt:799
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.FINDFIRST) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True
  - Incoming path 2: IF (LItem.FINDFIRST) = True -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True
  - Incoming path 3: IF (LItem.FINDFIRST) = False -> IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource.FIND('-')
- Source: Report50011.txt:803
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True
  - Incoming path 2: IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True
  - Incoming path 3: IF (ProductGroupCode <> '') = True -> IF (ValueEntryPostingDateFilter <> '') = True -> IF (LValueEntry.FIND('-')) = True -> IF ((LTotalQty <> 0) OR (LTotalAdjustedCost <> 0) OR (LTotalAmount <> 0)) = True -> IF (RESULT = FALSE) = True -> IF (LResource.GETFILTER("Global Dimension 1 Code") <> '') = True
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntryPostingDateFilter <> ''
- Source: Report50011.txt:813
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - Incoming path 2: CASE 
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - Incoming path 3: CASE 
    - Unresolved incoming values: ValueEntryPostingDateFilter
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResLedgerEntry.FIND('-')
- Source: Report50011.txt:815
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ValueEntryPostingDateFilter <> '') = True -> CASE 
  - Incoming path 2: CASE  -> IF (ValueEntryPostingDateFilter <> '') = True -> CASE 
  - Incoming path 3: CASE  -> IF (ValueEntryPostingDateFilter <> '') = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LTotalQty <> 0)
- Source: Report50011.txt:820
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ValueEntryPostingDateFilter <> '') = True -> CASE  -> IF (LResLedgerEntry.FIND('-')) = True -> CASE 
    - Unresolved incoming values: LTotalQty
  - Incoming path 2: CASE  -> IF (ValueEntryPostingDateFilter <> '') = True -> CASE  -> IF (LResLedgerEntry.FIND('-')) = True -> CASE 
    - Unresolved incoming values: LTotalQty
  - Incoming path 3: CASE  -> IF (ValueEntryPostingDateFilter <> '') = True -> CASE  -> IF (LResLedgerEntry.FIND('-')) = True -> CASE 
    - Unresolved incoming values: LTotalQty
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5700.GetSalesFilter2

IF condition: NOT HasGotSalesUserSetup
- Source: Codeunit5700.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotSalesUserSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(UserCode) AND (UserCode <> '')
- Source: Codeunit5700.txt:58
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HasGotSalesUserSetup) = True
    - Unresolved incoming values: UserCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup."Sales Resp. Ctr. Filter" <> ''
- Source: Codeunit5700.txt:59
- Table field references:
  - UserSetup -> Table 91 (User Setup).Sales Resp. Ctr. Filter [Field 5700, Code10]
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
| Table 27 — Item | READ | 7 | 1 |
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
| Table 50076 — Brand | VAR | 2 | 1 |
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

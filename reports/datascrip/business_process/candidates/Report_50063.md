# NAV Business Process: Report 50063

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50063`
- Maximum call depth: `2`
- Procedures discovered: `8`
- CALL edges: `2`
- Procedures with condition analysis: `8`
- Table metadata loaded: `16`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 8 |
| Call edges | 2 |
| Tables referenced | 1 |
| Unresolved call targets | 0 |
| Table usage SOURCE | 1 |
| Source effect exit | 10 |
| Source effect record_filter | 32 |
| Source effect record_lookup | 3 |

## 3. Procedure call paths

### Report 50063.ExistChargeItem

- Depth: 0
- Call path: Report 50063.ExistChargeItem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((ItemCategoryAll) AND (ProductGroupAll)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003455` — `EXIT(Result)`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003463` — `EXIT(Result);`

---

### Report 50063.ExistGLAccount

- Depth: 0
- Call path: Report 50063.ExistGLAccount
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003404` — `GLAccount.SETRANGE("No.",ItemNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003405` — `EXIT(NOT GLAccount.ISEMPTY);`

---

### Report 50063.ExistItem

- Depth: 0
- Call path: Report 50063.ExistItem
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003384` — `gItem.SETRANGE("No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003385` — `gItem.SETRANGE("Item Category Code", "Item Category".Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003386` — `gItem.SETRANGE("Product Group Code", "Product Group".Code);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003388` — `EXIT(NOT gItem.ISEMPTY);`

---

### Report 50063.ExistResource

- Depth: 0
- Call path: Report 50063.ExistResource
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003395` — `gResource.SETRANGE("No.", ResourceNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003396` — `gResource.SETRANGE("Item Category Code", "Item Category".Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003397` — `gResource.SETRANGE("Product Group Code", "Product Group".Code);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003398` — `EXIT(NOT gResource.ISEMPTY);`

---

### Report 50063.FindItemCategory

- Depth: 0
- Call path: Report 50063.FindItemCategory
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003468` — `ItemCategory.SETRANGE(Code,PCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003469` — `EXIT(NOT ItemCategory.ISEMPTY);`

---

### Report 50063.FindProductGroup

- Depth: 0
- Call path: Report 50063.FindProductGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003475` — `ItemCategory.SETRANGE(Code,PItemCategoryCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003478` — `ProductGroup.SETRANGE("Item Category Code",PItemCategoryCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003479` — `ProductGroup.SETRANGE(Code,PProductGroupCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003481` — `EXIT((NOT ProductGroup.ISEMPTY) AND (NOT ItemCategory.ISEMPTY));`

---

### Report 50063.SkipSalesperson

- Depth: 0
- Call path: Report 50063.SkipSalesperson
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003415` — `SIH.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003416` — `SIH.SETFILTER("Posting Date", DateFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003417` — `SIH.SETFILTER("Salesperson Code", Salesperson);`
- **record_filter** — IF (SIH.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003420-2003421` — `REPEAT
            SIL.RESET;`
- **record_filter** — IF (SIH.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003422` — `SIL.SETFILTER("Document No.", SIH."No.");`
- **record_filter** — IF (SIH.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003423` — `SIL.SETFILTER("Item Category Code", ItemCategoryFilter);`
- **record_filter** — IF (SIH.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003424` — `SIL.SETFILTER("Product Group Code", ProductGroupFilter);`
- **exit** — IF (SIH.FINDFIRST) THEN → IF (SIL.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003426-2003427` — `EXIT(FALSE)
          UNTIL SIH.NEXT = 0;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003430` — `CMH.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003431` — `CMH.SETFILTER("Posting Date", DateFilter);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003432` — `CMH.SETFILTER("Salesperson Code", Salesperson);`
- **record_filter** — IF (CMH.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003435-2003436` — `REPEAT
            CML.RESET;`
- **record_filter** — IF (CMH.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003437` — `CML.SETFILTER("Document No.", CMH."No.");`
- **record_filter** — IF (CMH.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003438` — `CML.SETFILTER("Item Category Code", ItemCategoryFilter);`
- **record_filter** — IF (CMH.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003439` — `CML.SETFILTER("Product Group Code", ProductGroupFilter);`
- **exit** — IF (CMH.FINDFIRST) THEN → IF (CML.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003441-2003442` — `EXIT(FALSE)
          UNTIL SIH.NEXT = 0;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003445` — `EXIT(TRUE);`

---

### Report 50063.ValidGroup

- Depth: 0
- Call path: Report 50063.ValidGroup
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003278` — `LItem.SETCURRENTKEY("Global Dimension 1 Code","Item Category Code","Product Group Code");`
- **record_filter** — IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003282` — `LItem.SETFILTER("Global Dimension 1 Code", LItem.GETFILTER("Global Dimension 1 Code"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003283` — `LCustLedgEntry.SETCURRENTKEY("Salesperson Code","Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003284` — `LCustLedgEntry.SETFILTER("Salesperson Code","Salesperson/Purchaser".Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003285` — `LCustLedgEntry.SETFILTER("Posting Date",DateFilter);`
- **record_filter** — IF (LCustLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003287-2003290` — `REPEAT
        IF (LCustLedgEntry."Document Type" = LCustLedgEntry."Document Type"::Invoice) THEN BEGIN
          IF LSalesInvHeader.GET(LCustLedgEntry."Document No.") THEN BEGIN
            LSalesInvLine.SETRANGE("Document No.",LSalesInvHeader."No.");`
- **record_lookup** — IF (LCustLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003287-2003290` — `REPEAT
        IF (LCustLedgEntry."Document Type" = LCustLedgEntry."Document Type"::Invoice) THEN BEGIN
          IF LSalesInvHeader.GET(LCustLedgEntry."Document No.") THEN BEGIN
            LSalesInvLine.SETRANGE("Document No.",LSalesInvHeader."No.");`
- **record_lookup** — IF (LSalesInvLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003291-2003296` — `REPEAT
              IF PTypeGroup = 1 THEN BEGIN
                IF (LSalesInvLine.Type = LSalesInvLine.Type::Item) THEN BEGIN
                  IF LItem.GET(LSalesInvLine."No.") THEN
                    IF LItem."Item Category Code" = PCode THEN
                      RESULT := TRUE;`
- **record_filter** — IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003325` — `LSalesCMLine.SETRANGE("Document No.",LSalesCMHeader."No.");`
- **record_lookup** — IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) THEN → IF (LSalesCMLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2003326-2003331` — `REPEAT
              IF PTypeGroup = 1 THEN BEGIN
                IF (LSalesCMLine.Type = LSalesCMLine.Type::Item) THEN BEGIN
                  IF LItem.GET(LSalesCMLine."No.") THEN
                    IF LItem."Item Category Code" = PCode THEN
                      RESULT := TRUE;`

---

## 4. Condition-to-data lineage

### Report 50063.ExistChargeItem

IF condition: (ItemCategoryAll) AND (ProductGroupAll)
- Source: AllObjects.txt:2003454
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemCategoryAll) AND (NOT ProductGroupAll)
- Source: AllObjects.txt:2003456
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT ItemCategoryAll) AND (ProductGroupAll)
- Source: AllObjects.txt:2003458
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False -> IF ((ItemCategoryAll) AND (NOT ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT ItemCategoryAll) AND (NOT ProductGroupAll)
- Source: AllObjects.txt:2003460
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemCategoryAll) AND (ProductGroupAll)) = False -> IF ((ItemCategoryAll) AND (NOT ProductGroupAll)) = False -> IF ((NOT ItemCategoryAll) AND (ProductGroupAll)) = False
    - Unresolved incoming values: ItemCategoryAll, ProductGroupAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50063.SkipSalesperson

IF condition: SIH.FINDFIRST
- Source: AllObjects.txt:2003418
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SIH.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SIL.FINDFIRST
- Source: AllObjects.txt:2003425
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SIH.FINDFIRST) = True
    - Unresolved incoming values: SIL.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CMH.FINDFIRST
- Source: AllObjects.txt:2003433
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SIH.FINDFIRST) = True -> IF (SIL.FINDFIRST) = True
    - Unresolved incoming values: CMH.FINDFIRST
  - Incoming path 2: IF (SIH.FINDFIRST) = True -> IF (SIL.FINDFIRST) = False
    - Unresolved incoming values: CMH.FINDFIRST
  - Incoming path 3: IF (SIH.FINDFIRST) = False
    - Unresolved incoming values: CMH.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CML.FINDFIRST
- Source: AllObjects.txt:2003440
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SIH.FINDFIRST) = True -> IF (SIL.FINDFIRST) = True -> IF (CMH.FINDFIRST) = True
    - Unresolved incoming values: CML.FINDFIRST
  - Incoming path 2: IF (SIH.FINDFIRST) = True -> IF (SIL.FINDFIRST) = False -> IF (CMH.FINDFIRST) = True
    - Unresolved incoming values: CML.FINDFIRST
  - Incoming path 3: IF (SIH.FINDFIRST) = False -> IF (CMH.FINDFIRST) = True
    - Unresolved incoming values: CML.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50063.ValidGroup

IF condition: LItem.GETFILTER("Global Dimension 1 Code") <> ''
- Source: AllObjects.txt:2003281
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LCustLedgEntry.FINDFIRST
- Source: AllObjects.txt:2003286
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True
    - Unresolved incoming values: LCustLedgEntry.FINDFIRST
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False
    - Unresolved incoming values: LCustLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesInvLine.FINDFIRST
- Source: AllObjects.txt:2003291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: LSalesInvLine.FINDFIRST
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LCustLedgEntry.FINDFIRST) = True
    - Unresolved incoming values: LSalesInvLine.FINDFIRST
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = False
    - Unresolved incoming values: LSalesInvLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesInvLine.Type = LSalesInvLine.Type::Resource)
- Source: AllObjects.txt:2003297
- Table field references:
  - LSalesInvLine -> Table 113 (Sales Invoice Line).Type [Field 5, Option]
- Option member: Type::Resource - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True
    - Unresolved incoming values: LSalesInvLine.Type
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True
    - Unresolved incoming values: LSalesInvLine.Type
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = False -> IF (LSalesInvLine.FINDFIRST) = True
    - Unresolved incoming values: LSalesInvLine.Type
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource.GET(LSalesInvLine."No.")
- Source: AllObjects.txt:2003298
- Table field references:
  - LSalesInvLine -> Table 113 (Sales Invoice Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesInvLine."No."
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesInvLine."No."
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = False -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesInvLine."No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource."Item Category Code" = PCode
- Source: AllObjects.txt:2003299
- Table field references:
  - LResource -> Table 156 (Resource).Item Category Code [Field 50001, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True
    - Unresolved incoming values: LResource."Item Category Code", PCode
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True
    - Unresolved incoming values: LResource."Item Category Code", PCode
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = False -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True
    - Unresolved incoming values: LResource."Item Category Code", PCode
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesInvLine.Type = LSalesInvLine.Type::"Charge (Item)")
- Source: AllObjects.txt:2003301
- Table field references:
  - LSalesInvLine -> Table 113 (Sales Invoice Line).Type [Field 5, Option]
- Option member: Type::Charge (Item) - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesInvLine.Type
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesInvLine.Type
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = False -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesInvLine.Type
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesInvLine."Item Category Code" = PCode
- Source: AllObjects.txt:2003302
- Table field references:
  - LSalesInvLine -> Table 113 (Sales Invoice Line).Item Category Code [Field 5709, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesInvLine."Item Category Code", PCode
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesInvLine."Item Category Code", PCode
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = False -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesInvLine."Item Category Code", PCode
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PTypeGroup = 2
- Source: AllObjects.txt:2003306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True
    - Unresolved incoming values: PTypeGroup
  - Incoming path 2: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = False -> IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True
    - Unresolved incoming values: PTypeGroup
  - Incoming path 3: IF (LItem.GETFILTER("Global Dimension 1 Code") <> '') = True -> IF (LCustLedgEntry.FINDFIRST) = False -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True
    - Unresolved incoming values: PTypeGroup
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesInvLine.Type = LSalesInvLine.Type::Item)
- Source: AllObjects.txt:2003307
- Table field references:
  - LSalesInvLine -> Table 113 (Sales Invoice Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True
    - Unresolved incoming values: LSalesInvLine.Type
  - Incoming path 2: IF (LCustLedgEntry.FINDFIRST) = True -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True
    - Unresolved incoming values: LSalesInvLine.Type
  - Incoming path 3: IF (LCustLedgEntry.FINDFIRST) = False -> IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True
    - Unresolved incoming values: LSalesInvLine.Type
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItem.GET(LSalesInvLine."No.")
- Source: AllObjects.txt:2003308
- Table field references:
  - LSalesInvLine -> Table 113 (Sales Invoice Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = True
    - Unresolved incoming values: LSalesInvLine."No."
  - Incoming path 2: IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = True
    - Unresolved incoming values: LSalesInvLine."No."
  - Incoming path 3: IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = True
    - Unresolved incoming values: LSalesInvLine."No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LItem."Product Group Code" = PSubGroupCode) AND (LItem."Item Category Code" = PCode)
- Source: AllObjects.txt:2003309
- Table field references:
  - LItem -> Table 27 (Item).Product Group Code [Field 5704, Code10]
  - LItem -> Table 27 (Item).Item Category Code [Field 5702, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = True -> IF (LItem.GET(LSalesInvLine."No.")) = True
    - Unresolved incoming values: LItem."Product Group Code", PSubGroupCode, LItem."Item Category Code", PCode
  - Incoming path 2: IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = True -> IF (LItem.GET(LSalesInvLine."No.")) = True
    - Unresolved incoming values: LItem."Product Group Code", PSubGroupCode, LItem."Item Category Code", PCode
  - Incoming path 3: IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = True -> IF (LItem.GET(LSalesInvLine."No.")) = True
    - Unresolved incoming values: LItem."Product Group Code", PSubGroupCode, LItem."Item Category Code", PCode
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesInvLine.Type = LSalesInvLine.Type::Resource)
- Source: AllObjects.txt:2003311
- Table field references:
  - LSalesInvLine -> Table 113 (Sales Invoice Line).Type [Field 5, Option]
- Option member: Type::Resource - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False
    - Unresolved incoming values: LSalesInvLine.Type
  - Incoming path 2: IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False
    - Unresolved incoming values: LSalesInvLine.Type
  - Incoming path 3: IF (LSalesInvLine.FINDFIRST) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False
    - Unresolved incoming values: LSalesInvLine.Type
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource.GET(LSalesInvLine."No.")
- Source: AllObjects.txt:2003312
- Table field references:
  - LSalesInvLine -> Table 113 (Sales Invoice Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesInvLine."No."
  - Incoming path 2: IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesInvLine."No."
  - Incoming path 3: IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesInvLine."No."
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LResource."Product Group Code" = PSubGroupCode) AND (LResource."Item Category Code" = PCode)
- Source: AllObjects.txt:2003313
- Table field references:
  - LResource -> Table 156 (Resource).Product Group Code [Field 50002, Code10]
  - LResource -> Table 156 (Resource).Item Category Code [Field 50001, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True
    - Unresolved incoming values: LResource."Product Group Code", PSubGroupCode, LResource."Item Category Code", PCode
  - Incoming path 2: IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True
    - Unresolved incoming values: LResource."Product Group Code", PSubGroupCode, LResource."Item Category Code", PCode
  - Incoming path 3: IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True
    - Unresolved incoming values: LResource."Product Group Code", PSubGroupCode, LResource."Item Category Code", PCode
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesInvLine.Type = LSalesInvLine.Type::"Charge (Item)")
- Source: AllObjects.txt:2003315
- Table field references:
  - LSalesInvLine -> Table 113 (Sales Invoice Line).Type [Field 5, Option]
- Option member: Type::Charge (Item) - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesInvLine.Type
  - Incoming path 2: IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesInvLine.Type
  - Incoming path 3: IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = True -> IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesInvLine.Type
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesInvLine."Product Group Code" = PSubGroupCode) AND (LSalesInvLine."Item Category Code" = PCode)
- Source: AllObjects.txt:2003316
- Table field references:
  - LSalesInvLine -> Table 113 (Sales Invoice Line).Product Group Code [Field 5712, Code10]
  - LSalesInvLine -> Table 113 (Sales Invoice Line).Item Category Code [Field 5709, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesInvLine."Product Group Code", PSubGroupCode, LSalesInvLine."Item Category Code", PCode
  - Incoming path 2: IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesInvLine."Product Group Code", PSubGroupCode, LSalesInvLine."Item Category Code", PCode
  - Incoming path 3: IF (LResource.GET(LSalesInvLine."No.")) = True -> IF (LResource."Item Category Code" = PCode) = True -> IF (PTypeGroup = 2) = True -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Item)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::Resource)) = False -> IF ((LSalesInvLine.Type = LSalesInvLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesInvLine."Product Group Code", PSubGroupCode, LSalesInvLine."Item Category Code", PCode
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesCMHeader.GET(LCustLedgEntry."Document No.")
- Source: AllObjects.txt:2003324
- Table field references:
  - LCustLedgEntry -> Table 21 (Cust. Ledger Entry).Document No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: LCustLedgEntry."Document No."
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: LCustLedgEntry."Document No."
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: LCustLedgEntry."Document No."
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesCMLine.FINDFIRST
- Source: AllObjects.txt:2003326
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True
    - Unresolved incoming values: LSalesCMLine.FINDFIRST
  - Incoming path 2: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True
    - Unresolved incoming values: LSalesCMLine.FINDFIRST
  - Incoming path 3: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True
    - Unresolved incoming values: LSalesCMLine.FINDFIRST
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesCMLine.Type = LSalesCMLine.Type::Resource)
- Source: AllObjects.txt:2003332
- Table field references:
  - LSalesCMLine -> Table 115 (Sales Cr.Memo Line).Type [Field 5, Option]
- Option member: Type::Resource - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - Incoming path 2: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - Incoming path 3: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource.GET(LSalesCMLine."No.")
- Source: AllObjects.txt:2003333
- Table field references:
  - LSalesCMLine -> Table 115 (Sales Cr.Memo Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesCMLine."No."
  - Incoming path 2: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesCMLine."No."
  - Incoming path 3: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesCMLine."No."
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource."Item Category Code" = PCode
- Source: AllObjects.txt:2003334
- Table field references:
  - LResource -> Table 156 (Resource).Item Category Code [Field 50001, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True -> IF (LResource.GET(LSalesCMLine."No.")) = True
    - Unresolved incoming values: LResource."Item Category Code", PCode
  - Incoming path 2: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True -> IF (LResource.GET(LSalesCMLine."No.")) = True
    - Unresolved incoming values: LResource."Item Category Code", PCode
  - Incoming path 3: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True -> IF (LResource.GET(LSalesCMLine."No.")) = True
    - Unresolved incoming values: LResource."Item Category Code", PCode
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesCMLine.Type = LSalesCMLine.Type::"Charge (Item)")
- Source: AllObjects.txt:2003336
- Table field references:
  - LSalesCMLine -> Table 115 (Sales Cr.Memo Line).Type [Field 5, Option]
- Option member: Type::Charge (Item) - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - Incoming path 2: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - Incoming path 3: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LSalesCMLine."Item Category Code" = PCode
- Source: AllObjects.txt:2003337
- Table field references:
  - LSalesCMLine -> Table 115 (Sales Cr.Memo Line).Item Category Code [Field 5709, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesCMLine."Item Category Code", PCode
  - Incoming path 2: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesCMLine."Item Category Code", PCode
  - Incoming path 3: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesCMLine."Item Category Code", PCode
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PTypeGroup = 2
- Source: AllObjects.txt:2003350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: PTypeGroup
  - Incoming path 2: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: PTypeGroup
  - Incoming path 3: CASE  -> CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE 
    - Unresolved incoming values: PTypeGroup
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesCMLine.Type = LSalesCMLine.Type::Item)
- Source: AllObjects.txt:2003351
- Table field references:
  - LSalesCMLine -> Table 115 (Sales Cr.Memo Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True
    - Unresolved incoming values: LSalesCMLine.Type
  - Incoming path 2: CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True
    - Unresolved incoming values: LSalesCMLine.Type
  - Incoming path 3: CASE  -> IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True
    - Unresolved incoming values: LSalesCMLine.Type
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LItem.GET(LSalesCMLine."No.")
- Source: AllObjects.txt:2003352
- Table field references:
  - LSalesCMLine -> Table 115 (Sales Cr.Memo Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = True
    - Unresolved incoming values: LSalesCMLine."No."
  - Incoming path 2: IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = True
    - Unresolved incoming values: LSalesCMLine."No."
  - Incoming path 3: IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = True
    - Unresolved incoming values: LSalesCMLine."No."
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LItem."Product Group Code" = PSubGroupCode) AND (LItem."Item Category Code" = PCode)
- Source: AllObjects.txt:2003353
- Table field references:
  - LItem -> Table 27 (Item).Product Group Code [Field 5704, Code10]
  - LItem -> Table 27 (Item).Item Category Code [Field 5702, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = True -> IF (LItem.GET(LSalesCMLine."No.")) = True
    - Unresolved incoming values: LItem."Product Group Code", PSubGroupCode, LItem."Item Category Code", PCode
  - Incoming path 2: IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = True -> IF (LItem.GET(LSalesCMLine."No.")) = True
    - Unresolved incoming values: LItem."Product Group Code", PSubGroupCode, LItem."Item Category Code", PCode
  - Incoming path 3: IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = True -> IF (LItem.GET(LSalesCMLine."No.")) = True
    - Unresolved incoming values: LItem."Product Group Code", PSubGroupCode, LItem."Item Category Code", PCode
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesCMLine.Type = LSalesCMLine.Type::Resource)
- Source: AllObjects.txt:2003355
- Table field references:
  - LSalesCMLine -> Table 115 (Sales Cr.Memo Line).Type [Field 5, Option]
- Option member: Type::Resource - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - Incoming path 2: IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - Incoming path 3: IF (LSalesCMHeader.GET(LCustLedgEntry."Document No.")) = True -> IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LResource.GET(LSalesCMLine."No.")
- Source: AllObjects.txt:2003356
- Table field references:
  - LSalesCMLine -> Table 115 (Sales Cr.Memo Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesCMLine."No."
  - Incoming path 2: IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesCMLine."No."
  - Incoming path 3: IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True
    - Unresolved incoming values: LSalesCMLine."No."
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LResource."Product Group Code" = PSubGroupCode) AND (LResource."Item Category Code" = PCode)
- Source: AllObjects.txt:2003357
- Table field references:
  - LResource -> Table 156 (Resource).Product Group Code [Field 50002, Code10]
  - LResource -> Table 156 (Resource).Item Category Code [Field 50001, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True -> IF (LResource.GET(LSalesCMLine."No.")) = True
    - Unresolved incoming values: LResource."Product Group Code", PSubGroupCode, LResource."Item Category Code", PCode
  - Incoming path 2: CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True -> IF (LResource.GET(LSalesCMLine."No.")) = True
    - Unresolved incoming values: LResource."Product Group Code", PSubGroupCode, LResource."Item Category Code", PCode
  - Incoming path 3: CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = True -> IF (LResource.GET(LSalesCMLine."No.")) = True
    - Unresolved incoming values: LResource."Product Group Code", PSubGroupCode, LResource."Item Category Code", PCode
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesCMLine.Type = LSalesCMLine.Type::"Charge (Item)")
- Source: AllObjects.txt:2003359
- Table field references:
  - LSalesCMLine -> Table 115 (Sales Cr.Memo Line).Type [Field 5, Option]
- Option member: Type::Charge (Item) - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - Incoming path 2: IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - Incoming path 3: IF (LSalesCMLine.FINDFIRST) = True -> CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False
    - Unresolved incoming values: LSalesCMLine.Type
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (LSalesCMLine."Product Group Code" = PSubGroupCode) AND (LSalesCMLine."Item Category Code" = PCode)
- Source: AllObjects.txt:2003360
- Table field references:
  - LSalesCMLine -> Table 115 (Sales Cr.Memo Line).Product Group Code [Field 5712, Code10]
  - LSalesCMLine -> Table 115 (Sales Cr.Memo Line).Item Category Code [Field 5709, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesCMLine."Product Group Code", PSubGroupCode, LSalesCMLine."Item Category Code", PCode
  - Incoming path 2: CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesCMLine."Product Group Code", PSubGroupCode, LSalesCMLine."Item Category Code", PCode
  - Incoming path 3: CASE  -> CASE  -> IF (PTypeGroup = 2) = True -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Item)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::Resource)) = False -> IF ((LSalesCMLine.Type = LSalesCMLine.Type::"Charge (Item)")) = True
    - Unresolved incoming values: LSalesCMLine."Product Group Code", PSubGroupCode, LSalesCMLine."Item Category Code", PCode
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 13 — Salesperson/Purchaser | SOURCE | 1 | 1 |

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

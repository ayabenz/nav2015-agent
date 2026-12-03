# NAV Business Process: Page 36

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 36`
- Maximum call depth: `2`
- Procedures discovered: `9`
- CALL edges: `14`
- Procedures with condition analysis: `9`
- Table metadata loaded: `66`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 9 |
| Call edges | 14 |
| Tables referenced | 92 |
| Unresolved call targets | 0 |
| Table usage READ | 237 |
| Table usage REF | 5 |
| Table usage RELATION | 54 |
| Table usage VAR | 164 |
| Table usage WRITE | 48 |
| Source effect confirmation | 1 |
| Source effect error | 5 |
| Source effect exit | 12 |
| Source effect record_filter | 3 |
| Source effect record_lookup | 9 |
| Source effect record_validation | 2 |
| Source effect record_write | 7 |

## 3. Procedure call paths

### Codeunit 5812.CalcAssemblyItemPrice

- Depth: 1
- Call path: Page 36 → Codeunit 5812.CalcAssemblyItemPrice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895869` — `Item.GET(ItemNo);`
- **exit** — IF (Depth > 1) THEN → CASE (STRMENU(Text001,1,Instruction)) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895874` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895883` — `Item.GET(ItemNo);`

---

### Codeunit 5812.CalcItem

- Depth: 1
- Call path: Page 36 → Codeunit 5812.CalcItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895665` — `Item.GET(ItemNo);`
- **exit** — IF (NewUseAssemblyList) ELSE → IF (NOT Item.IsMfgItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895670` — `EXIT;`
- **exit** — IF (NOT NewUseAssemblyList OR (Depth > 1)) THEN → CASE (STRMENU(Text001,1,Instruction)) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895674` — `EXIT;`
- **confirmation** — IF (NewUseAssemblyList) THEN → IF (NewCalcMultiLevel AND AssemblyContainsProdBOM) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895685` — `CalcMfgItems := CONFIRM(CalcMfgPrompt,FALSE,Item."No.");`

---

### Codeunit 5804.UpdateStdCostShares

- Depth: 2
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5804.UpdateStdCostShares
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 27 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894140-2894141` — `WITH FromItem DO BEGIN
        Item.GET("No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894142` — `Item.VALIDATE("Standard Cost","Standard Cost");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894154` — `Item.MODIFY;`

---

### Codeunit 5812.CalcAssemblyItem

- Depth: 2
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcAssemblyItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | READ | 1 |
| Table 90 | READ | 4 |

**Source-level effects by branch**

- **error** — IF (Level > MaxLevel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895742` — `ERROR(Text000,MaxLevel);`
- **exit** — IF (GetItem(ItemNo,Item)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895745` — `EXIT;`
- **exit** — IF (NOT Item.IsAssemblyItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895748` — `EXIT;`
- **exit** — IF (NOT CalcMultiLevel AND (Level <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895751` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895753` — `BOMComp.SETRANGE("Parent Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895754` — `BOMComp.SETFILTER(Type,'<>%1',BOMComp.Type::" ");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895799` — `Res.GET(BOMComp."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895857` — `TempItem.INSERT`

---

### Codeunit 5812.CalcMfgItem

- Depth: 2
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **error** — IF (Level > MaxLevel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895945` — `ERROR(Text000,MaxLevel);`
- **exit** — IF (GetItem(ItemNo,Item)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895948` — `EXIT;`
- **exit** — IF (NOT CalcMultiLevel AND (Level <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895951` — `EXIT;`
- **exit** — IF (IsMfgItem) ELSE → IF (IsAssemblyItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895972` — `EXIT`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895997` — `TempItem.INSERT;`

---

### Codeunit 5812.DoCalcAssemblyItemPrice

- Depth: 2
- Call path: Page 36 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.DoCalcAssemblyItemPrice
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 156 | READ | 1 |
| Table 27 | READ | 1 |
| Table 90 | READ | 3 |
| Table 27 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (Level > MaxLevel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895895` — `ERROR(Text000,MaxLevel);`
- **exit** — IF (NOT CalcMultiLevel AND (Level <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895898` — `EXIT;`
- **exit** — IF (NOT Item.IsAssemblyItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895901` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895903` — `BOMComp.SETRANGE("Parent Item No.",Item."No.");`
- **record_lookup** — IF (BOMComp.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895905-2895909` — `REPEAT
          CASE BOMComp.Type OF
            BOMComp.Type::Item:
              IF CompItem.GET(BOMComp."No.")THEN BEGIN
                DoCalcAssemblyItemPrice(CompItem,Level + 1);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895915-2895920` — `BOMComp.Type::Resource:
              IF CompResource.GET(BOMComp."No.") THEN
                UnitPrice +=
                  BOMComp."Quantity per" *
                  UOMMgt.GetResQtyPerUnitOfMeasure(CompResource,BOMComp."Unit of Measure Code") *
                  CompResource."Unit Price";`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895924` — `Item.VALIDATE("Unit Price",UnitPrice);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895925` — `Item.MODIFY(TRUE)`

---

### Codeunit 5812.PrepareAssemblyCalculation

- Depth: 2
- Call path: Page 36 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.PrepareAssemblyCalculation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (NOT Item.IsAssemblyItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895646` — `ERROR(NonAssemblyItemError,Item."No.",Item.Description,CalculationTarget);`
- **error** — IF (Depth = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895649` — `ERROR(NoAssemblyListError,Item."No.",Item.Description,CalculationTarget);`

---

### Codeunit 5812.SetProperties

- Depth: 2
- Call path: Page 36 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.SetProperties
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895531` — `TempItem.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895532` — `ProdBOMVersionErrBuf.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895533` — `RtngVersionErrBuf.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895544` — `MfgSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2895545` — `GLSetup.GET;`

---

### Table 27.IsMfgItem

- Depth: 2
- Call path: Page 36 → Codeunit 5812.CalcItem → Table 27.IsMfgItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:9185` — `EXIT("Replenishment System" = "Replenishment System"::"Prod. Order");`

---

## 4. Condition-to-data lineage

### Codeunit 5812.CalcAssemblyItemPrice

IF condition: Depth > 1
- Source: AllObjects.txt:2895871
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Depth
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: STRMENU(Text001,1,Instruction)
- Source: AllObjects.txt:2895872
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.CalcItem

IF condition: NewUseAssemblyList
- Source: AllObjects.txt:2895666
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewUseAssemblyList
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.IsMfgItem
- Source: AllObjects.txt:2895669
- Table field references:
  - Item.IsMfgItem: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewUseAssemblyList) = False
    - Unresolved incoming values: Item.IsMfgItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NewUseAssemblyList OR (Depth > 1)
- Source: AllObjects.txt:2895671
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewUseAssemblyList) = True
    - Unresolved incoming values: NewUseAssemblyList, Depth
  - Incoming path 2: IF (NewUseAssemblyList) = False -> IF (NOT Item.IsMfgItem) = True
    - Unresolved incoming values: NewUseAssemblyList, Depth
  - Incoming path 3: IF (NewUseAssemblyList) = False -> IF (NOT Item.IsMfgItem) = False
    - Unresolved incoming values: NewUseAssemblyList, Depth
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: STRMENU(Text001,1,Instruction)
- Source: AllObjects.txt:2895672
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewUseAssemblyList
- Source: AllObjects.txt:2895683
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (0)
    - Unresolved incoming values: NewUseAssemblyList
  - Incoming path 2: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (1)
    - Unresolved incoming values: NewUseAssemblyList
  - Incoming path 3: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (2)
    - Unresolved incoming values: NewUseAssemblyList
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewCalcMultiLevel AND AssemblyContainsProdBOM
- Source: AllObjects.txt:2895684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (0) -> IF (NewUseAssemblyList) = True
    - Unresolved incoming values: NewCalcMultiLevel, AssemblyContainsProdBOM
  - Incoming path 2: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (1) -> IF (NewUseAssemblyList) = True
    - Unresolved incoming values: NewCalcMultiLevel, AssemblyContainsProdBOM
  - Incoming path 3: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (2) -> IF (NewUseAssemblyList) = True
    - Unresolved incoming values: NewCalcMultiLevel, AssemblyContainsProdBOM
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItem.FIND('-')
- Source: AllObjects.txt:2895690
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (0) -> IF (NewUseAssemblyList) = True -> IF (NewCalcMultiLevel AND AssemblyContainsProdBOM) = True
  - Incoming path 2: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (1) -> IF (NewUseAssemblyList) = True -> IF (NewCalcMultiLevel AND AssemblyContainsProdBOM) = True
  - Incoming path 3: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (2) -> IF (NewUseAssemblyList) = True -> IF (NewCalcMultiLevel AND AssemblyContainsProdBOM) = True
  - 42 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.CalcAssemblyItem

IF condition: Level > MaxLevel
- Source: AllObjects.txt:2895741
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Level, MaxLevel
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetItem(ItemNo,Item)
- Source: AllObjects.txt:2895744
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True
    - Unresolved incoming values: ItemNo, Item
  - Incoming path 2: IF (Level > MaxLevel) = False
    - Unresolved incoming values: ItemNo, Item
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.IsAssemblyItem
- Source: AllObjects.txt:2895747
- Table field references:
  - Item.IsAssemblyItem: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = True
    - Unresolved incoming values: Item.IsAssemblyItem
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (GetItem(ItemNo,Item)) = True
    - Unresolved incoming values: Item.IsAssemblyItem
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = False
    - Unresolved incoming values: Item.IsAssemblyItem
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcMultiLevel AND (Level <> 0)
- Source: AllObjects.txt:2895750
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True
    - Unresolved incoming values: CalcMultiLevel, Level
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True
    - Unresolved incoming values: CalcMultiLevel, Level
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = False -> IF (NOT Item.IsAssemblyItem) = True
    - Unresolved incoming values: CalcMultiLevel, Level
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BOMComp.FINDSET
- Source: AllObjects.txt:2895755
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True
    - Unresolved incoming values: BOMComp.FINDSET
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True
    - Unresolved incoming values: BOMComp.FINDSET
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = False -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True
    - Unresolved incoming values: BOMComp.FINDSET
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompItem.IsAssemblyItem OR CompItem.IsMfgItem
- Source: AllObjects.txt:2895774
- Table field references:
  - CompItem.IsAssemblyItem OR CompItem: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True
    - Unresolved incoming values: CompItem.IsAssemblyItem OR CompItem
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True
    - Unresolved incoming values: CompItem.IsAssemblyItem OR CompItem
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = False -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True
    - Unresolved incoming values: CompItem.IsAssemblyItem OR CompItem
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CompItem.IsAssemblyItem
- Source: AllObjects.txt:2895775
- Table field references:
  - CompItem.IsAssemblyItem: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True
    - Unresolved incoming values: CompItem.IsAssemblyItem
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True
    - Unresolved incoming values: CompItem.IsAssemblyItem
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = False -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True
    - Unresolved incoming values: CompItem.IsAssemblyItem
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcMfgItems
- Source: AllObjects.txt:2895778
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True -> IF (CompItem.IsAssemblyItem) = False
    - Unresolved incoming values: CalcMfgItems
  - Incoming path 2: IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True -> IF (CompItem.IsAssemblyItem) = False
    - Unresolved incoming values: CalcMfgItems
  - Incoming path 3: IF (GetItem(ItemNo,Item)) = False -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True -> IF (CompItem.IsAssemblyItem) = False
    - Unresolved incoming values: CalcMfgItems
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BOMComp."Resource Usage Type" = BOMComp."Resource Usage Type"::Fixed
- Source: AllObjects.txt:2895794
- Table field references:
  - BOMComp -> Table 90 (BOM Component).Resource Usage Type [Field 20, Option]
- Option member: Resource Usage Type::Fixed - resolved; allowed values: Direct, Fixed
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True -> IF (CompItem.IsAssemblyItem) = True
    - Unresolved incoming values: BOMComp."Resource Usage Type"
  - Incoming path 2: IF (GetItem(ItemNo,Item)) = True -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True -> IF (CompItem.IsAssemblyItem) = True
    - Unresolved incoming values: BOMComp."Resource Usage Type"
  - Incoming path 3: IF (GetItem(ItemNo,Item)) = False -> IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True -> IF (CompItem.IsAssemblyItem) = True
    - Unresolved incoming values: BOMComp."Resource Usage Type"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Lot Size" <> 0
- Source: AllObjects.txt:2895795
- Table field references:
  - Item -> Table 27 (Item).Lot Size [Field 5401, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True -> IF (CompItem.IsAssemblyItem) = True -> IF (BOMComp."Resource Usage Type" = BOMComp."Resource Usage Type"::Fixed) = True
    - Unresolved incoming values: Item."Lot Size"
  - Incoming path 2: IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True -> IF (CompItem.IsAssemblyItem) = True -> IF (BOMComp."Resource Usage Type" = BOMComp."Resource Usage Type"::Fixed) = True
    - Unresolved incoming values: Item."Lot Size"
  - Incoming path 3: IF (NOT Item.IsAssemblyItem) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (BOMComp.FINDSET) = True -> IF (CompItem.IsAssemblyItem OR CompItem.IsMfgItem) = True -> IF (CompItem.IsAssemblyItem) = True -> IF (BOMComp."Resource Usage Type" = BOMComp."Resource Usage Type"::Fixed) = True
    - Unresolved incoming values: Item."Lot Size"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.CalcMfgItem

IF condition: Level > MaxLevel
- Source: AllObjects.txt:2895944
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Level, MaxLevel
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetItem(ItemNo,Item)
- Source: AllObjects.txt:2895947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True
    - Unresolved incoming values: ItemNo, Item
  - Incoming path 2: IF (Level > MaxLevel) = False
    - Unresolved incoming values: ItemNo, Item
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcMultiLevel AND (Level <> 0)
- Source: AllObjects.txt:2895950
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = True
    - Unresolved incoming values: CalcMultiLevel, Level
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (GetItem(ItemNo,Item)) = True
    - Unresolved incoming values: CalcMultiLevel, Level
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = False
    - Unresolved incoming values: CalcMultiLevel, Level
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsMfgItem
- Source: AllObjects.txt:2895956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True
    - Unresolved incoming values: IsMfgItem
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True
    - Unresolved incoming values: IsMfgItem
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = False -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True
    - Unresolved incoming values: IsMfgItem
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Lot Size" <> 0
- Source: AllObjects.txt:2895957
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (IsMfgItem) = True
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (IsMfgItem) = True
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = False -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (IsMfgItem) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsAssemblyItem
- Source: AllObjects.txt:2895970
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (IsMfgItem) = False
    - Unresolved incoming values: IsAssemblyItem
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (IsMfgItem) = False
    - Unresolved incoming values: IsAssemblyItem
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = False -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (IsMfgItem) = False
    - Unresolved incoming values: IsAssemblyItem
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.DoCalcAssemblyItemPrice

IF condition: Level > MaxLevel
- Source: AllObjects.txt:2895894
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Level, MaxLevel
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcMultiLevel AND (Level <> 0)
- Source: AllObjects.txt:2895897
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True
    - Unresolved incoming values: CalcMultiLevel, Level
  - Incoming path 2: IF (Level > MaxLevel) = False
    - Unresolved incoming values: CalcMultiLevel, Level
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.IsAssemblyItem
- Source: AllObjects.txt:2895900
- Table field references:
  - Item.IsAssemblyItem: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True
    - Unresolved incoming values: Item.IsAssemblyItem
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True
    - Unresolved incoming values: Item.IsAssemblyItem
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = False
    - Unresolved incoming values: Item.IsAssemblyItem
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BOMComp.FIND('-')
- Source: AllObjects.txt:2895904
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (NOT Item.IsAssemblyItem) = True
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (NOT Item.IsAssemblyItem) = True
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = False -> IF (NOT Item.IsAssemblyItem) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.PrepareAssemblyCalculation

IF condition: NOT Item.IsAssemblyItem
- Source: AllObjects.txt:2895645
- Table field references:
  - Item.IsAssemblyItem: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item.IsAssemblyItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Depth = 0
- Source: AllObjects.txt:2895648
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Item.IsAssemblyItem) = True
    - Unresolved incoming values: Depth
  - Incoming path 2: IF (NOT Item.IsAssemblyItem) = False
    - Unresolved incoming values: Depth
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SubNonAssemblyItemWithList
- Source: AllObjects.txt:2895651
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Item.IsAssemblyItem) = True -> IF (Depth = 0) = True
    - Unresolved incoming values: SubNonAssemblyItemWithList
  - Incoming path 2: IF (NOT Item.IsAssemblyItem) = False -> IF (Depth = 0) = True
    - Unresolved incoming values: SubNonAssemblyItemWithList
  - Incoming path 3: IF (NOT Item.IsAssemblyItem) = True -> IF (Depth = 0) = False
    - Unresolved incoming values: SubNonAssemblyItemWithList
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 4 | 0 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 246 — Requisition Line | READ | 4 | 0 |
| Table 27 — Item | READ | 25 | 0 |
| Table 279 — Extended Text Header | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 3 | 0 |
| Table 32 — Item Ledger Entry | READ | 24 | 0 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 336 — Tracking Specification | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 8 | 0 |
| Table 348 — Dimension | READ | 3 | 1 |
| Table 352 — Default Dimension | READ | 4 | 1 |
| Table 37 — Sales Line | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 9 | 0 |
| Table 459 — Sales Prepayment % | READ | 1 | 0 |
| Table 460 — Purchase Prepayment % | READ | 1 | 0 |
| Table 50017 — P2B Item | READ | 3 | 1 |
| Table 50076 — Brand | READ | 1 | 1 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 3 | 0 |
| Table 5406 — Prod. Order Line | READ | 4 | 0 |
| Table 5407 — Prod. Order Component | READ | 4 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 3 | 0 |
| Table 5715 — Item Substitution | READ | 4 | 0 |
| Table 5717 — Item Cross Reference | READ | 1 | 0 |
| Table 5718 — Nonstock Item | READ | 3 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 3 | 0 |
| Table 5841 — Standard Cost Worksheet | READ | 7 | 0 |
| Table 5902 — Service Line | READ | 4 | 0 |
| Table 5940 — Service Item | READ | 3 | 0 |
| Table 5941 — Service Item Component | READ | 2 | 0 |
| Table 5945 — Troubleshooting Setup | READ | 2 | 0 |
| Table 5964 — Service Contract Line | READ | 2 | 0 |
| Table 6502 — Item Tracking Code | READ | 5 | 0 |
| Table 7002 — Sales Price | READ | 1 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7012 — Purchase Price | READ | 1 | 0 |
| Table 7014 — Purchase Line Discount | READ | 1 | 0 |
| Table 7134 — Item Budget Entry | READ | 2 | 0 |
| Table 7154 — Item Analysis View Entry | READ | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | READ | 1 | 0 |
| Table 7302 — Bin Content | READ | 2 | 0 |
| Table 7381 — Phys. Invt. Counting Period | READ | 1 | 0 |
| Table 7704 — Item Identifier | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 2 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 15 | 0 |
| Table 900 — Assembly Header | READ | 3 | 0 |
| Table 901 — Assembly Line | READ | 4 | 0 |
| Table 97 — Comment Line | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 7 | 1 |
| Table 99 — Item Vendor | READ | 6 | 0 |
| Table 99000754 — Work Center | READ | 2 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000763 — Routing Header | READ | 1 | 0 |
| Table 99000764 — Routing Line | READ | 1 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 2 | 0 |
| Table 99000771 — Production BOM Header | READ | 3 | 0 |
| Table 99000772 — Production BOM Line | READ | 7 | 0 |
| Table 99000829 — Planning Component | READ | 3 | 0 |
| Table 99000849 — Action Message Entry | READ | 2 | 0 |
| Table 99000850 — Planning Assignment | READ | 1 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 14 — Location | RELATION | 3 | 0 |
| Table 204 — Unit of Measure | RELATION | 4 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 260 — Tariff Number | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 8 | 0 |
| Table 308 — No. Series | RELATION | 3 | 0 |
| Table 321 — Tax Group | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 341 — Item Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 5 | 0 |
| Table 349 — Dimension Value | RELATION | 5 | 0 |
| Table 50073 — Reffcode DJP Mapping | RELATION | 1 | 1 |
| Table 50076 — Brand | RELATION | 1 | 1 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 3 | 0 |
| Table 5720 — Manufacturer | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 1 | 0 |
| Table 5904 — Service Item Group | RELATION | 1 | 0 |
| Table 6502 — Item Tracking Code | RELATION | 1 | 0 |
| Table 7305 — Special Equipment | RELATION | 1 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 7381 — Phys. Invt. Counting Period | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 99000771 — Production BOM Header | RELATION | 1 | 0 |
| Table 99000851 — Production Forecast Name | RELATION | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 27 — Item | VAR | 38 | 0 |
| Table 279 — Extended Text Header | VAR | 1 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 3 | 0 |
| Table 32 — Item Ledger Entry | VAR | 7 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 1 | 0 |
| Table 337 — Reservation Entry | VAR | 2 | 0 |
| Table 348 — Dimension | VAR | 1 | 1 |
| Table 352 — Default Dimension | VAR | 3 | 1 |
| Table 37 — Sales Line | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 1 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 460 — Purchase Prepayment % | VAR | 1 | 0 |
| Table 50017 — P2B Item | VAR | 1 | 1 |
| Table 50076 — Brand | VAR | 1 | 1 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 4 | 0 |
| Table 5715 — Item Substitution | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 1 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 7 | 0 |
| Table 5841 — Standard Cost Worksheet | VAR | 5 | 0 |
| Table 5902 — Service Line | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5945 — Troubleshooting Setup | VAR | 1 | 0 |
| Table 5956 — Resource Skill | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7012 — Purchase Price | VAR | 1 | 0 |
| Table 7014 — Purchase Line Discount | VAR | 1 | 0 |
| Table 7134 — Item Budget Entry | VAR | 1 | 0 |
| Table 7154 — Item Analysis View Entry | VAR | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 1 | 0 |
| Table 7381 — Phys. Invt. Counting Period | VAR | 1 | 0 |
| Table 7704 — Item Identifier | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 1 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 90 — BOM Component | VAR | 4 | 0 |
| Table 900 — Assembly Header | VAR | 3 | 0 |
| Table 901 — Assembly Line | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 2 | 0 |
| Table 97 — Comment Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 4 | 0 |
| Table 99 — Item Vendor | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 3 | 0 |
| Table 99000758 — Machine Center | VAR | 2 | 0 |
| Table 99000763 — Routing Header | VAR | 2 | 0 |
| Table 99000764 — Routing Line | VAR | 2 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 2 | 0 |
| Table 99000771 — Production BOM Header | VAR | 4 | 0 |
| Table 99000772 — Production BOM Line | VAR | 4 | 0 |
| Table 99000779 — Production BOM Version | VAR | 1 | 0 |
| Table 99000786 — Routing Version | VAR | 1 | 0 |
| Table 99000829 — Planning Component | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 1 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 27 — Item | WRITE | 4 | 0 |
| Table 279 — Extended Text Header | WRITE | 1 | 0 |
| Table 30 — Item Translation | WRITE | 1 | 0 |
| Table 337 — Reservation Entry | WRITE | 2 | 0 |
| Table 352 — Default Dimension | WRITE | 5 | 1 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 460 — Purchase Prepayment % | WRITE | 1 | 0 |
| Table 50017 — P2B Item | WRITE | 5 | 1 |
| Table 5401 — Item Variant | WRITE | 1 | 0 |
| Table 5404 — Item Unit of Measure | WRITE | 2 | 0 |
| Table 5700 — Stockkeeping Unit | WRITE | 1 | 0 |
| Table 5715 — Item Substitution | WRITE | 2 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5718 — Nonstock Item | WRITE | 1 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 5945 — Troubleshooting Setup | WRITE | 1 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7012 — Purchase Price | WRITE | 1 | 0 |
| Table 7014 — Purchase Line Discount | WRITE | 1 | 0 |
| Table 7134 — Item Budget Entry | WRITE | 1 | 0 |
| Table 7154 — Item Analysis View Entry | WRITE | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7704 — Item Identifier | WRITE | 1 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 90 — BOM Component | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 1 | 0 |
| Table 99 — Item Vendor | WRITE | 1 | 0 |
| Table 99000779 — Production BOM Version | WRITE | 1 | 0 |
| Table 99000786 — Routing Version | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 1 | 0 |
| Table 99000850 — Planning Assignment | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5812.CalcAssemblyItem | STANDARD_UNCHANGED | Table 27.IsMfgItem | MODIFIED_STANDARD |
| Codeunit 5812.CalcItem | STANDARD_UNCHANGED | Table 27.IsMfgItem | MODIFIED_STANDARD |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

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

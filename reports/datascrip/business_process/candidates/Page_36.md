# NAV Business Process: Page 36

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 36`
- Maximum call depth: `5`
- Procedures discovered: `38`
- CALL edges: `62`
- Procedures with condition analysis: `38`
- Table metadata loaded: `130`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 38 |
| Call edges | 62 |
| Tables referenced | 130 |
| Unresolved call targets | 0 |
| Table usage DELETE | 4 |
| Table usage DELETEALL | 31 |
| Table usage INSERT | 13 |
| Table usage MODIFY | 15 |
| Table usage MODIFYALL | 5 |
| Table usage READ | 456 |
| Table usage REF | 16 |
| Table usage RELATION | 66 |
| Table usage VALIDATE | 5 |
| Table usage VAR | 295 |
| Table usage WRITE | 68 |
| Source effect confirmation | 1 |
| Source effect error | 5 |
| Source effect exit | 36 |
| Source effect object_run | 1 |
| Source effect record_filter | 27 |
| Source effect record_lookup | 23 |
| Source effect record_validation | 8 |
| Source effect record_write | 10 |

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
  - Evidence: `Codeunit5812.txt:389` — `Item.GET(ItemNo);`
- **exit** — IF (Depth > 1) THEN → CASE (STRMENU(Text001,1,Instruction)) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:394` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:403` — `Item.GET(ItemNo);`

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
  - Evidence: `Codeunit5812.txt:185` — `Item.GET(ItemNo);`
- **exit** — IF (NewUseAssemblyList) ELSE → IF (NOT Item.IsMfgItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:190` — `EXIT;`
- **exit** — IF (NOT NewUseAssemblyList OR (Depth > 1)) THEN → CASE (STRMENU(Text001,1,Instruction)) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:194` — `EXIT;`
- **confirmation** — IF (NewUseAssemblyList) THEN → IF (NewCalcMultiLevel AND AssemblyContainsProdBOM) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:205` — `CalcMfgItems := CONFIRM(CalcMfgPrompt,FALSE,Item."No.");`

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
| Table 27 | MODIFY | 1 |
| Table 27 | READ | 1 |
| Table 27 | VALIDATE | 1 |
| Table 27 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:80-81` — `WITH FromItem DO BEGIN
        Item.GET("No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:82` — `Item.VALIDATE("Standard Cost","Standard Cost");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:94` — `Item.MODIFY;`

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
  - Evidence: `Codeunit5812.txt:262` — `ERROR(Text000,MaxLevel);`
- **exit** — IF (GetItem(ItemNo,Item)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:265` — `EXIT;`
- **exit** — IF (NOT Item.IsAssemblyItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:268` — `EXIT;`
- **exit** — IF (NOT CalcMultiLevel AND (Level <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:271` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:273` — `BOMComp.SETRANGE("Parent Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:274` — `BOMComp.SETFILTER(Type,'<>%1',BOMComp.Type::" ");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:319` — `Res.GET(BOMComp."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:377` — `TempItem.INSERT`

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
  - Evidence: `Codeunit5812.txt:465` — `ERROR(Text000,MaxLevel);`
- **exit** — IF (GetItem(ItemNo,Item)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:468` — `EXIT;`
- **exit** — IF (NOT CalcMultiLevel AND (Level <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:471` — `EXIT;`
- **exit** — IF (IsMfgItem) ELSE → IF (IsAssemblyItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:492` — `EXIT`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:517` — `TempItem.INSERT;`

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
| Table 27 | MODIFY | 1 |
| Table 156 | READ | 1 |
| Table 27 | READ | 1 |
| Table 90 | READ | 3 |
| Table 27 | VALIDATE | 1 |
| Table 27 | WRITE | 1 |

**Source-level effects by branch**

- **error** — IF (Level > MaxLevel) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:415` — `ERROR(Text000,MaxLevel);`
- **exit** — IF (NOT CalcMultiLevel AND (Level <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:418` — `EXIT;`
- **exit** — IF (NOT Item.IsAssemblyItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:421` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:423` — `BOMComp.SETRANGE("Parent Item No.",Item."No.");`
- **record_lookup** — IF (BOMComp.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:425-429` — `REPEAT
          CASE BOMComp.Type OF
            BOMComp.Type::Item:
              IF CompItem.GET(BOMComp."No.")THEN BEGIN
                DoCalcAssemblyItemPrice(CompItem,Level + 1);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:435-440` — `BOMComp.Type::Resource:
              IF CompResource.GET(BOMComp."No.") THEN
                UnitPrice +=
                  BOMComp."Quantity per" *
                  UOMMgt.GetResQtyPerUnitOfMeasure(CompResource,BOMComp."Unit of Measure Code") *
                  CompResource."Unit Price";`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:444` — `Item.VALIDATE("Unit Price",UnitPrice);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:445` — `Item.MODIFY(TRUE)`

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
  - Evidence: `Codeunit5812.txt:166` — `ERROR(NonAssemblyItemError,Item."No.",Item.Description,CalculationTarget);`
- **error** — IF (Depth = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:169` — `ERROR(NoAssemblyListError,Item."No.",Item.Description,CalculationTarget);`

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
  - Evidence: `Codeunit5812.txt:51` — `TempItem.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:52` — `ProdBOMVersionErrBuf.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:53` — `RtngVersionErrBuf.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:64` — `MfgSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:65` — `GLSetup.GET;`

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
  - Evidence: `Table27.txt:2210` — `EXIT("Replenishment System" = "Replenishment System"::"Prod. Order");`

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 3
- Call path: Page 36 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.DoCalcAssemblyItemPrice → Codeunit 5402.GetQtyPerUnitOfMeasure
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:24` — `Item.TESTFIELD("No.");`
- **exit** — IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:26` — `EXIT(1);`
- **record_lookup** — IF ((Item."No." <> ItemUnitOfMeasure."Item No.") OR
         (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:30` — `ItemUnitOfMeasure.GET(Item."No.",UnitOfMeasureCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:31` — `ItemUnitOfMeasure.TESTFIELD("Qty. per Unit of Measure");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:32` — `EXIT(ItemUnitOfMeasure."Qty. per Unit of Measure");`

---

### Codeunit 5402.GetResQtyPerUnitOfMeasure

- Depth: 3
- Call path: Page 36 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.DoCalcAssemblyItemPrice → Codeunit 5402.GetResQtyPerUnitOfMeasure
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 205 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:37` — `Resource.TESTFIELD("No.");`
- **exit** — IF (UnitOfMeasureCode IN [Resource."Base Unit of Measure",'']) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:39` — `EXIT(1);`
- **record_lookup** — IF ((Resource."No." <> ResourceUnitOfMeasure."Resource No.") OR
         (UnitOfMeasureCode <> ResourceUnitOfMeasure.Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:43` — `ResourceUnitOfMeasure.GET(Resource."No.",UnitOfMeasureCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:44` — `ResourceUnitOfMeasure.TESTFIELD("Qty. per Unit of Measure");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5402.txt:45` — `EXIT(ResourceUnitOfMeasure."Qty. per Unit of Measure");`

---

### Codeunit 5812.AnalyzeAssemblyList

- Depth: 3
- Call path: Page 36 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.PrepareAssemblyCalculation → Codeunit 5812.AnalyzeAssemblyList
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 90 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:102` — `EXIT`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:104` — `BOMComponent.SETRANGE("Parent Item No.",Item."No.");`
- **exit** — IF (BOMComponent.FINDSET) THEN → IF (NOT Item.IsAssemblyItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:108` — `EXIT`
- **record_lookup** — IF (BOMComponent.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:112-114` — `REPEAT
          IF BOMComponent.Type = BOMComponent.Type::Item THEN BEGIN
            SubItem.GET(BOMComponent."No.");`

---

### Codeunit 5812.CalcCostPerUnit

- Depth: 3
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcCostPerUnit
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:616` — `EXIT(ROUND(CostPerLot / LotSize,GLSetup."Unit-Amount Rounding Precision"));`

---

### Codeunit 5812.CalcProdBOMCost

- Depth: 3
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (ProdBOMNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:549` — `EXIT;`

---

### Codeunit 5812.CalcRtngCost

- Depth: 3
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000763 | READ | 1 |
| Table 99000764 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (RtngLine.CertifiedRoutingVersionExists(RtngHeaderNo,CalculationDate)) THEN → IF (RtngLine."Version Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:590` — `RtngHeader.GET(RtngHeaderNo);`

---

### Codeunit 5812.GetItem

- Depth: 3
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcAssemblyItem → Codeunit 5812.GetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5841 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (TempItem.GET(ItemNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:654` — `Item.GET(ItemNo);`

---

### Codeunit 5812.GetResCost

- Depth: 3
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcAssemblyItem → Codeunit 5812.GetResCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5841 | READ | 1 |

**Source-level effects by branch**

- **object_run** — IF (TempResCost.GET(TempResCost.Type::Resource,No)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:725` — `CODEUNIT.RUN(CODEUNIT::"Resource-Find Cost",ResCost);`
- **record_write** — IF (TempResCost.GET(TempResCost.Type::Resource,No)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:738` — `TempResCost.INSERT;`

---

### Codeunit 5836.CalcOvhdCost

- Depth: 3
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5836.CalcOvhdCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:531` — `EXIT(DirCost * IndirCostPct / 100 + OvhdRate * QtyBase);`

---

### Codeunit 5836.CalcQtyAdjdForBOMScrap

- Depth: 3
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5836.CalcQtyAdjdForBOMScrap
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:511` — `EXIT(Qty * (1 + ScrapPct / 100));`

---

### Table 27.IsAssemblyItem

- Depth: 3
- Call path: Page 36 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.DoCalcAssemblyItemPrice → Table 27.IsAssemblyItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table27.txt:2215` — `EXIT("Replenishment System" = "Replenishment System"::Assembly);`

---

### Codeunit 5812.AnalyzeProdBOM

- Depth: 4
- Call path: Page 36 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.PrepareAssemblyCalculation → Codeunit 5812.AnalyzeAssemblyList → Codeunit 5812.AnalyzeProdBOM
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 99000772 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (ProdBOMLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:136-140` — `REPEAT
          CASE ProdBOMLine.Type OF
            ProdBOMLine.Type::Item:
              BEGIN
                SubItem.GET(ProdBOMLine."No.");`

---

### Codeunit 5812.CalcRtngLineCost

- Depth: 4
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Codeunit 5812.CalcRtngLineCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000754 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:877-879` — `WITH RtngLine DO BEGIN
        IF (Type = Type::"Work Center") AND ("No." <> '') THEN
          WorkCenter.GET("No.");`

---

### Codeunit 5812.IncrCost

- Depth: 4
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5812.IncrCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5812.SetProdBOMFilters

- Depth: 4
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5812.SetProdBOMFilters
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000771 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PBOMVersionCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:527` — `ProdBOMHeader.GET(ProdBOMNo);`

---

### Codeunit 5812.TestRtngVersionIsCertified

- Depth: 4
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Codeunit 5812.TestRtngVersionIsCertified
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — IF (RtngVersionCode = '') THEN → IF (RtngHeader.Status <> RtngHeader.Status::Certified) THEN → IF (LogErrors) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:907` — `RtngHeader.TESTFIELD(Status,RtngHeader.Status::Certified);`

---

### Codeunit 5836.CalcCompItemQtyBase

- Depth: 4
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5836.CalcCompItemQtyBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000764 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:449-451` — `WITH ProdBOMComponent DO BEGIN
        IF (RtngNo <> '') AND AdjdForRtngScrap THEN BEGIN
          RtngLine.SETRANGE("Routing No.",RtngNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:452` — `RtngLine.SETRANGE("Version Code",VersionMgt.GetRtngVersion(RtngNo,CalculationDate,TRUE));`
- **record_filter** — IF (NOT RtngLine.ISEMPTY) THEN → IF ("Routing Link Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:455` — `RtngLine.SETRANGE("Routing Link Code","Routing Link Code");`
- **record_lookup** — IF (NOT RtngLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:456` — `OK := RtngLine.FINDFIRST;`
- **record_filter** — IF (NOT RtngLine.ISEMPTY) THEN → IF (NOT OK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:458` — `RtngLine.SETRANGE("Routing Link Code");`
- **record_lookup** — IF (NOT RtngLine.ISEMPTY) THEN → IF (NOT OK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:459` — `OK := RtngLine.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:467-468` — `EXIT(
          CalcQtyAdjdForBOMScrap(MfgItemQtyBase * Quantity * GetQtyPerUnitOfMeasure,"Scrap %"));`

---

### Codeunit 5836.CalcDirUnitCost

- Depth: 4
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcAssemblyItem → Codeunit 5812.GetResCost → Codeunit 5836.CalcDirUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:526` — `EXIT((UnitCost - OvhdRate) / (1 + IndirCostPct / 100));`

---

### Codeunit 99000756.GetBOMUnitOfMeasure

- Depth: 4
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 99000756.GetBOMUnitOfMeasure
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000771 | READ | 1 |
| Table 99000779 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (BOMHeaderNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:41` — `EXIT('');`
- **record_lookup** — IF (VersionCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:44` — `ProdBOMHeader.GET(BOMHeaderNo);`
- **exit** — IF (VersionCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:45` — `EXIT(ProdBOMHeader."Unit of Measure Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:48` — `ProdBOMVersion.GET(BOMHeaderNo,VersionCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:49` — `EXIT(ProdBOMVersion."Unit of Measure Code");`

---

### Table 99000764.CertifiedRoutingVersionExists

- Depth: 4
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Table 99000764.CertifiedRoutingVersionExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000763 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (RtngHeaderNo = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table99000764.txt:367` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table99000764.txt:369` — `RtngHeader.GET(RtngHeaderNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table99000764.txt:377` — `EXIT(FINDSET);`

---

### Codeunit 5812.CalcRtngCostPerUnit

- Depth: 5
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Codeunit 5812.CalcRtngLineCost → Codeunit 5812.CalcRtngCostPerUnit
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5812.InsertInErrBuf

- Depth: 5
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Codeunit 5812.TestRtngVersionIsCertified → Codeunit 5812.InsertInErrBuf
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NOT LogErrors) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:633` — `EXIT;`

---

### Codeunit 5812.TestBOMVersionIsCertified

- Depth: 5
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5812.SetProdBOMFilters → Codeunit 5812.TestBOMVersionIsCertified
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — IF (BOMVersionCode = '') THEN → IF (ProdBOMHeader.Status <> ProdBOMHeader.Status::Certified) THEN → IF (LogErrors) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:626` — `ProdBOMHeader.TESTFIELD(Status,ProdBOMHeader.Status::Certified);`

---

### Codeunit 5836.CalcCostTime

- Depth: 5
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Codeunit 5812.CalcRtngLineCost → Codeunit 5836.CalcCostTime
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcQtyAdjdForRoutingScrap

- Depth: 5
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5836.CalcCompItemQtyBase → Codeunit 5836.CalcQtyAdjdForRoutingScrap
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:516` — `EXIT(Qty * (1 + ScrapFactorPctAccum) + FixedScrapQtyAccum);`

---

### Codeunit 99000752.Calculate

- Depth: 5
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Table 99000764.CertifiedRoutingVersionExists → Codeunit 99000752.Calculate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000764 | MODIFY | 1 |
| Table 99000764 | MODIFYALL | 1 |
| Table 99000764 | READ | 11 |
| Table 99000786 | READ | 1 |
| Table 99000764 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:246` — `RtngLine.SETCURRENTKEY("Routing No.","Version Code","Sequence No. (Backward)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:247` — `RtngLine.SETRANGE("Routing No.",RtngHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:248` — `RtngLine.SETRANGE("Version Code",VersionCode);`
- **exit** — IF (RtngLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:250` — `EXIT;`
- **record_lookup** — IF (VersionCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:253` — `RtngVersion.GET(RtngHeader."No.",VersionCode);`
- **record_filter** — IF (RtngLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:265-267` — `REPEAT
          IF RtngLine."Next Operation No." <> '' THEN BEGIN
            RtngLine2.SETRANGE("Routing No.",RtngLine."Routing No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:268` — `RtngLine2.SETRANGE("Version Code",VersionCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:269` — `RtngLine2.SETFILTER("Operation No.",RtngLine."Next Operation No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:295` — `RtngLine.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:298` — `RtngLine.MODIFYALL(Recalculate,FALSE);`

---

### Codeunit 99000752.NeedsCalculation

- Depth: 5
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Table 99000764.CertifiedRoutingVersionExists → Codeunit 99000752.NeedsCalculation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000764 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:230` — `RtngLine.SETRANGE("Routing No.",RtngHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:231` — `RtngLine.SETRANGE("Version Code",VersionCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:232` — `RtngLine.SETRANGE(Recalculate,TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000752.txt:233` — `EXIT(RtngLine.FINDFIRST);`

---

### Codeunit 99000756.GetBOMVersion

- Depth: 5
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5812.SetProdBOMFilters → Codeunit 99000756.GetBOMVersion
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000779 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:22` — `ProdBOMVersion.SETCURRENTKEY("Production BOM No.","Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:23` — `ProdBOMVersion.SETRANGE("Production BOM No.",BOMHeaderNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:24` — `ProdBOMVersion.SETFILTER("Starting Date",'%1|..%2',0D,Date);`
- **record_filter** — IF (OnlyCertified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:26` — `ProdBOMVersion.SETRANGE(Status,ProdBOMVersion.Status::Certified)`
- **record_filter** — IF (OnlyCertified) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:28` — `ProdBOMVersion.SETFILTER(Status,'<>%1',ProdBOMVersion.Status::Closed);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:32` — `EXIT(ProdBOMVersion."Version Code");`

---

### Codeunit 99000756.GetRtngVersion

- Depth: 5
- Call path: Page 36 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5836.CalcCompItemQtyBase → Codeunit 99000756.GetRtngVersion
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000786 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:56` — `RtngVersion.SETCURRENTKEY("Routing No.","Starting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:57` — `RtngVersion.SETRANGE("Routing No.",RoutingNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:58` — `RtngVersion.SETFILTER("Starting Date",'%1|..%2',0D,Date);`
- **record_filter** — IF (OnlyCertified) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:60` — `RtngVersion.SETRANGE(Status,RtngVersion.Status::Certified)`
- **record_filter** — IF (OnlyCertified) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:62` — `RtngVersion.SETFILTER(Status,'<>%1',RtngVersion.Status::Closed);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000756.txt:67` — `EXIT(RtngVersion."Version Code");`

---

## 4. Condition-to-data lineage

### Codeunit 5812.CalcAssemblyItemPrice

IF condition: Depth > 1
- Source: Codeunit5812.txt:391
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Depth
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: STRMENU(Text001,1,Instruction)
- Source: Codeunit5812.txt:392
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.CalcItem

IF condition: NewUseAssemblyList
- Source: Codeunit5812.txt:186
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewUseAssemblyList
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.IsMfgItem
- Source: Codeunit5812.txt:189
- Table field references:
  - Item.IsMfgItem: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewUseAssemblyList) = False
    - Unresolved incoming values: Item.IsMfgItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NewUseAssemblyList OR (Depth > 1)
- Source: Codeunit5812.txt:191
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewUseAssemblyList) = True
    - Unresolved incoming values: NewUseAssemblyList, Depth
  - Incoming path 2: IF (NewUseAssemblyList) = False -> IF (NOT Item.IsMfgItem) = True
    - Unresolved incoming values: NewUseAssemblyList, Depth
  - Incoming path 3: IF (NewUseAssemblyList) = False -> IF (NOT Item.IsMfgItem) = False
    - Unresolved incoming values: NewUseAssemblyList, Depth
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: STRMENU(Text001,1,Instruction)
- Source: Codeunit5812.txt:192
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewUseAssemblyList
- Source: Codeunit5812.txt:203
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
- Source: Codeunit5812.txt:204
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
- Source: Codeunit5812.txt:210
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (0) -> IF (NewUseAssemblyList) = True -> IF (NewCalcMultiLevel AND AssemblyContainsProdBOM) = True
  - Incoming path 2: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (1) -> IF (NewUseAssemblyList) = True -> IF (NewCalcMultiLevel AND AssemblyContainsProdBOM) = True
  - Incoming path 3: IF (NewUseAssemblyList) = True -> IF (NOT NewUseAssemblyList OR (Depth > 1)) = True -> CASE STRMENU(Text001,1,Instruction) IN (2) -> IF (NewUseAssemblyList) = True -> IF (NewCalcMultiLevel AND AssemblyContainsProdBOM) = True
  - 42 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.CalcAssemblyItem

IF condition: Level > MaxLevel
- Source: Codeunit5812.txt:261
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Level, MaxLevel
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetItem(ItemNo,Item)
- Source: Codeunit5812.txt:264
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True
    - Unresolved incoming values: ItemNo, Item
  - Incoming path 2: IF (Level > MaxLevel) = False
    - Unresolved incoming values: ItemNo, Item
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.IsAssemblyItem
- Source: Codeunit5812.txt:267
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
- Source: Codeunit5812.txt:270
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
- Source: Codeunit5812.txt:275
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
- Source: Codeunit5812.txt:294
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
- Source: Codeunit5812.txt:295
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
- Source: Codeunit5812.txt:298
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
- Source: Codeunit5812.txt:314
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
- Source: Codeunit5812.txt:315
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
- Source: Codeunit5812.txt:464
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Level, MaxLevel
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GetItem(ItemNo,Item)
- Source: Codeunit5812.txt:467
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True
    - Unresolved incoming values: ItemNo, Item
  - Incoming path 2: IF (Level > MaxLevel) = False
    - Unresolved incoming values: ItemNo, Item
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcMultiLevel AND (Level <> 0)
- Source: Codeunit5812.txt:470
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
- Source: Codeunit5812.txt:476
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
- Source: Codeunit5812.txt:477
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (IsMfgItem) = True
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (GetItem(ItemNo,Item)) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (IsMfgItem) = True
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (GetItem(ItemNo,Item)) = False -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (IsMfgItem) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsAssemblyItem
- Source: Codeunit5812.txt:490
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
- Source: Codeunit5812.txt:414
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Level, MaxLevel
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcMultiLevel AND (Level <> 0)
- Source: Codeunit5812.txt:417
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True
    - Unresolved incoming values: CalcMultiLevel, Level
  - Incoming path 2: IF (Level > MaxLevel) = False
    - Unresolved incoming values: CalcMultiLevel, Level
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.IsAssemblyItem
- Source: Codeunit5812.txt:420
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
- Source: Codeunit5812.txt:424
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Level > MaxLevel) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (NOT Item.IsAssemblyItem) = True
  - Incoming path 2: IF (Level > MaxLevel) = False -> IF (NOT CalcMultiLevel AND (Level <> 0)) = True -> IF (NOT Item.IsAssemblyItem) = True
  - Incoming path 3: IF (Level > MaxLevel) = True -> IF (NOT CalcMultiLevel AND (Level <> 0)) = False -> IF (NOT Item.IsAssemblyItem) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.PrepareAssemblyCalculation

IF condition: NOT Item.IsAssemblyItem
- Source: Codeunit5812.txt:165
- Table field references:
  - Item.IsAssemblyItem: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item.IsAssemblyItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Depth = 0
- Source: Codeunit5812.txt:168
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Item.IsAssemblyItem) = True
    - Unresolved incoming values: Depth
  - Incoming path 2: IF (NOT Item.IsAssemblyItem) = False
    - Unresolved incoming values: Depth
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SubNonAssemblyItemWithList
- Source: Codeunit5812.txt:171
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Item.IsAssemblyItem) = True -> IF (Depth = 0) = True
    - Unresolved incoming values: SubNonAssemblyItemWithList
  - Incoming path 2: IF (NOT Item.IsAssemblyItem) = False -> IF (Depth = 0) = True
    - Unresolved incoming values: SubNonAssemblyItemWithList
  - Incoming path 3: IF (NOT Item.IsAssemblyItem) = True -> IF (Depth = 0) = False
    - Unresolved incoming values: SubNonAssemblyItemWithList
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5402.GetQtyPerUnitOfMeasure

IF condition: UnitOfMeasureCode IN [Item."Base Unit of Measure",'']
- Source: Codeunit5402.txt:25
- Table field references:
  - Item -> Table 27 (Item).Base Unit of Measure [Field 8, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UnitOfMeasureCode, Item."Base Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."No." <> ItemUnitOfMeasure."Item No.") OR          (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)
- Source: Codeunit5402.txt:27
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) = True
    - Unresolved incoming values: Item."No.", ItemUnitOfMeasure."Item No.", UnitOfMeasureCode, ItemUnitOfMeasure.Code
  - Incoming path 2: IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) = False
    - Unresolved incoming values: Item."No.", ItemUnitOfMeasure."Item No.", UnitOfMeasureCode, ItemUnitOfMeasure.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5402.GetResQtyPerUnitOfMeasure

IF condition: UnitOfMeasureCode IN [Resource."Base Unit of Measure",'']
- Source: Codeunit5402.txt:38
- Table field references:
  - Resource -> Table 156 (Resource).Base Unit of Measure [Field 18, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UnitOfMeasureCode, Resource."Base Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Resource."No." <> ResourceUnitOfMeasure."Resource No.") OR          (UnitOfMeasureCode <> ResourceUnitOfMeasure.Code)
- Source: Codeunit5402.txt:40
- Table field references:
  - Resource -> Table 156 (Resource).No. [Field 1, Code20]
  - ResourceUnitOfMeasure -> Table 205 (Resource Unit of Measure).Resource No. [Field 1, Code20]
  - ResourceUnitOfMeasure -> Table 205 (Resource Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (UnitOfMeasureCode IN [Resource."Base Unit of Measure",'']) = True
    - Unresolved incoming values: Resource."No.", ResourceUnitOfMeasure."Resource No.", UnitOfMeasureCode, ResourceUnitOfMeasure.Code
  - Incoming path 2: IF (UnitOfMeasureCode IN [Resource."Base Unit of Measure",'']) = False
    - Unresolved incoming values: Resource."No.", ResourceUnitOfMeasure."Resource No.", UnitOfMeasureCode, ResourceUnitOfMeasure.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.AnalyzeAssemblyList

IF condition: Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))
- Source: Codeunit5812.txt:96
- Table field references:
  - Item -> Table 27 (Item).Production BOM No. [Field 99000751, Code20]
  - Item -> Table 27 (Item).Routing No. [Field 99000750, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Production BOM No.", Item."Routing No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Production BOM No." <> ''
- Source: Codeunit5812.txt:98
- Table field references:
  - Item -> Table 27 (Item).Production BOM No. [Field 99000751, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))) = True
    - Unresolved incoming values: Item."Production BOM No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BOMComponent.FINDSET
- Source: Codeunit5812.txt:105
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))) = True -> IF (Item."Production BOM No." <> '') = True
    - Unresolved incoming values: BOMComponent.FINDSET
  - Incoming path 2: IF (Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))) = True -> IF (Item."Production BOM No." <> '') = False
    - Unresolved incoming values: BOMComponent.FINDSET
  - Incoming path 3: IF (Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))) = False
    - Unresolved incoming values: BOMComponent.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.IsAssemblyItem
- Source: Codeunit5812.txt:106
- Table field references:
  - Item.IsAssemblyItem: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))) = True -> IF (Item."Production BOM No." <> '') = True -> IF (BOMComponent.FINDSET) = True
    - Unresolved incoming values: Item.IsAssemblyItem
  - Incoming path 2: IF (Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))) = True -> IF (Item."Production BOM No." <> '') = False -> IF (BOMComponent.FINDSET) = True
    - Unresolved incoming values: Item.IsAssemblyItem
  - Incoming path 3: IF (Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))) = False -> IF (BOMComponent.FINDSET) = True
    - Unresolved incoming values: Item.IsAssemblyItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MaxDepth > Depth
- Source: Codeunit5812.txt:117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))) = True -> IF (Item."Production BOM No." <> '') = True -> IF (BOMComponent.FINDSET) = True -> IF (NOT Item.IsAssemblyItem) = True
    - Unresolved incoming values: MaxDepth, Depth
  - Incoming path 2: IF (Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))) = True -> IF (Item."Production BOM No." <> '') = False -> IF (BOMComponent.FINDSET) = True -> IF (NOT Item.IsAssemblyItem) = True
    - Unresolved incoming values: MaxDepth, Depth
  - Incoming path 3: IF (Item.IsMfgItem AND ((Item."Production BOM No." <> '') OR (Item."Routing No." <> ''))) = False -> IF (BOMComponent.FINDSET) = True -> IF (NOT Item.IsAssemblyItem) = True
    - Unresolved incoming values: MaxDepth, Depth
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.CalcProdBOMCost

IF condition: ProdBOMNo = ''
- Source: Codeunit5812.txt:548
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdBOMNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTypeItem
- Source: Codeunit5812.txt:553
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdBOMNo = '') = True
    - Unresolved incoming values: IsTypeItem
  - Incoming path 2: IF (ProdBOMNo = '') = False
    - Unresolved incoming values: IsTypeItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Type
- Source: Codeunit5812.txt:564
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.CalcRtngCost

IF condition: RtngLine.CertifiedRoutingVersionExists(RtngHeaderNo,CalculationDate)
- Source: Codeunit5812.txt:588
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RtngHeaderNo, CalculationDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RtngLine."Version Code" = ''
- Source: Codeunit5812.txt:589
- Table field references:
  - RtngLine -> Table 99000764 (Routing Line).Version Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RtngLine.CertifiedRoutingVersionExists(RtngHeaderNo,CalculationDate)) = True
    - Unresolved incoming values: RtngLine."Version Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.GetItem

IF condition: TempItem.GET(ItemNo)
- Source: Codeunit5812.txt:650
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (StdCostWkshName <> '') AND            NOT (Item.IsMfgItem OR Item.IsAssemblyItem)
- Source: Codeunit5812.txt:655
- Table field references:
  - Item.IsMfgItem OR Item: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempItem.GET(ItemNo)) = False
    - Unresolved incoming values: StdCostWkshName, Item.IsMfgItem OR Item
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdCostWksh.GET(StdCostWkshName,StdCostWksh.Type::Item,ItemNo)
- Source: Codeunit5812.txt:658
- Table field references:
  - StdCostWksh -> Table 5841 (Standard Cost Worksheet).Type [Field 3, Option]
- Option member: Type::Item - resolved; allowed values: Item, Work Center, Machine Center, Resource
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempItem.GET(ItemNo)) = False -> IF ((StdCostWkshName <> '') AND            NOT (Item.IsMfgItem OR Item.IsAssemblyItem)) = True
    - Unresolved incoming values: StdCostWkshName, StdCostWksh.Type, ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.GetResCost

IF condition: TempResCost.GET(TempResCost.Type::Resource,No)
- Source: Codeunit5812.txt:719
- Table field references:
  - TempResCost -> Table 202 (Resource Cost).Type [Field 1, Option]
- Option member: Type::Resource - resolved; allowed values: Resource, Group(Resource), All
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempResCost.Type, No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdCostWkshName <> ''
- Source: Codeunit5812.txt:727
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempResCost.GET(TempResCost.Type::Resource,No)) = False
    - Unresolved incoming values: StdCostWkshName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StdCostWksh.GET(StdCostWkshName,StdCostWksh.Type::Resource,No)
- Source: Codeunit5812.txt:728
- Table field references:
  - StdCostWksh -> Table 5841 (Standard Cost Worksheet).Type [Field 3, Option]
- Option member: Type::Resource - resolved; allowed values: Item, Work Center, Machine Center, Resource
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempResCost.GET(TempResCost.Type::Resource,No)) = False -> IF (StdCostWkshName <> '') = True
    - Unresolved incoming values: StdCostWkshName, StdCostWksh.Type, No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.AnalyzeProdBOM

IF condition: ProdBOMLine.FINDSET
- Source: Codeunit5812.txt:133
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdBOMLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MaxDepth > Depth
- Source: Codeunit5812.txt:143
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ProdBOMLine.FINDSET) = True
    - Unresolved incoming values: MaxDepth, Depth
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MaxDepth > Depth
- Source: Codeunit5812.txt:151
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProdBOMLine.FINDSET) = True -> IF (MaxDepth > Depth) = True
    - Unresolved incoming values: MaxDepth, Depth
  - Incoming path 2: IF (ProdBOMLine.FINDSET) = True -> IF (MaxDepth > Depth) = False
    - Unresolved incoming values: MaxDepth, Depth
  - Incoming path 3: IF (ProdBOMLine.FINDSET) = False
    - Unresolved incoming values: MaxDepth, Depth
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.CalcRtngLineCost

IF condition: (Type = Type::"Work Center") AND (WorkCenter."Subcontractor No." <> '')
- Source: Codeunit5812.txt:892
- Table field references:
  - WorkCenter -> Table 99000754 (Work Center).Subcontractor No. [Field 18, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type, WorkCenter."Subcontractor No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.SetProdBOMFilters

IF condition: PBOMVersionCode = ''
- Source: Codeunit5812.txt:526
- Assignment provenance: path_specific; symbolic only, not evaluated
    - PBOMVersionCode := VersionMgt.GetBOMVersion(ProdBOMNo,CalculationDate,TRUE) (source line 524)
      - Upstream ProdBOMNo has no tracked assignment on this path
      - Upstream CalculationDate has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.TestRtngVersionIsCertified

IF condition: RtngVersionCode = ''
- Source: Codeunit5812.txt:902
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RtngVersionCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RtngHeader.Status <> RtngHeader.Status::Certified
- Source: Codeunit5812.txt:903
- Table field references:
  - RtngHeader -> Table 99000763 (Routing Header).Status [Field 20, Option]
- Option member: Status::Certified - resolved; allowed values: New, Certified, Under Development, Closed
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RtngVersionCode = '') = True
    - Unresolved incoming values: RtngHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LogErrors
- Source: Codeunit5812.txt:904
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RtngVersionCode = '') = True -> IF (RtngHeader.Status <> RtngHeader.Status::Certified) = True
    - Unresolved incoming values: LogErrors
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcCompItemQtyBase

IF condition: NOT RtngLine.ISEMPTY
- Source: Codeunit5836.txt:453
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RtngLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Routing Link Code" <> ''
- Source: Codeunit5836.txt:454
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RtngLine.ISEMPTY) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OK
- Source: Codeunit5836.txt:457
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RtngLine.ISEMPTY) = True -> IF ("Routing Link Code" <> '') = True
    - OK := RtngLine.FINDFIRST (source line 456)
      - Upstream RtngLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF (NOT RtngLine.ISEMPTY) = True -> IF ("Routing Link Code" <> '') = False
    - OK := RtngLine.FINDFIRST (source line 456)
      - Upstream RtngLine.FINDFIRST has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OK
- Source: Codeunit5836.txt:462
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT RtngLine.ISEMPTY) = True -> IF ("Routing Link Code" <> '') = True -> IF (NOT OK) = True
    - OK := RtngLine.FINDFIRST (source line 459)
      - Upstream RtngLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF (NOT RtngLine.ISEMPTY) = True -> IF ("Routing Link Code" <> '') = False -> IF (NOT OK) = True
    - OK := RtngLine.FINDFIRST (source line 459)
      - Upstream RtngLine.FINDFIRST has no tracked assignment on this path
  - Incoming path 3: IF (NOT RtngLine.ISEMPTY) = True -> IF ("Routing Link Code" <> '') = True -> IF (NOT OK) = False
    - OK := RtngLine.FINDFIRST (source line 456)
      - Upstream RtngLine.FINDFIRST has no tracked assignment on this path
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000756.GetBOMUnitOfMeasure

IF condition: BOMHeaderNo = ''
- Source: Codeunit99000756.txt:40
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BOMHeaderNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VersionCode = ''
- Source: Codeunit99000756.txt:43
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BOMHeaderNo = '') = True
    - Unresolved incoming values: VersionCode
  - Incoming path 2: IF (BOMHeaderNo = '') = False
    - Unresolved incoming values: VersionCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 99000764.CertifiedRoutingVersionExists

IF condition: RtngHeaderNo = ''
- Source: Table99000764.txt:366
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RtngHeaderNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CheckRoutingLines.NeedsCalculation(RtngHeader,RtngVersionCode)
- Source: Table99000764.txt:372
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RtngHeaderNo = '') = True
    - RtngVersionCode := VersionMgt.GetRtngVersion(RtngHeaderNo,CalculationDate,TRUE) (source line 370)
      - Upstream RtngHeaderNo has no tracked assignment on this path
      - Upstream CalculationDate has no tracked assignment on this path
    - Unresolved incoming values: RtngHeader
  - Incoming path 2: IF (RtngHeaderNo = '') = False
    - RtngVersionCode := VersionMgt.GetRtngVersion(RtngHeaderNo,CalculationDate,TRUE) (source line 370)
      - Upstream RtngHeaderNo has no tracked assignment on this path
      - Upstream CalculationDate has no tracked assignment on this path
    - Unresolved incoming values: RtngHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.CalcRtngCostPerUnit

CASE condition: Type
- Source: Codeunit5812.txt:605
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.InsertInErrBuf

IF condition: NOT LogErrors
- Source: Codeunit5812.txt:632
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LogErrors
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsRtng
- Source: Codeunit5812.txt:635
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LogErrors) = True
    - Unresolved incoming values: IsRtng
  - Incoming path 2: IF (NOT LogErrors) = False
    - Unresolved incoming values: IsRtng
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RtngVersionErrBuf.INSERT
- Source: Codeunit5812.txt:638
- Table field references:
  - RtngVersionErrBuf.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LogErrors) = True -> IF (IsRtng) = True
    - Unresolved incoming values: RtngVersionErrBuf.INSERT
  - Incoming path 2: IF (NOT LogErrors) = False -> IF (IsRtng) = True
    - Unresolved incoming values: RtngVersionErrBuf.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdBOMVersionErrBuf.INSERT
- Source: Codeunit5812.txt:642
- Table field references:
  - ProdBOMVersionErrBuf.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LogErrors) = True -> IF (IsRtng) = False
    - Unresolved incoming values: ProdBOMVersionErrBuf.INSERT
  - Incoming path 2: IF (NOT LogErrors) = False -> IF (IsRtng) = False
    - Unresolved incoming values: ProdBOMVersionErrBuf.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5812.TestBOMVersionIsCertified

IF condition: BOMVersionCode = ''
- Source: Codeunit5812.txt:621
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BOMVersionCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdBOMHeader.Status <> ProdBOMHeader.Status::Certified
- Source: Codeunit5812.txt:622
- Table field references:
  - ProdBOMHeader -> Table 99000771 (Production BOM Header).Status [Field 45, Option]
- Option member: Status::Certified - resolved; allowed values: New, Certified, Under Development, Closed
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (BOMVersionCode = '') = True
    - Unresolved incoming values: ProdBOMHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LogErrors
- Source: Codeunit5812.txt:623
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (BOMVersionCode = '') = True -> IF (ProdBOMHeader.Status <> ProdBOMHeader.Status::Certified) = True
    - Unresolved incoming values: LogErrors
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5836.CalcCostTime

IF condition: ConcurrentCapacities = 0
- Source: Codeunit5836.txt:477
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ConcurrentCapacities
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: UnitCostCalculation
- Source: Codeunit5836.txt:480
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RtngLotSize = 0
- Source: Codeunit5836.txt:483
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ConcurrentCapacities = 0) = False -> CASE UnitCostCalculation IN (UnitCostCalculation::Time)
    - Unresolved incoming values: RtngLotSize
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CostInclSetup
- Source: Codeunit5836.txt:496
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ConcurrentCapacities = 0) = False -> CASE UnitCostCalculation IN (UnitCostCalculation::Time) -> IF (RtngLotSize = 0) = True
    - Unresolved incoming values: CostInclSetup
  - Incoming path 2: IF (ConcurrentCapacities = 0) = False -> CASE UnitCostCalculation IN (UnitCostCalculation::Time) -> IF (RtngLotSize = 0) = False
    - Unresolved incoming values: CostInclSetup
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000752.Calculate

IF condition: RtngLine.ISEMPTY
- Source: Codeunit99000752.txt:249
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RtngLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VersionCode <> ''
- Source: Codeunit99000752.txt:252
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RtngLine.ISEMPTY) = True
    - Unresolved incoming values: VersionCode
  - Incoming path 2: IF (RtngLine.ISEMPTY) = False
    - Unresolved incoming values: VersionCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RtngHeader.Type = RtngHeader.Type::Serial
- Source: Codeunit99000752.txt:257
- Table field references:
  - RtngHeader -> Table 99000763 (Routing Header).Type [Field 21, Option]
- Option member: Type::Serial - resolved; allowed values: Serial, Parallel
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RtngLine.ISEMPTY) = True -> IF (VersionCode <> '') = True
    - RtngHeader.Type := RtngVersion.Type (source line 254)
      - Upstream RtngVersion.Type has no tracked assignment on this path
  - Incoming path 2: IF (RtngLine.ISEMPTY) = False -> IF (VersionCode <> '') = True
    - RtngHeader.Type := RtngVersion.Type (source line 254)
      - Upstream RtngVersion.Type has no tracked assignment on this path
  - Incoming path 3: IF (RtngLine.ISEMPTY) = True -> IF (VersionCode <> '') = False
    - Unresolved incoming values: RtngHeader.Type
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RtngLine.FIND('-')
- Source: Codeunit99000752.txt:264
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RtngLine.ISEMPTY) = True -> IF (VersionCode <> '') = True -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True
  - Incoming path 2: IF (RtngLine.ISEMPTY) = False -> IF (VersionCode <> '') = True -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True
  - Incoming path 3: IF (RtngLine.ISEMPTY) = True -> IF (VersionCode <> '') = False -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RtngLine2.FIND('-')
- Source: Codeunit99000752.txt:272
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RtngLine.ISEMPTY) = True -> IF (VersionCode <> '') = True -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True
  - Incoming path 2: IF (RtngLine.ISEMPTY) = False -> IF (VersionCode <> '') = True -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True
  - Incoming path 3: IF (RtngLine.ISEMPTY) = True -> IF (VersionCode <> '') = False -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcScrapFactor < ScrapFactorThis
- Source: Codeunit99000752.txt:277
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RtngLine.ISEMPTY) = True -> IF (VersionCode <> '') = True -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True
    - Unresolved incoming values: CalcScrapFactor, ScrapFactorThis
  - Incoming path 2: IF (RtngLine.ISEMPTY) = False -> IF (VersionCode <> '') = True -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True
    - Unresolved incoming values: CalcScrapFactor, ScrapFactorThis
  - Incoming path 3: IF (RtngLine.ISEMPTY) = True -> IF (VersionCode <> '') = False -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True
    - Unresolved incoming values: CalcScrapFactor, ScrapFactorThis
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcScrapQty < ScrapQtyThis
- Source: Codeunit99000752.txt:279
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RtngLine.ISEMPTY) = True -> IF (VersionCode <> '') = True -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True -> IF (CalcScrapFactor < ScrapFactorThis) = True
    - ScrapQtyThis := ROUND(RtngLine2."Fixed Scrap Qty. (Accum.)",0.00001) (source line 276)
      - Upstream RtngLine2."Fixed Scrap Qty. (Accum.)" has no tracked assignment on this path
    - Unresolved incoming values: CalcScrapQty
  - Incoming path 2: IF (RtngLine.ISEMPTY) = False -> IF (VersionCode <> '') = True -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True -> IF (CalcScrapFactor < ScrapFactorThis) = True
    - ScrapQtyThis := ROUND(RtngLine2."Fixed Scrap Qty. (Accum.)",0.00001) (source line 276)
      - Upstream RtngLine2."Fixed Scrap Qty. (Accum.)" has no tracked assignment on this path
    - Unresolved incoming values: CalcScrapQty
  - Incoming path 3: IF (RtngLine.ISEMPTY) = True -> IF (VersionCode <> '') = False -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True -> IF (CalcScrapFactor < ScrapFactorThis) = True
    - ScrapQtyThis := ROUND(RtngLine2."Fixed Scrap Qty. (Accum.)",0.00001) (source line 276)
      - Upstream RtngLine2."Fixed Scrap Qty. (Accum.)" has no tracked assignment on this path
    - Unresolved incoming values: CalcScrapQty
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcScrapFactor <> 0
- Source: Codeunit99000752.txt:283
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VersionCode <> '') = True -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True -> IF (CalcScrapFactor < ScrapFactorThis) = True -> IF (CalcScrapQty < ScrapQtyThis) = True
    - CalcScrapFactor := ScrapFactorThis (source line 278)
      - Upstream ScrapFactorThis has no tracked assignment on this path
  - Incoming path 2: IF (VersionCode <> '') = True -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True -> IF (CalcScrapFactor < ScrapFactorThis) = True -> IF (CalcScrapQty < ScrapQtyThis) = True
    - CalcScrapFactor := ScrapFactorThis (source line 278)
      - Upstream ScrapFactorThis has no tracked assignment on this path
  - Incoming path 3: IF (VersionCode <> '') = False -> IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True -> IF (CalcScrapFactor < ScrapFactorThis) = True -> IF (CalcScrapQty < ScrapQtyThis) = True
    - CalcScrapFactor := ScrapFactorThis (source line 278)
      - Upstream ScrapFactorThis has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RtngLine."Scrap Factor %" <> 0
- Source: Codeunit99000752.txt:284
- Table field references:
  - RtngLine -> Table 99000764 (Routing Line).Scrap Factor % [Field 18, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True -> IF (CalcScrapFactor < ScrapFactorThis) = True -> IF (CalcScrapQty < ScrapQtyThis) = True -> IF (CalcScrapFactor <> 0) = True
    - Unresolved incoming values: RtngLine."Scrap Factor %"
  - Incoming path 2: IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True -> IF (CalcScrapFactor < ScrapFactorThis) = True -> IF (CalcScrapQty < ScrapQtyThis) = True -> IF (CalcScrapFactor <> 0) = True
    - Unresolved incoming values: RtngLine."Scrap Factor %"
  - Incoming path 3: IF (RtngHeader.Type = RtngHeader.Type::Serial) = True -> IF (RtngLine.FIND('-')) = True -> IF (RtngLine2.FIND('-')) = True -> IF (CalcScrapFactor < ScrapFactorThis) = True -> IF (CalcScrapQty < ScrapQtyThis) = True -> IF (CalcScrapFactor <> 0) = True
    - Unresolved incoming values: RtngLine."Scrap Factor %"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000756.GetBOMVersion

IF condition: OnlyCertified
- Source: Codeunit99000756.txt:25
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyCertified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ProdBOMVersion.FINDLAST
- Source: Codeunit99000756.txt:29
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyCertified) = True
    - Unresolved incoming values: ProdBOMVersion.FINDLAST
  - Incoming path 2: IF (OnlyCertified) = False
    - Unresolved incoming values: ProdBOMVersion.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000756.GetRtngVersion

IF condition: OnlyCertified
- Source: Codeunit99000756.txt:59
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyCertified
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RtngVersion.FINDLAST
- Source: Codeunit99000756.txt:64
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OnlyCertified) = True
    - Unresolved incoming values: RtngVersion.FINDLAST
  - Incoming path 2: IF (OnlyCertified) = False
    - Unresolved incoming values: RtngVersion.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 337 — Reservation Entry | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETE | 1 | 1 |
| Table 50017 — P2B Item | DELETE | 2 | 1 |
| Table 27 — Item | DELETEALL | 1 | 0 |
| Table 279 — Extended Text Header | DELETEALL | 1 | 0 |
| Table 30 — Item Translation | DELETEALL | 1 | 0 |
| Table 459 — Sales Prepayment % | DELETEALL | 1 | 0 |
| Table 460 — Purchase Prepayment % | DELETEALL | 1 | 0 |
| Table 5401 — Item Variant | DELETEALL | 1 | 0 |
| Table 5404 — Item Unit of Measure | DELETEALL | 1 | 0 |
| Table 5700 — Stockkeeping Unit | DELETEALL | 1 | 0 |
| Table 5715 — Item Substitution | DELETEALL | 2 | 0 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5945 — Troubleshooting Setup | DELETEALL | 1 | 0 |
| Table 7002 — Sales Price | DELETEALL | 1 | 0 |
| Table 7004 — Sales Line Discount | DELETEALL | 1 | 0 |
| Table 7012 — Purchase Price | DELETEALL | 1 | 0 |
| Table 7014 — Purchase Line Discount | DELETEALL | 1 | 0 |
| Table 7134 — Item Budget Entry | DELETEALL | 1 | 0 |
| Table 7154 — Item Analysis View Entry | DELETEALL | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7704 — Item Identifier | DELETEALL | 1 | 0 |
| Table 871 — Social Listening Search Topic | DELETEALL | 1 | 0 |
| Table 90 — BOM Component | DELETEALL | 1 | 0 |
| Table 97 — Comment Line | DELETEALL | 1 | 0 |
| Table 99 — Item Vendor | DELETEALL | 1 | 0 |
| Table 99000775 — Routing Comment Line | DELETEALL | 1 | 0 |
| Table 99000802 — Routing Tool | DELETEALL | 1 | 0 |
| Table 99000803 — Routing Personnel | DELETEALL | 1 | 0 |
| Table 99000805 — Routing Quality Measure | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 1 | 0 |
| Table 99000850 — Planning Assignment | DELETEALL | 1 | 0 |
| Table 27 — Item | INSERT | 1 | 0 |
| Table 352 — Default Dimension | INSERT | 3 | 1 |
| Table 50017 — P2B Item | INSERT | 2 | 1 |
| Table 5404 — Item Unit of Measure | INSERT | 1 | 0 |
| Table 99000775 — Routing Comment Line | INSERT | 1 | 0 |
| Table 99000779 — Production BOM Version | INSERT | 1 | 0 |
| Table 99000786 — Routing Version | INSERT | 1 | 0 |
| Table 99000802 — Routing Tool | INSERT | 1 | 0 |
| Table 99000803 — Routing Personnel | INSERT | 1 | 0 |
| Table 99000805 — Routing Quality Measure | INSERT | 1 | 0 |
| Table 27 — Item | MODIFY | 2 | 0 |
| Table 337 — Reservation Entry | MODIFY | 1 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 1 |
| Table 50017 — P2B Item | MODIFY | 1 | 1 |
| Table 5718 — Nonstock Item | MODIFY | 1 | 0 |
| Table 5940 — Service Item | MODIFY | 1 | 0 |
| Table 99000764 — Routing Line | MODIFY | 8 | 0 |
| Table 5941 — Service Item Component | MODIFYALL | 1 | 0 |
| Table 99000764 — Routing Line | MODIFYALL | 4 | 0 |
| Table 1003 — Job Planning Line | READ | 4 | 0 |
| Table 156 — Resource | READ | 3 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 246 — Requisition Line | READ | 4 | 0 |
| Table 27 — Item | READ | 27 | 0 |
| Table 279 — Extended Text Header | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 3 | 0 |
| Table 32 — Item Ledger Entry | READ | 32 | 0 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 336 — Tracking Specification | READ | 2 | 0 |
| Table 337 — Reservation Entry | READ | 8 | 0 |
| Table 348 — Dimension | READ | 3 | 1 |
| Table 352 — Default Dimension | READ | 4 | 1 |
| Table 37 — Sales Line | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 9 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 459 — Sales Prepayment % | READ | 1 | 0 |
| Table 460 — Purchase Prepayment % | READ | 1 | 0 |
| Table 50017 — P2B Item | READ | 3 | 1 |
| Table 50076 — Brand | READ | 1 | 1 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 4 | 0 |
| Table 5406 — Prod. Order Line | READ | 4 | 0 |
| Table 5407 — Prod. Order Component | READ | 10 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 10 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 9 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 3 | 0 |
| Table 5715 — Item Substitution | READ | 4 | 0 |
| Table 5717 — Item Cross Reference | READ | 1 | 0 |
| Table 5718 — Nonstock Item | READ | 3 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 3 | 0 |
| Table 5802 — Value Entry | READ | 19 | 0 |
| Table 5841 — Standard Cost Worksheet | READ | 7 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 1 | 0 |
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
| Table 98 — General Ledger Setup | READ | 8 | 1 |
| Table 99 — Item Vendor | READ | 6 | 0 |
| Table 99000754 — Work Center | READ | 10 | 0 |
| Table 99000758 — Machine Center | READ | 3 | 0 |
| Table 99000763 — Routing Header | READ | 3 | 0 |
| Table 99000764 — Routing Line | READ | 107 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 2 | 0 |
| Table 99000771 — Production BOM Header | READ | 4 | 0 |
| Table 99000772 — Production BOM Line | READ | 7 | 0 |
| Table 99000775 — Routing Comment Line | READ | 3 | 0 |
| Table 99000778 — Standard Task | READ | 1 | 0 |
| Table 99000779 — Production BOM Version | READ | 7 | 0 |
| Table 99000781 — Standard Task Tool | READ | 3 | 0 |
| Table 99000782 — Standard Task Personnel | READ | 3 | 0 |
| Table 99000783 — Standard Task Description | READ | 3 | 0 |
| Table 99000784 — Standard Task Quality Measure | READ | 3 | 0 |
| Table 99000786 — Routing Version | READ | 8 | 0 |
| Table 99000802 — Routing Tool | READ | 3 | 0 |
| Table 99000803 — Routing Personnel | READ | 3 | 0 |
| Table 99000805 — Routing Quality Measure | READ | 3 | 0 |
| Table 99000829 — Planning Component | READ | 3 | 0 |
| Table 99000849 — Action Message Entry | READ | 2 | 0 |
| Table 99000850 — Planning Assignment | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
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
| Table 99000754 — Work Center | RELATION | 2 | 0 |
| Table 99000756 — Work Center Group | RELATION | 1 | 0 |
| Table 99000758 — Machine Center | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 2 | 0 |
| Table 99000771 — Production BOM Header | RELATION | 1 | 0 |
| Table 99000777 — Routing Link | RELATION | 1 | 0 |
| Table 99000778 — Standard Task | RELATION | 1 | 0 |
| Table 99000780 — Capacity Unit of Measure | RELATION | 4 | 0 |
| Table 99000786 — Routing Version | RELATION | 1 | 0 |
| Table 99000851 — Production Forecast Name | RELATION | 1 | 0 |
| Table 27 — Item | VALIDATE | 2 | 0 |
| Table 5404 — Item Unit of Measure | VALIDATE | 2 | 0 |
| Table 5940 — Service Item | VALIDATE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 1 | 0 |
| Table 156 — Resource | VAR | 4 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 27 — Item | VAR | 41 | 0 |
| Table 279 — Extended Text Header | VAR | 1 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 3 | 0 |
| Table 32 — Item Ledger Entry | VAR | 17 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 1 | 0 |
| Table 337 — Reservation Entry | VAR | 2 | 0 |
| Table 348 — Dimension | VAR | 1 | 1 |
| Table 352 — Default Dimension | VAR | 3 | 1 |
| Table 37 — Sales Line | VAR | 4 | 0 |
| Table 39 — Purchase Line | VAR | 2 | 0 |
| Table 4 — Currency | VAR | 2 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 460 — Purchase Prepayment % | VAR | 1 | 0 |
| Table 50017 — P2B Item | VAR | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 50076 — Brand | VAR | 1 | 1 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 3 | 0 |
| Table 5405 — Production Order | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 10 | 0 |
| Table 5407 — Prod. Order Component | VAR | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 5 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 4 | 0 |
| Table 5715 — Item Substitution | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 1 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 20 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 5 | 0 |
| Table 5841 — Standard Cost Worksheet | VAR | 5 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5945 — Troubleshooting Setup | VAR | 1 | 0 |
| Table 5956 — Resource Skill | VAR | 1 | 0 |
| Table 5964 — Service Contract Line | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 3 | 0 |
| Table 6661 — Return Receipt Line | VAR | 2 | 0 |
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
| Table 98 — General Ledger Setup | VAR | 5 | 0 |
| Table 99 — Item Vendor | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 10 | 0 |
| Table 99000758 — Machine Center | VAR | 5 | 0 |
| Table 99000763 — Routing Header | VAR | 11 | 0 |
| Table 99000764 — Routing Line | VAR | 19 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 2 | 0 |
| Table 99000771 — Production BOM Header | VAR | 5 | 0 |
| Table 99000772 — Production BOM Line | VAR | 5 | 0 |
| Table 99000775 — Routing Comment Line | VAR | 1 | 0 |
| Table 99000778 — Standard Task | VAR | 1 | 0 |
| Table 99000779 — Production BOM Version | VAR | 3 | 0 |
| Table 99000781 — Standard Task Tool | VAR | 1 | 0 |
| Table 99000782 — Standard Task Personnel | VAR | 1 | 0 |
| Table 99000783 — Standard Task Description | VAR | 1 | 0 |
| Table 99000784 — Standard Task Quality Measure | VAR | 1 | 0 |
| Table 99000786 — Routing Version | VAR | 4 | 0 |
| Table 99000802 — Routing Tool | VAR | 1 | 0 |
| Table 99000803 — Routing Personnel | VAR | 1 | 0 |
| Table 99000805 — Routing Quality Measure | VAR | 1 | 0 |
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
| Table 99000764 — Routing Line | WRITE | 12 | 0 |
| Table 99000775 — Routing Comment Line | WRITE | 2 | 0 |
| Table 99000779 — Production BOM Version | WRITE | 1 | 0 |
| Table 99000786 — Routing Version | WRITE | 1 | 0 |
| Table 99000802 — Routing Tool | WRITE | 2 | 0 |
| Table 99000803 — Routing Personnel | WRITE | 2 | 0 |
| Table 99000805 — Routing Quality Measure | WRITE | 2 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 1 | 0 |
| Table 99000850 — Planning Assignment | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5812.AnalyzeAssemblyList | STANDARD_UNCHANGED | Table 27.IsAssemblyItem | MODIFIED_STANDARD |
| Codeunit 5812.AnalyzeAssemblyList | STANDARD_UNCHANGED | Table 27.IsMfgItem | MODIFIED_STANDARD |
| Codeunit 5812.CalcAssemblyItem | STANDARD_UNCHANGED | Table 27.IsAssemblyItem | MODIFIED_STANDARD |
| Codeunit 5812.CalcAssemblyItem | STANDARD_UNCHANGED | Table 27.IsMfgItem | MODIFIED_STANDARD |
| Codeunit 5812.CalcItem | STANDARD_UNCHANGED | Table 27.IsMfgItem | MODIFIED_STANDARD |
| Codeunit 5812.CalcMfgItem | STANDARD_UNCHANGED | Codeunit 5836.CalcOvhdCost | MODIFIED_STANDARD |
| Codeunit 5812.CalcMfgItem | STANDARD_UNCHANGED | Codeunit 5836.CalcQtyAdjdForBOMScrap | MODIFIED_STANDARD |
| Codeunit 5812.CalcProdBOMCost | STANDARD_UNCHANGED | Codeunit 5836.CalcCompItemQtyBase | MODIFIED_STANDARD |
| Codeunit 5812.CalcRtngLineCost | STANDARD_UNCHANGED | Codeunit 5836.CalcCostTime | MODIFIED_STANDARD |
| Codeunit 5812.CalcRtngLineCost | STANDARD_UNCHANGED | Codeunit 5836.CalcOvhdCost | MODIFIED_STANDARD |
| Codeunit 5812.DoCalcAssemblyItemPrice | STANDARD_UNCHANGED | Table 27.IsAssemblyItem | MODIFIED_STANDARD |
| Codeunit 5812.GetItem | STANDARD_UNCHANGED | Table 27.IsAssemblyItem | MODIFIED_STANDARD |
| Codeunit 5812.GetItem | STANDARD_UNCHANGED | Table 27.IsMfgItem | MODIFIED_STANDARD |
| Codeunit 5812.GetResCost | STANDARD_UNCHANGED | Codeunit 5836.CalcDirUnitCost | MODIFIED_STANDARD |
| Codeunit 5812.PrepareAssemblyCalculation | STANDARD_UNCHANGED | Table 27.IsAssemblyItem | MODIFIED_STANDARD |
| Codeunit 5836.CalcCompItemQtyBase | MODIFIED_STANDARD | Codeunit 99000756.GetRtngVersion | STANDARD_UNCHANGED |

These are dependency-graph CALL edges crossing object-origin classifications, not proof that the call executed.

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

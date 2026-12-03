# NAV Business Process: Page 30

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 30`
- Maximum call depth: `2`
- Procedures discovered: `48`
- CALL edges: `53`
- Procedures with condition analysis: `48`
- Table metadata loaded: `118`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 48 |
| Call edges | 53 |
| Tables referenced | 151 |
| Unresolved call targets | 4 |
| Table usage READ | 928 |
| Table usage REF | 121 |
| Table usage RELATION | 55 |
| Table usage SOURCE | 8 |
| Table usage VAR | 545 |
| Table usage WRITE | 100 |
| Source effect confirmation | 1 |
| Source effect error | 7 |
| Source effect exit | 26 |
| Source effect message | 1 |
| Source effect object_run | 1 |
| Source effect record_filter | 47 |
| Source effect record_lookup | 22 |
| Source effect record_validation | 4 |
| Source effect record_write | 10 |

## 3. Procedure call paths

### Page 30.EnableCostingControls

- Depth: 0
- Call path: Page 30.EnableCostingControls
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 30.EnablePlanningControls

- Depth: 0
- Call path: Page 30.EnablePlanningControls
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 30.EnableShowShowEnforcePositivInventory

- Depth: 0
- Call path: Page 30.EnableShowShowEnforcePositivInventory
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 313 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3058443` — `InventorySetup.GET;`

---

### Page 30.EnableShowStockOutWarning

- Depth: 0
- Call path: Page 30.EnableShowStockOutWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3058434` — `SalesSetup.GET;`

---

### Page 30.GetCategoryPODOrdered

- Depth: 0
- Call path: Page 30.GetCategoryPODOrdered
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50011 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3058509` — `CategoryPOD.FIND('-');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3058513` — `CategoryPODTemp.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3058515` — `LCategoryPOD.RESET;`

---

### Page 30.InsertLevelPOD

- Depth: 0
- Call path: Page 30.InsertLevelPOD
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50011 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3058524` — `LCategoryPOD.SETCURRENTKEY(Category);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3058525` — `LCategoryPOD.SETRANGE("Parent Category",ParentID);`
- **record_write** — IF (CategoryPODTemp.GET(LCategoryPOD."ID Category")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3058533` — `CategoryPODTemp.MODIFY;`

---

### Page 30.SetSocialListeningFactboxVisibility

- Depth: 0
- Call path: Page 30.SetSocialListeningFactboxVisibility
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 353.ByBOM

- Depth: 1
- Call path: Page 30 → Codeunit 353.ByBOM
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791099` — `EXIT(AvailabilityType::BOM);`

---

### Codeunit 353.ByEvent

- Depth: 1
- Call path: Page 30 → Codeunit 353.ByEvent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791079` — `EXIT(AvailabilityType::"Event");`

---

### Codeunit 353.ShowItemAvailFromItem

- Depth: 1
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5803.DrillDownAvgCostAdjmtPoint

- Depth: 1
- Call path: Page 30 → Codeunit 5803.DrillDownAvgCostAdjmtPoint
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5804.CalculateAverageCost

- Depth: 1
- Call path: Page 30 → Codeunit 5804.CalculateAverageCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (AverageQty <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894302` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894304` — `EXIT(TRUE);`

---

### Codeunit 5812.CalcAssemblyItemPrice

- Depth: 1
- Call path: Page 30 → Codeunit 5812.CalcAssemblyItemPrice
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
- Call path: Page 30 → Codeunit 5812.CalcItem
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

### Codeunit 6500.CallItemTrackingEntryForm

- Depth: 1
- Call path: Page 30 → Codeunit 6500.CallItemTrackingEntryForm
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 32 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923676` — `ItemLedgEntry.SETCURRENTKEY("Source Type","Source No.","Item No.","Variant Code");`
- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923677` — `ItemLedgEntry.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923678` — `ItemLedgEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceNo <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923680` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code");`
- **record_filter** — IF (LocationCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923683` — `ItemLedgEntry.SETRANGE("Location Code",LocationCode);`
- **record_lookup** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923686` — `Item.GET(ItemNo);`
- **record_validation** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923687` — `Item.TESTFIELD("Item Tracking Code");`
- **record_filter** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923688` — `ItemLedgEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — IF (SourceType = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923691` — `ItemLedgEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923693` — `ItemLedgEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923695` — `ItemLedgEntry.SETRANGE("Lot No.",LotNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923701` — `TempItemLedgEntry.INSERT;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923705` — `PAGE.RUNMODAL(PAGE::"Item Tracking Entries",TempItemLedgEntry);`

---

### Codeunit 7380.UpdateItemPhysInvtCount

- Depth: 1
- Call path: Page 30 → Codeunit 7380.UpdateItemPhysInvtCount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (NOT HideValidationDialog) THEN → IF (NOT CONFIRM(Text001,FALSE,TABLECAPTION)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961113` — `ERROR(Text002);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961118` — `PhysInvtCount.TESTFIELD("Count Frequency per Year");`

---

### Codeunit 8612.UpdateFromTemplateSelection

- Depth: 1
- Call path: Page 30 → Codeunit 8612.UpdateFromTemplateSelection
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 8618 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2966664` — `ConfigTemplateHeader.SETRANGE("Table ID",RecRef.NUMBER);`

---

### Codeunit 871.GetItemFactboxVisibility

- Depth: 1
- Call path: Page 30.SetSocialListeningFactboxVisibility → Codeunit 871.GetItemFactboxVisibility
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000855.SetUpPlanningControls

- Depth: 1
- Call path: Page 30.EnablePlanningControls → Codeunit 99000855.SetUpPlanningControls
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5827.SetItem

- Depth: 1
- Call path: Page 30 → Page 5827.SetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3269873` — `Item.GET(NewItem."No.");`

---

### Page 5870.InitItem

- Depth: 1
- Call path: Page 30 → Page 5870.InitItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5872.InitItem

- Depth: 1
- Call path: Page 30 → Page 5872.InitItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6023.Initialize

- Depth: 1
- Call path: Page 30 → Page 6023.Initialize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 99000811.SetItem

- Depth: 1
- Call path: Page 30 → Page 99000811.SetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5943.ShowForItem

- Depth: 1
- Call path: Page 30 → Table 5943.ShowForItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5945 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174551` — `TblshtgSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174552` — `TblshtgSetup.SETRANGE(Type,TblshtgSetup.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174553` — `TblshtgSetup.SETRANGE("No.",Item."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174554` — `TblshtFound := TblshtgSetup.FINDFIRST;`
- **record_filter** — IF (NOT TblshtFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174556` — `TblshtgSetup.SETRANGE(Type,TblshtgSetup.Type::"Service Item Group");`
- **record_filter** — IF (NOT TblshtFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174557` — `TblshtgSetup.SETRANGE("No.",Item."Service Item Group");`
- **record_lookup** — IF (NOT TblshtFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174558` — `TblshtFound := TblshtgSetup.FINDFIRST;`
- **message** — IF (TblshtFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174563` — `MESSAGE(Text001,TblshtgSetup.TABLECAPTION,Item.TABLECAPTION,Item."No.");`

---

### Codeunit 353.ShowItemAvailByBOMLevel

- Depth: 2
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByBOMLevel
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791035` — `Item.SETRANGE("Date Filter");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791038` — `EXIT(ShowBOMLevelAbleToMake(FieldCaption,OldDate,NewDate));`

---

### Codeunit 353.ShowItemAvailByDate

- Depth: 2
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791002` — `Item.SETRANGE("Date Filter");`
- **exit** — IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) THEN → IF (OldDate <> NewDate) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791011` — `EXIT(TRUE);`

---

### Codeunit 353.ShowItemAvailByEvent

- Depth: 2
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByEvent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) THEN → IF ((NewDate <> 0D) AND (NewDate <> OldDate)) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790977` — `EXIT(TRUE);`

---

### Codeunit 353.ShowItemAvailByLoc

- Depth: 2
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByLoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790985` — `Item.SETRANGE("Location Filter");`
- **exit** — IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) THEN → IF (OldLocationCode <> NewLocationCode) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldLocationCode,NewLocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2790994` — `EXIT(TRUE);`

---

### Codeunit 353.ShowItemAvailVariant

- Depth: 2
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailVariant
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791019` — `Item.SETRANGE("Variant Filter");`
- **exit** — IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) THEN → IF (OldVariant <> NewVariant) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldVariant,NewVariant)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2791028` — `EXIT(TRUE);`

---

### Codeunit 5804.CalculateCostAmt

- Depth: 2
- Call path: Page 30 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateCostAmt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Actual) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894338` — `EXIT("Cost Amount (Actual)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894341` — `EXIT("Cost Amount (Expected)");`

---

### Codeunit 5804.CalculateCostAmtACY

- Depth: 2
- Call path: Page 30 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateCostAmtACY
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Actual) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894353` — `EXIT("Cost Amount (Actual) (ACY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894356` — `EXIT("Cost Amount (Expected) (ACY)");`

---

### Codeunit 5804.CalculateQuantity

- Depth: 2
- Call path: Page 30 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894326` — `EXIT("Item Ledger Entry Quantity");`

---

### Codeunit 5804.ExcludeOpenOutbndCosts

- Depth: 2
- Call path: Page 30 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.ExcludeOpenOutbndCosts
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894365-2894366` — `WITH OpenValueEntry DO BEGIN
        OpenItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894367` — `OpenItemLedgEntry.SETRANGE("Item No.",Item."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894368` — `OpenItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894369` — `OpenItemLedgEntry.SETRANGE(Positive,FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894370` — `OpenItemLedgEntry.SETFILTER("Location Code",Item.GETFILTER("Location Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894371` — `OpenItemLedgEntry.SETFILTER("Variant Code",Item.GETFILTER("Variant Filter"));`

---

### Codeunit 5804.GetGLSetup

- Depth: 2
- Call path: Page 30 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.GetGLSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT GLSetupRead) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2894417` — `GLSetup.GET;`

---

### Codeunit 5804.UpdateStdCostShares

- Depth: 2
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5804.UpdateStdCostShares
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcAssemblyItem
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem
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
- Call path: Page 30 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.DoCalcAssemblyItemPrice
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
- Call path: Page 30 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.PrepareAssemblyCalculation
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
- Call path: Page 30 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.SetProperties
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

### Codeunit 7380.CalcPeriod

- Depth: 2
- Call path: Page 30 → Codeunit 7380.UpdateItemPhysInvtCount → Codeunit 7380.CalcPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2960985` — `Calendar.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2960986` — `Calendar.SETRANGE("Period Type",Calendar."Period Type"::Year);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2960987` — `Calendar.SETRANGE("Period No.",i);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2960988` — `Calendar.FIND('-');`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 → IF (StartDate > LastCountDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2960997` — `Calendar.RESET;`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 → IF (StartDate > LastCountDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2960998` — `Calendar.SETRANGE("Period Type",Calendar."Period Type"::Year);`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 → IF (StartDate > LastCountDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2960999` — `Calendar.SETRANGE("Period No.",i);`
- **record_lookup** — CASE (CountFrequency) = 1,2,3,4,6,12 → IF (StartDate > LastCountDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961000` — `Calendar.FIND('-');`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961003` — `Calendar.RESET;`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961004` — `Calendar.SETRANGE("Period Type",Calendar."Period Type"::Month);`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961005` — `Calendar.SETFILTER("Period Start",'>= %1',StartDate);`
- **record_lookup** — CASE (CountFrequency) = 1,2,3,4,6,12 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961006` — `Calendar.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961025` — `Calendar.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961026` — `Calendar.SETRANGE("Period Type",Calendar."Period Type"::Date);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961027` — `Calendar.SETRANGE("Period Start",StartDate,YearEndDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961028` — `Calendar.SETRANGE("Period No.");`
- **record_filter** — IF (NextCountingStartDate <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961031` — `Calendar.RESET;`
- **record_filter** — IF (NextCountingStartDate <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961032` — `Calendar.SETRANGE("Period Start",NextCountingStartDate,NextCountingEndDate);`

---

### Codeunit 7380.GetPhysInvtCount

- Depth: 2
- Call path: Page 30 → Codeunit 7380.UpdateItemPhysInvtCount → Codeunit 7380.GetPhysInvtCount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7381 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (PhysInvtCount.Code <> PhysInvtCountCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2961052` — `PhysInvtCount.GET(PhysInvtCountCode);`

---

### Codeunit 8612.UpdateRecord

- Depth: 2
- Call path: Page 30 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (TestKeyFields(RecRef)) ELSE → IF (TestKeyFields(RecRef)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2966678` — `ERROR(STRSUBSTNO(Text001,RecRef.NUMBER,RecRef.CAPTION));`

---

### Codeunit 99000855.AssignToArray

- Depth: 2
- Call path: Page 30.EnablePlanningControls → Codeunit 99000855.SetUpPlanningControls → Codeunit 99000855.AssignToArray
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5847.SetItem

- Depth: 2
- Call path: Page 30 → Codeunit 5803.DrillDownAvgCostAdjmtPoint → Page 5847.SetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 27.IsMfgItem

- Depth: 2
- Call path: Page 30 → Codeunit 5812.CalcItem → Table 27.IsMfgItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:9185` — `EXIT("Replenishment System" = "Replenishment System"::"Prod. Order");`

---

### Table 5943.RunTroubleshooting

- Depth: 2
- Call path: Page 30 → Table 5943.ShowForItem → Table 5943.RunTroubleshooting
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5943 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174577` — `TblshtgHeader.GET(TblshtgSetup."Troubleshooting No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:174586` — `TblshtgHeader2.RESET;`

---

## 4. Condition-to-data lineage

### Page 30.InsertLevelPOD

IF condition: LCategoryPOD.FIND('-')
- Source: AllObjects.txt:3058526
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CategoryPODTemp.GET(LCategoryPOD."ID Category")
- Source: AllObjects.txt:3058529
- Table field references:
  - LCategoryPOD -> Table 50011 (Category POD).ID Category [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LCategoryPOD.FIND('-')) = True
    - Unresolved incoming values: LCategoryPOD."ID Category"
  - Incoming path 2: IF (LCategoryPOD.FIND('-')) = False
    - Unresolved incoming values: LCategoryPOD."ID Category"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailFromItem

CASE condition: AvailabilityType
- Source: AllObjects.txt:2790507
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateAverageCost

IF condition: CalledFromAdjustment
- Source: AllObjects.txt:2894284
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <> 0
- Source: AllObjects.txt:2894288
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 2894286)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 2894286
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 2894286)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 2894286
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageCost < 0
- Source: AllObjects.txt:2894290
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 2894289)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 2894289
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 2894289)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 2894289
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)
- Source: AllObjects.txt:2894295
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 2894293)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 2894293
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 2894293)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 2894293
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = False
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 2894293)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 2894293
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <= 0
- Source: AllObjects.txt:2894301
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - Incoming path 3: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = False -> IF ((GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)) = True
    - Unresolved incoming values: AverageQty
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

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

### Codeunit 6500.CallItemTrackingEntryForm

IF condition: SourceNo <> ''
- Source: AllObjects.txt:2923675
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> ''
- Source: AllObjects.txt:2923682
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True
    - Unresolved incoming values: LocationCode
  - Incoming path 2: IF (SourceNo <> '') = False
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: AllObjects.txt:2923685
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True
    - Unresolved incoming values: ItemNo
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True
    - Unresolved incoming values: ItemNo
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False
    - Unresolved incoming values: ItemNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = 0
- Source: AllObjects.txt:2923690
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: SourceType
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: SourceType
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True
    - Unresolved incoming values: SourceType
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2923692
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True
    - Unresolved incoming values: SerialNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: AllObjects.txt:2923694
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDSET
- Source: AllObjects.txt:2923697
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 2: IF (SourceNo <> '') = False -> IF (LocationCode <> '') = True -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 3: IF (SourceNo <> '') = True -> IF (LocationCode <> '') = False -> IF (ItemNo <> '') = True -> IF (SourceType = 0) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7380.UpdateItemPhysInvtCount

IF condition: NOT HideValidationDialog
- Source: AllObjects.txt:2961111
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideValidationDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text001,FALSE,TABLECAPTION)
- Source: AllObjects.txt:2961112
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideValidationDialog) = True
    - Unresolved incoming values: Text001, TABLECAPTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.UpdateFromTemplateSelection

IF condition: PAGE.RUNMODAL(PAGE::"Config. Template List",ConfigTemplateHeader,ConfigTemplateHeader.Code) = ACTION::LookupOK
- Source: AllObjects.txt:2966665
- Table field references:
  - ConfigTemplateHeader -> Table 8618 (Config. Template Header).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PAGE, ConfigTemplateHeader, ConfigTemplateHeader.Code, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.SetUpPlanningControls

CASE condition: ReorderingPolicy
- Source: AllObjects.txt:3018613
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5943.ShowForItem

IF condition: NOT TblshtFound
- Source: AllObjects.txt:174555
- Assignment provenance: path_specific; symbolic only, not evaluated
    - TblshtFound := TblshtgSetup.FINDFIRST (source line 174554)
      - Upstream TblshtgSetup.FINDFIRST has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TblshtFound
- Source: AllObjects.txt:174560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TblshtFound) = True
    - TblshtFound := TblshtgSetup.FINDFIRST (source line 174558)
      - Upstream TblshtgSetup.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF (NOT TblshtFound) = False
    - TblshtFound := TblshtgSetup.FINDFIRST (source line 174554)
      - Upstream TblshtgSetup.FINDFIRST has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByDate

IF condition: FieldCaption <> ''
- Source: AllObjects.txt:2791003
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:2791007
- Table field references:
  - ItemAvailByPeriods.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByPeriods.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByPeriods.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldDate <> NewDate
- Source: AllObjects.txt:2791009
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 2791008)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 2791008)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)
- Source: AllObjects.txt:2791010
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 2791008)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 2791008)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByEvent

IF condition: FieldCaption <> ''
- Source: AllObjects.txt:2790965
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeForecast
- Source: AllObjects.txt:2790968
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: IncludeForecast
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: IncludeForecast
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ForecastName <> ''
- Source: AllObjects.txt:2790970
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True
    - Unresolved incoming values: ForecastName
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True
    - Unresolved incoming values: ForecastName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByEvent.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:2790973
- Table field references:
  - ItemAvailByEvent.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True
    - Unresolved incoming values: ItemAvailByEvent.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True
    - Unresolved incoming values: ItemAvailByEvent.RUNMODAL, ACTION
  - Incoming path 3: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = False
    - Unresolved incoming values: ItemAvailByEvent.RUNMODAL, ACTION
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NewDate <> 0D) AND (NewDate <> OldDate)
- Source: AllObjects.txt:2790975
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 3: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = False -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)
- Source: AllObjects.txt:2790976
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 3: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = False -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 2790974)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByLoc

IF condition: FieldCaption <> ''
- Source: AllObjects.txt:2790986
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByLoc.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:2790990
- Table field references:
  - ItemAvailByLoc.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByLoc.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByLoc.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldLocationCode <> NewLocationCode
- Source: AllObjects.txt:2790992
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 2790991)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: OldLocationCode
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 2790991)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: OldLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldLocationCode,NewLocationCode)
- Source: AllObjects.txt:2790993
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True -> IF (OldLocationCode <> NewLocationCode) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 2790991)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldLocationCode
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True -> IF (OldLocationCode <> NewLocationCode) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 2790991)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailVariant

IF condition: FieldCaption <> ''
- Source: AllObjects.txt:2791020
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByVariant.RUNMODAL = ACTION::LookupOK
- Source: AllObjects.txt:2791024
- Table field references:
  - ItemAvailByVariant.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByVariant.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByVariant.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldVariant <> NewVariant
- Source: AllObjects.txt:2791026
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 2791025)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: OldVariant
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 2791025)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: OldVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldVariant,NewVariant)
- Source: AllObjects.txt:2791027
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True -> IF (OldVariant <> NewVariant) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 2791025)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldVariant
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True -> IF (OldVariant <> NewVariant) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 2791025)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmt

IF condition: Actual
- Source: AllObjects.txt:2894336
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmtACY

IF condition: Actual
- Source: AllObjects.txt:2894351
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.ExcludeOpenOutbndCosts

IF condition: OpenItemLedgEntry.FIND('-')
- Source: AllObjects.txt:2894373
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:2894376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OpenItemLedgEntry.FIND('-')) = True
  - Incoming path 2: IF (OpenItemLedgEntry.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.GetGLSetup

IF condition: NOT GLSetupRead
- Source: AllObjects.txt:2894416
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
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

### Codeunit 7380.CalcPeriod

IF condition: LastDate = 0D
- Source: AllObjects.txt:2960979
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CountFrequency
- Source: AllObjects.txt:2960992
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StartDate > LastCountDate
- Source: AllObjects.txt:2960995
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LastDate = 0D) = False -> CASE CountFrequency IN (1,2,3,4,6,12)
    - Unresolved incoming values: StartDate, LastCountDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextCountingStartDate <> 0D
- Source: AllObjects.txt:2961030
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = True
    - NextCountingStartDate := StartDate (source line 2961020)
      - Upstream StartDate has no tracked assignment on this path
  - Incoming path 2: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = False
    - NextCountingStartDate := StartDate (source line 2961020)
      - Upstream StartDate has no tracked assignment on this path
  - Incoming path 3: IF (LastDate = 0D) = True -> CASE CountFrequency unmatched
    - NextCountingStartDate := StartDate (source line 2961020)
      - Upstream StartDate has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastCountDate < OldStartDate
- Source: AllObjects.txt:2961035
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = True -> IF (NextCountingStartDate <> 0D) = True
    - OldStartDate := CALCDATE('<-1D>',Calendar.GETRANGEMIN("Period Start")) (source line 2961034)
    - Unresolved incoming values: LastCountDate
  - Incoming path 2: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = False -> IF (NextCountingStartDate <> 0D) = True
    - OldStartDate := CALCDATE('<-1D>',Calendar.GETRANGEMIN("Period Start")) (source line 2961034)
    - Unresolved incoming values: LastCountDate
  - Incoming path 3: IF (LastDate = 0D) = True -> CASE CountFrequency unmatched -> IF (NextCountingStartDate <> 0D) = True
    - OldStartDate := CALCDATE('<-1D>',Calendar.GETRANGEMIN("Period Start")) (source line 2961034)
    - Unresolved incoming values: LastCountDate
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateCountingPeriod
- Source: AllObjects.txt:2961039
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = True -> IF (NextCountingStartDate <> 0D) = True -> IF (LastCountDate < OldStartDate) = True
    - Unresolved incoming values: UpdateCountingPeriod
  - Incoming path 2: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = False -> IF (NextCountingStartDate <> 0D) = True -> IF (LastCountDate < OldStartDate) = True
    - Unresolved incoming values: UpdateCountingPeriod
  - Incoming path 3: IF (LastDate = 0D) = True -> CASE CountFrequency unmatched -> IF (NextCountingStartDate <> 0D) = True -> IF (LastCountDate < OldStartDate) = True
    - Unresolved incoming values: UpdateCountingPeriod
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastDate = 0D
- Source: AllObjects.txt:2961040
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = True -> IF (NextCountingStartDate <> 0D) = True -> IF (LastCountDate < OldStartDate) = True -> IF (UpdateCountingPeriod) = True
    - Unresolved incoming values: LastDate
  - Incoming path 2: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = False -> IF (NextCountingStartDate <> 0D) = True -> IF (LastCountDate < OldStartDate) = True -> IF (UpdateCountingPeriod) = True
    - Unresolved incoming values: LastDate
  - Incoming path 3: IF (LastDate = 0D) = True -> CASE CountFrequency unmatched -> IF (NextCountingStartDate <> 0D) = True -> IF (LastCountDate < OldStartDate) = True -> IF (UpdateCountingPeriod) = True
    - Unresolved incoming values: LastDate
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7380.GetPhysInvtCount

IF condition: PhysInvtCount.Code <> PhysInvtCountCode
- Source: AllObjects.txt:2961051
- Table field references:
  - PhysInvtCount -> Table 7381 (Phys. Invt. Counting Period).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PhysInvtCount.Code, PhysInvtCountCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.UpdateRecord

IF condition: TestKeyFields(RecRef)
- Source: AllObjects.txt:2966671
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestKeyFields(RecRef)
- Source: AllObjects.txt:2966675
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TestKeyFields(RecRef)) = False
    - Unresolved incoming values: RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 4 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 14 — Location | READ | 2 | 0 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 233 — Item Journal Batch | READ | 3 | 0 |
| Table 246 — Requisition Line | READ | 4 | 0 |
| Table 27 — Item | READ | 82 | 1 |
| Table 279 — Extended Text Header | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 0 |
| Table 313 — Inventory Setup | READ | 4 | 0 |
| Table 32 — Item Ledger Entry | READ | 82 | 0 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 336 — Tracking Specification | READ | 37 | 0 |
| Table 337 — Reservation Entry | READ | 116 | 1 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 348 — Dimension | READ | 6 | 1 |
| Table 352 — Default Dimension | READ | 8 | 1 |
| Table 36 — Sales Header | READ | 1 | 1 |
| Table 37 — Sales Line | READ | 11 | 0 |
| Table 39 — Purchase Line | READ | 14 | 0 |
| Table 459 — Sales Prepayment % | READ | 1 | 0 |
| Table 460 — Purchase Prepayment % | READ | 1 | 0 |
| Table 50011 — Category POD | READ | 7 | 1 |
| Table 50017 — P2B Item | READ | 3 | 1 |
| Table 50076 — Brand | READ | 2 | 1 |
| Table 5401 — Item Variant | READ | 2 | 0 |
| Table 5404 — Item Unit of Measure | READ | 3 | 0 |
| Table 5406 — Prod. Order Line | READ | 4 | 0 |
| Table 5407 — Prod. Order Component | READ | 4 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 4 | 0 |
| Table 5714 — Responsibility Center | READ | 1 | 1 |
| Table 5715 — Item Substitution | READ | 4 | 0 |
| Table 5717 — Item Cross Reference | READ | 1 | 0 |
| Table 5718 — Nonstock Item | READ | 3 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 5 | 1 |
| Table 5741 — Transfer Line | READ | 5 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 8 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 1 | 0 |
| Table 5821 — Item Statistics Buffer | READ | 11 | 0 |
| Table 5841 — Standard Cost Worksheet | READ | 7 | 0 |
| Table 5847 — Average Cost Calc. Overview | READ | 15 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 9 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 3 | 0 |
| Table 5940 — Service Item | READ | 3 | 0 |
| Table 5941 — Service Item Component | READ | 2 | 0 |
| Table 5943 — Troubleshooting Header | READ | 2 | 0 |
| Table 5945 — Troubleshooting Setup | READ | 28 | 0 |
| Table 5964 — Service Contract Line | READ | 2 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 9 | 1 |
| Table 6504 — Serial No. Information | READ | 2 | 0 |
| Table 6505 — Lot No. Information | READ | 2 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 7002 — Sales Price | READ | 1 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7012 — Purchase Price | READ | 1 | 0 |
| Table 7014 — Purchase Line Discount | READ | 1 | 0 |
| Table 7134 — Item Budget Entry | READ | 2 | 0 |
| Table 7154 — Item Analysis View Entry | READ | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | READ | 1 | 0 |
| Table 7302 — Bin Content | READ | 5 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 13 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7381 — Phys. Invt. Counting Period | READ | 2 | 0 |
| Table 7704 — Item Identifier | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 7 | 0 |
| Table 8618 — Config. Template Header | READ | 5 | 0 |
| Table 8619 — Config. Template Line | READ | 29 | 0 |
| Table 870 — Social Listening Setup | READ | 1 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 15 | 0 |
| Table 900 — Assembly Header | READ | 3 | 0 |
| Table 901 — Assembly Line | READ | 4 | 0 |
| Table 91 — User Setup | READ | 1 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 97 — Comment Line | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 10 | 1 |
| Table 99 — Item Vendor | READ | 6 | 0 |
| Table 99000754 — Work Center | READ | 2 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000763 — Routing Header | READ | 1 | 0 |
| Table 99000764 — Routing Line | READ | 1 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 3 | 0 |
| Table 99000771 — Production BOM Header | READ | 3 | 0 |
| Table 99000772 — Production BOM Line | READ | 7 | 0 |
| Table 99000829 — Planning Component | READ | 3 | 0 |
| Table 99000849 — Action Message Entry | READ | 2 | 0 |
| Table 99000850 — Planning Assignment | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 27 — Item | REF | 5 | 0 |
| Table 32 — Item Ledger Entry | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 9 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 6 | 0 |
| Table 5406 — Prod. Order Line | REF | 7 | 0 |
| Table 5407 — Prod. Order Component | REF | 18 | 0 |
| Table 5741 — Transfer Line | REF | 9 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 4 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 5 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 2 | 0 |
| Table 900 — Assembly Header | REF | 4 | 0 |
| Table 901 — Assembly Line | REF | 7 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 14 — Location | RELATION | 3 | 0 |
| Table 204 — Unit of Measure | RELATION | 4 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 260 — Tariff Number | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 8 | 0 |
| Table 308 — No. Series | RELATION | 4 | 0 |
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
| Table 156 — Resource | SOURCE | 1 | 0 |
| Table 27 — Item | SOURCE | 2 | 0 |
| Table 367 — Dimension Code Buffer | SOURCE | 1 | 0 |
| Table 5847 — Average Cost Calc. Overview | SOURCE | 1 | 0 |
| Table 5870 — BOM Buffer | SOURCE | 2 | 0 |
| Table 99000790 — Where-Used Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 14 — Location | VAR | 12 | 0 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 27 — Item | VAR | 110 | 0 |
| Table 279 — Extended Text Header | VAR | 1 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 0 |
| Table 313 — Inventory Setup | VAR | 4 | 0 |
| Table 32 — Item Ledger Entry | VAR | 29 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 19 | 0 |
| Table 337 — Reservation Entry | VAR | 36 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 2 | 1 |
| Table 352 — Default Dimension | VAR | 5 | 1 |
| Table 36 — Sales Header | VAR | 1 | 1 |
| Table 367 — Dimension Code Buffer | VAR | 8 | 0 |
| Table 37 — Sales Line | VAR | 10 | 0 |
| Table 39 — Purchase Line | VAR | 7 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 460 — Purchase Prepayment % | VAR | 1 | 0 |
| Table 50011 — Category POD | VAR | 3 | 1 |
| Table 50017 — P2B Item | VAR | 1 | 1 |
| Table 50076 — Brand | VAR | 2 | 1 |
| Table 5401 — Item Variant | VAR | 2 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 8 | 0 |
| Table 5407 — Prod. Order Component | VAR | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 15 | 0 |
| Table 5714 — Responsibility Center | VAR | 1 | 1 |
| Table 5715 — Item Substitution | VAR | 1 | 0 |
| Table 5717 — Item Cross Reference | VAR | 1 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 2 | 1 |
| Table 5741 — Transfer Line | VAR | 5 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 4 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5800 — Item Charge | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 9 | 0 |
| Table 5821 — Item Statistics Buffer | VAR | 3 | 0 |
| Table 5841 — Standard Cost Worksheet | VAR | 5 | 0 |
| Table 5847 — Average Cost Calc. Overview | VAR | 7 | 0 |
| Table 5874 — BOM Warning Log | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5901 — Service Item Line | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 6 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5943 — Troubleshooting Header | VAR | 4 | 0 |
| Table 5945 — Troubleshooting Setup | VAR | 3 | 0 |
| Table 5956 — Resource Skill | VAR | 2 | 0 |
| Table 5964 — Service Contract Line | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 7 | 0 |
| Table 6504 — Serial No. Information | VAR | 3 | 0 |
| Table 6505 — Lot No. Information | VAR | 3 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7012 — Purchase Price | VAR | 1 | 0 |
| Table 7014 — Purchase Line Discount | VAR | 1 | 0 |
| Table 7134 — Item Budget Entry | VAR | 1 | 0 |
| Table 7154 — Item Analysis View Entry | VAR | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 2 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 3 | 0 |
| Table 7312 — Warehouse Entry | VAR | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 5 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7381 — Phys. Invt. Counting Period | VAR | 2 | 0 |
| Table 7704 — Item Identifier | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 7 | 0 |
| Table 8618 — Config. Template Header | VAR | 5 | 0 |
| Table 8619 — Config. Template Line | VAR | 11 | 0 |
| Table 870 — Social Listening Setup | VAR | 5 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 4 | 0 |
| Table 90 — BOM Component | VAR | 4 | 0 |
| Table 900 — Assembly Header | VAR | 12 | 0 |
| Table 901 — Assembly Line | VAR | 3 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 910 — Posted Assembly Header | VAR | 3 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 6 | 1 |
| Table 99 — Item Vendor | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 3 | 0 |
| Table 99000758 — Machine Center | VAR | 2 | 0 |
| Table 99000763 — Routing Header | VAR | 2 | 0 |
| Table 99000764 — Routing Line | VAR | 2 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 3 | 0 |
| Table 99000771 — Production BOM Header | VAR | 6 | 0 |
| Table 99000772 — Production BOM Line | VAR | 4 | 0 |
| Table 99000779 — Production BOM Version | VAR | 1 | 0 |
| Table 99000786 — Routing Version | VAR | 1 | 0 |
| Table 99000829 — Planning Component | VAR | 2 | 0 |
| Table 99000849 — Action Message Entry | VAR | 1 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 27 — Item | WRITE | 4 | 0 |
| Table 279 — Extended Text Header | WRITE | 1 | 0 |
| Table 30 — Item Translation | WRITE | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 16 | 1 |
| Table 352 — Default Dimension | WRITE | 8 | 1 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 460 — Purchase Prepayment % | WRITE | 1 | 0 |
| Table 50017 — P2B Item | WRITE | 5 | 1 |
| Table 5401 — Item Variant | WRITE | 1 | 0 |
| Table 5404 — Item Unit of Measure | WRITE | 2 | 0 |
| Table 5700 — Stockkeeping Unit | WRITE | 1 | 0 |
| Table 5715 — Item Substitution | WRITE | 2 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5718 — Nonstock Item | WRITE | 1 | 0 |
| Table 5847 — Average Cost Calc. Overview | WRITE | 1 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5941 — Service Item Component | WRITE | 1 | 0 |
| Table 5945 — Troubleshooting Setup | WRITE | 1 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7012 — Purchase Price | WRITE | 1 | 0 |
| Table 7014 — Purchase Line Discount | WRITE | 1 | 0 |
| Table 7134 — Item Budget Entry | WRITE | 1 | 0 |
| Table 7154 — Item Analysis View Entry | WRITE | 1 | 0 |
| Table 7156 — Item Analysis View Budg. Entry | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7704 — Item Identifier | WRITE | 1 | 0 |
| Table 8618 — Config. Template Header | WRITE | 3 | 0 |
| Table 8619 — Config. Template Line | WRITE | 6 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 90 — BOM Component | WRITE | 1 | 0 |
| Table 97 — Comment Line | WRITE | 1 | 0 |
| Table 99 — Item Vendor | WRITE | 1 | 0 |
| Table 99000779 — Production BOM Version | WRITE | 1 | 0 |
| Table 99000786 — Routing Version | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 1 | 0 |
| Table 99000850 — Planning Assignment | WRITE | 1 | 0 |

## 6. Unresolved call targets

- `Page 30` → `Page 491`: CALL edge targets an object/non-procedure graph node
- `Page 30` → `Page 50096`: CALL edge targets an object/non-procedure graph node
- `Page 30` → `Page 5870`: CALL edge targets an object/non-procedure graph node
- `Page 30` → `Page 5872`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5812.CalcAssemblyItem | STANDARD_UNCHANGED | Table 27.IsMfgItem | MODIFIED_STANDARD |
| Codeunit 5812.CalcItem | STANDARD_UNCHANGED | Table 27.IsMfgItem | MODIFIED_STANDARD |
| Page 30.EnablePlanningControls | MODIFIED_STANDARD | Codeunit 99000855.SetUpPlanningControls | STANDARD_UNCHANGED |
| Page 30.SetSocialListeningFactboxVisibility | MODIFIED_STANDARD | Codeunit 871.GetItemFactboxVisibility | STANDARD_UNCHANGED |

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

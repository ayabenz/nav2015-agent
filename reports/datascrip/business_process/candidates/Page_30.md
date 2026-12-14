# NAV Business Process: Page 30

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Page 30`
- Maximum call depth: `5`
- Procedures discovered: `98`
- CALL edges: `126`
- Procedures with condition analysis: `98`
- Table metadata loaded: `185`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 98 |
| Call edges | 126 |
| Tables referenced | 184 |
| Unresolved call targets | 0 |
| Table usage DELETE | 11 |
| Table usage DELETEALL | 38 |
| Table usage INSERT | 33 |
| Table usage MODIFY | 32 |
| Table usage MODIFYALL | 6 |
| Table usage READ | 1179 |
| Table usage REF | 134 |
| Table usage RELATION | 69 |
| Table usage SOURCE | 14 |
| Table usage VALIDATE | 25 |
| Table usage VAR | 699 |
| Table usage WRITE | 120 |
| Source effect confirmation | 1 |
| Source effect error | 9 |
| Source effect exit | 61 |
| Source effect message | 1 |
| Source effect object_run | 2 |
| Source effect record_filter | 74 |
| Source effect record_lookup | 40 |
| Source effect record_validation | 11 |
| Source effect record_write | 15 |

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
  - Evidence: `Page30.txt:1357` — `InventorySetup.GET;`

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
  - Evidence: `Page30.txt:1348` — `SalesSetup.GET;`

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
  - Evidence: `Page30.txt:1423` — `CategoryPOD.FIND('-');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page30.txt:1427` — `CategoryPODTemp.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page30.txt:1429` — `LCategoryPOD.RESET;`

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
  - Evidence: `Page30.txt:1438` — `LCategoryPOD.SETCURRENTKEY(Category);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page30.txt:1439` — `LCategoryPOD.SETRANGE("Parent Category",ParentID);`
- **record_write** — IF (CategoryPODTemp.GET(LCategoryPOD."ID Category")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page30.txt:1447` — `CategoryPODTemp.MODIFY;`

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
  - Evidence: `Codeunit353.txt:815` — `EXIT(AvailabilityType::BOM);`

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
  - Evidence: `Codeunit353.txt:795` — `EXIT(AvailabilityType::"Event");`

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
  - Evidence: `Codeunit5804.txt:242` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:244` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5812.txt:389` — `Item.GET(ItemNo);`
- **exit** — IF (Depth > 1) THEN → CASE (STRMENU(Text001,1,Instruction)) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:394` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:403` — `Item.GET(ItemNo);`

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
  - Evidence: `Codeunit5812.txt:185` — `Item.GET(ItemNo);`
- **exit** — IF (NewUseAssemblyList) ELSE → IF (NOT Item.IsMfgItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:190` — `EXIT;`
- **exit** — IF (NOT NewUseAssemblyList OR (Depth > 1)) THEN → CASE (STRMENU(Text001,1,Instruction)) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:194` — `EXIT;`
- **confirmation** — IF (NewUseAssemblyList) THEN → IF (NewCalcMultiLevel AND AssemblyContainsProdBOM) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5812.txt:205` — `CalcMfgItems := CONFIRM(CalcMfgPrompt,FALSE,Item."No.");`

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
  - Evidence: `Codeunit6500.txt:687` — `ItemLedgEntry.SETCURRENTKEY("Source Type","Source No.","Item No.","Variant Code");`
- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:688` — `ItemLedgEntry.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (SourceNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:689` — `ItemLedgEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceNo <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:691` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code");`
- **record_filter** — IF (LocationCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:694` — `ItemLedgEntry.SETRANGE("Location Code",LocationCode);`
- **record_lookup** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:697` — `Item.GET(ItemNo);`
- **record_validation** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:698` — `Item.TESTFIELD("Item Tracking Code");`
- **record_filter** — IF (ItemNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:699` — `ItemLedgEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — IF (SourceType = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:702` — `ItemLedgEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:704` — `ItemLedgEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:706` — `ItemLedgEntry.SETRANGE("Lot No.",LotNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:712` — `TempItemLedgEntry.INSERT;`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:716` — `PAGE.RUNMODAL(PAGE::"Item Tracking Entries",TempItemLedgEntry);`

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
  - Evidence: `Codeunit7380.txt:431` — `ERROR(Text002);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:436` — `PhysInvtCount.TESTFIELD("Count Frequency per Year");`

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
  - Evidence: `Codeunit8612.txt:28` — `ConfigTemplateHeader.SETRANGE("Table ID",RecRef.NUMBER);`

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
  - Evidence: `Page5827.txt:793` — `Item.GET(NewItem."No.");`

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
  - Evidence: `Table5943.txt:127` — `TblshtgSetup.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5943.txt:128` — `TblshtgSetup.SETRANGE(Type,TblshtgSetup.Type::Item);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5943.txt:129` — `TblshtgSetup.SETRANGE("No.",Item."No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5943.txt:130` — `TblshtFound := TblshtgSetup.FINDFIRST;`
- **record_filter** — IF (NOT TblshtFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5943.txt:132` — `TblshtgSetup.SETRANGE(Type,TblshtgSetup.Type::"Service Item Group");`
- **record_filter** — IF (NOT TblshtFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5943.txt:133` — `TblshtgSetup.SETRANGE("No.",Item."Service Item Group");`
- **record_lookup** — IF (NOT TblshtFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5943.txt:134` — `TblshtFound := TblshtgSetup.FINDFIRST;`
- **message** — IF (TblshtFound) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5943.txt:139` — `MESSAGE(Text001,TblshtgSetup.TABLECAPTION,Item.TABLECAPTION,Item."No.");`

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
  - Evidence: `Codeunit353.txt:751` — `Item.SETRANGE("Date Filter");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:754` — `EXIT(ShowBOMLevelAbleToMake(FieldCaption,OldDate,NewDate));`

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
  - Evidence: `Codeunit353.txt:718` — `Item.SETRANGE("Date Filter");`
- **exit** — IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) THEN → IF (OldDate <> NewDate) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:727` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit353.txt:693` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit353.txt:701` — `Item.SETRANGE("Location Filter");`
- **exit** — IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) THEN → IF (OldLocationCode <> NewLocationCode) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldLocationCode,NewLocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:710` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit353.txt:735` — `Item.SETRANGE("Variant Filter");`
- **exit** — IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) THEN → IF (OldVariant <> NewVariant) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldVariant,NewVariant)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:744` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit5804.txt:278` — `EXIT("Cost Amount (Actual)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:281` — `EXIT("Cost Amount (Expected)");`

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
  - Evidence: `Codeunit5804.txt:293` — `EXIT("Cost Amount (Actual) (ACY)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:296` — `EXIT("Cost Amount (Expected) (ACY)");`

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
  - Evidence: `Codeunit5804.txt:266` — `EXIT("Item Ledger Entry Quantity");`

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
  - Evidence: `Codeunit5804.txt:305-306` — `WITH OpenValueEntry DO BEGIN
        OpenItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:307` — `OpenItemLedgEntry.SETRANGE("Item No.",Item."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:308` — `OpenItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:309` — `OpenItemLedgEntry.SETRANGE(Positive,FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:310` — `OpenItemLedgEntry.SETFILTER("Location Code",Item.GETFILTER("Location Filter"));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5804.txt:311` — `OpenItemLedgEntry.SETFILTER("Variant Code",Item.GETFILTER("Variant Filter"));`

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
  - Evidence: `Codeunit5804.txt:357` — `GLSetup.GET;`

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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem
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
- Call path: Page 30 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.DoCalcAssemblyItemPrice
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
- Call path: Page 30 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.PrepareAssemblyCalculation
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

### Codeunit 7380.CalcPeriod

- Depth: 2
- Call path: Page 30 → Codeunit 7380.UpdateItemPhysInvtCount → Codeunit 7380.CalcPeriod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:303` — `Calendar.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:304` — `Calendar.SETRANGE("Period Type",Calendar."Period Type"::Year);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:305` — `Calendar.SETRANGE("Period No.",i);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:306` — `Calendar.FIND('-');`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 → IF (StartDate > LastCountDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:315` — `Calendar.RESET;`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 → IF (StartDate > LastCountDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:316` — `Calendar.SETRANGE("Period Type",Calendar."Period Type"::Year);`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 → IF (StartDate > LastCountDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:317` — `Calendar.SETRANGE("Period No.",i);`
- **record_lookup** — CASE (CountFrequency) = 1,2,3,4,6,12 → IF (StartDate > LastCountDate) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:318` — `Calendar.FIND('-');`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:321` — `Calendar.RESET;`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:322` — `Calendar.SETRANGE("Period Type",Calendar."Period Type"::Month);`
- **record_filter** — CASE (CountFrequency) = 1,2,3,4,6,12 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:323` — `Calendar.SETFILTER("Period Start",'>= %1',StartDate);`
- **record_lookup** — CASE (CountFrequency) = 1,2,3,4,6,12 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:324` — `Calendar.FIND('-');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:343` — `Calendar.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:344` — `Calendar.SETRANGE("Period Type",Calendar."Period Type"::Date);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:345` — `Calendar.SETRANGE("Period Start",StartDate,YearEndDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:346` — `Calendar.SETRANGE("Period No.");`
- **record_filter** — IF (NextCountingStartDate <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:349` — `Calendar.RESET;`
- **record_filter** — IF (NextCountingStartDate <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:350` — `Calendar.SETRANGE("Period Start",NextCountingStartDate,NextCountingEndDate);`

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
  - Evidence: `Codeunit7380.txt:370` — `PhysInvtCount.GET(PhysInvtCountCode);`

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
  - Evidence: `Codeunit8612.txt:42` — `ERROR(STRSUBSTNO(Text001,RecRef.NUMBER,RecRef.CAPTION));`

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
  - Evidence: `Table27.txt:2210` — `EXIT("Replenishment System" = "Replenishment System"::"Prod. Order");`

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
  - Evidence: `Table5943.txt:153` — `TblshtgHeader.GET(TblshtgSetup."Troubleshooting No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5943.txt:162` — `TblshtgHeader2.RESET;`

---

### Codeunit 353.ShowBOMLevelAbleToMake

- Depth: 3
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByBOMLevel → Codeunit 353.ShowBOMLevelAbleToMake
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK) THEN → IF (OldDate <> NewDate) THEN → IF (CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit353.txt:781` — `EXIT(TRUE);`

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 3
- Call path: Page 30 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.DoCalcAssemblyItemPrice → Codeunit 5402.GetQtyPerUnitOfMeasure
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
- Call path: Page 30 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.DoCalcAssemblyItemPrice → Codeunit 5402.GetResQtyPerUnitOfMeasure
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

### Codeunit 5804.SetFilters

- Depth: 3
- Call path: Page 30 → Codeunit 5804.CalculateAverageCost → Codeunit 5804.CalculateCostAmt → Codeunit 5804.SetFilters
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5812.AnalyzeAssemblyList

- Depth: 3
- Call path: Page 30 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.PrepareAssemblyCalculation → Codeunit 5812.AnalyzeAssemblyList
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcCostPerUnit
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcAssemblyItem → Codeunit 5812.GetItem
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcAssemblyItem → Codeunit 5812.GetResCost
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5836.CalcOvhdCost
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5836.CalcQtyAdjdForBOMScrap
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:511` — `EXIT(Qty * (1 + ScrapPct / 100));`

---

### Codeunit 8612.InsertRecordWithKeyFields

- Depth: 3
- Call path: Page 30 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.InsertRecordWithKeyFields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 8619 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:153` — `ConfigTemplateLine.SETRANGE("Data Template Code",ConfigTemplateHeader.Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:158` — `ConfigTemplateLine.SETRANGE("Field ID",FieldRef.NUMBER);`
- **error** — IF (ConfigTemplateLine.FINDFIRST) ELSE → IF (KeyRef.FIELDCOUNT <> 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:164` — `ERROR(STRSUBSTNO(Text003,FieldRef.NAME));`
- **error** — IF (RecRef1.FIND('=')) THEN → IF (NOT UpdatingRelatedTable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:173` — `ERROR(STRSUBSTNO(Text002,MessageString,RecRef.NUMBER,RecRef.CAPTION));`
- **exit** — IF (RecRef1.FIND('=')) THEN → IF (NOT UpdatingRelatedTable) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:175` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:177` — `RecRef.INSERT(TRUE);`

---

### Codeunit 8612.InsertTemplate

- Depth: 3
- Call path: Page 30 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.InsertTemplate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 8618 | READ | 1 |
| Table 8619 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:53` — `ConfigTemplateLine.SETRANGE("Data Template Code",ConfigTemplateHeader.Code);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:62-66` — `ConfigTemplateLine.Type::Template:
              IF ConfigTemplateLine."Template Code" <> '' THEN
                IF ConfigTemplateHeader2.GET(ConfigTemplateLine."Template Code") THEN
                  IF ConfigTemplateHeader2."Table ID" = ConfigTemplateHeader."Table ID" THEN
                    InsertTemplate(RecRef,ConfigTemplateHeader2)`

---

### Codeunit 8612.TestKeyFields

- Depth: 3
- Call path: Page 30 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.TestKeyFields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (FORMAT(FieldRef.VALUE) = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:95` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:97` — `EXIT(TRUE);`

---

### Page 157.GetLastDate

- Depth: 3
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByDate → Page 157.GetLastDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page157.txt:148` — `EXIT(LastDate);`

---

### Page 492.GetLastLocation

- Depth: 3
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByLoc → Page 492.GetLastLocation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page492.txt:202` — `EXIT(LastLocation);`

---

### Page 5414.GetLastVariant

- Depth: 3
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailVariant → Page 5414.GetLastVariant
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page5414.txt:202` — `EXIT(LastVariant);`

---

### Page 5530.GetSelectedDate

- Depth: 3
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByEvent → Page 5530.GetSelectedDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page5530.txt:505` — `EXIT(SelectedDate);`

---

### Page 5530.SetForecastName

- Depth: 3
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByEvent → Page 5530.SetForecastName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5530.SetIncludePlan

- Depth: 3
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByEvent → Page 5530.SetIncludePlan
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5530.SetItem

- Depth: 3
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByEvent → Page 5530.SetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5871.InitDate

- Depth: 3
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByBOMLevel → Page 5871.InitDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5871.InitItem

- Depth: 3
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByBOMLevel → Page 5871.InitItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5990.SetCaption

- Depth: 3
- Call path: Page 30 → Table 5943.ShowForItem → Table 5943.RunTroubleshooting → Page 5990.SetCaption
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 27.IsAssemblyItem

- Depth: 3
- Call path: Page 30 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.DoCalcAssemblyItemPrice → Table 27.IsAssemblyItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table27.txt:2215` — `EXIT("Replenishment System" = "Replenishment System"::Assembly);`

---

### Table 5943.MarkTroubleShtgHeader

- Depth: 3
- Call path: Page 30 → Table 5943.ShowForItem → Table 5943.RunTroubleshooting → Table 5943.MarkTroubleShtgHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5943 | READ | 1 |
| Table 5945 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5943.txt:144` — `TblshtgSetup2.FIND('-');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5943.txt:145-146` — `REPEAT
        TblshtgHeader2.GET(TblshtgSetup2."Troubleshooting No.");`

---

### Codeunit 5812.AnalyzeProdBOM

- Depth: 4
- Call path: Page 30 → Codeunit 5812.CalcAssemblyItemPrice → Codeunit 5812.PrepareAssemblyCalculation → Codeunit 5812.AnalyzeAssemblyList → Codeunit 5812.AnalyzeProdBOM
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Codeunit 5812.CalcRtngLineCost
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5812.IncrCost
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5812.SetProdBOMFilters

- Depth: 4
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5812.SetProdBOMFilters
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Codeunit 5812.TestRtngVersionIsCertified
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5836.CalcCompItemQtyBase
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcAssemblyItem → Codeunit 5812.GetResCost → Codeunit 5836.CalcDirUnitCost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:526` — `EXIT((UnitCost - OvhdRate) / (1 + IndirCostPct / 100));`

---

### Codeunit 8612.ModifyRecordWithField

- Depth: 4
- Call path: Page 30 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.InsertTemplate → Codeunit 8612.ModifyRecordWithField
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8612.txt:82` — `RecRef.MODIFY(TRUE);`

---

### Codeunit 8617.ValidateFieldValue

- Depth: 4
- Call path: Page 30 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.InsertRecordWithKeyFields → Codeunit 8617.ValidateFieldValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8617.txt:36` — `Field.GET(RecRef.NUMBER,FieldRef.NUMBER);`
- **exit** — IF (Field.Class <> Field.Class::Normal) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8617.txt:39` — `EXIT;`
- **record_validation** — IF (NOT SkipValidation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit8617.txt:56` — `FieldRef.VALIDATE(NewValue);`

---

### Codeunit 99000756.GetBOMUnitOfMeasure

- Depth: 4
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 99000756.GetBOMUnitOfMeasure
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

### Page 5530.UpdateItemRequestFields

- Depth: 4
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByEvent → Page 5530.SetItem → Page 5530.UpdateItemRequestFields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 5871.GetSelectedDate

- Depth: 4
- Call path: Page 30 → Codeunit 353.ShowItemAvailFromItem → Codeunit 353.ShowItemAvailByBOMLevel → Codeunit 353.ShowBOMLevelAbleToMake → Page 5871.GetSelectedDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page5871.txt:413` — `EXIT(DemandDate);`

---

### Table 99000764.CertifiedRoutingVersionExists

- Depth: 4
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Table 99000764.CertifiedRoutingVersionExists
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Codeunit 5812.CalcRtngLineCost → Codeunit 5812.CalcRtngCostPerUnit
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5812.InsertInErrBuf

- Depth: 5
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Codeunit 5812.TestRtngVersionIsCertified → Codeunit 5812.InsertInErrBuf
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5812.SetProdBOMFilters → Codeunit 5812.TestBOMVersionIsCertified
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Codeunit 5812.CalcRtngLineCost → Codeunit 5836.CalcCostTime
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5836.CalcQtyAdjdForRoutingScrap

- Depth: 5
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5836.CalcCompItemQtyBase → Codeunit 5836.CalcQtyAdjdForRoutingScrap
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5836.txt:516` — `EXIT(Qty * (1 + ScrapFactorPctAccum) + FixedScrapQtyAccum);`

---

### Codeunit 8617.GetOptionNo

- Depth: 5
- Call path: Page 30 → Codeunit 8612.UpdateFromTemplateSelection → Codeunit 8612.UpdateRecord → Codeunit 8612.InsertRecordWithKeyFields → Codeunit 8617.ValidateFieldValue → Codeunit 8617.GetOptionNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit8617.txt:84` — `EXIT(TypeHelper.GetOptionNo(Value,OptionString));`

---

### Codeunit 99000752.Calculate

- Depth: 5
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Table 99000764.CertifiedRoutingVersionExists → Codeunit 99000752.Calculate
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcRtngCost → Table 99000764.CertifiedRoutingVersionExists → Codeunit 99000752.NeedsCalculation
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5812.SetProdBOMFilters → Codeunit 99000756.GetBOMVersion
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
- Call path: Page 30 → Codeunit 5812.CalcItem → Codeunit 5812.CalcMfgItem → Codeunit 5812.CalcProdBOMCost → Codeunit 5836.CalcCompItemQtyBase → Codeunit 99000756.GetRtngVersion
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

### Page 30.InsertLevelPOD

IF condition: LCategoryPOD.FIND('-')
- Source: Page30.txt:1440
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CategoryPODTemp.GET(LCategoryPOD."ID Category")
- Source: Page30.txt:1443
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
- Source: Codeunit353.txt:223
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateAverageCost

IF condition: CalledFromAdjustment
- Source: Codeunit5804.txt:224
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <> 0
- Source: Codeunit5804.txt:228
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 226)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 226
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False
    - AverageQty := AverageQty + CalculateQuantity(Item) (source line 226)
      - Depends on AverageQty assigned AverageQty + CalculateQuantity(Item) at line 226
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageCost < 0
- Source: Codeunit5804.txt:230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 229)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 229
      - Upstream Item has no tracked assignment on this path
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True
    - AverageCost := (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty (source line 229)
      - Depends on AverageCost assigned (AverageCost + CalculateCostAmt(Item,TRUE) + CalculateCostAmt(Item,FALSE)) / AverageQty at line 229
      - Upstream Item has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (GLSetup."Additional Reporting Currency" = '') OR (AverageCostACY < 0)
- Source: Codeunit5804.txt:235
- Table field references:
  - GLSetup -> Table 98 (General Ledger Setup).Additional Reporting Currency [Field 68, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 2: IF (CalledFromAdjustment) = False -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = True
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - Incoming path 3: IF (CalledFromAdjustment) = True -> IF (AverageQty <> 0) = True -> IF (AverageCost < 0) = False
    - AverageCostACY := (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty (source line 233)
      - Depends on AverageCostACY assigned (AverageCostACY + CalculateCostAmtACY(Item,TRUE) + CalculateCostAmtACY(Item,FALSE)) / AverageQty at line 233
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: GLSetup."Additional Reporting Currency"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AverageQty <= 0
- Source: Codeunit5804.txt:241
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

### Codeunit 6500.CallItemTrackingEntryForm

IF condition: SourceNo <> ''
- Source: Codeunit6500.txt:686
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationCode <> ''
- Source: Codeunit6500.txt:693
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceNo <> '') = True
    - Unresolved incoming values: LocationCode
  - Incoming path 2: IF (SourceNo <> '') = False
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: Codeunit6500.txt:696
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
- Source: Codeunit6500.txt:701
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
- Source: Codeunit6500.txt:703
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
- Source: Codeunit6500.txt:705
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
- Source: Codeunit6500.txt:708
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
- Source: Codeunit7380.txt:429
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideValidationDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text001,FALSE,TABLECAPTION)
- Source: Codeunit7380.txt:430
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideValidationDialog) = True
    - Unresolved incoming values: Text001, TABLECAPTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.UpdateFromTemplateSelection

IF condition: PAGE.RUNMODAL(PAGE::"Config. Template List",ConfigTemplateHeader,ConfigTemplateHeader.Code) = ACTION::LookupOK
- Source: Codeunit8612.txt:29
- Table field references:
  - ConfigTemplateHeader -> Table 8618 (Config. Template Header).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PAGE, ConfigTemplateHeader, ConfigTemplateHeader.Code, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.SetUpPlanningControls

CASE condition: ReorderingPolicy
- Source: Codeunit99000855.txt:98
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5943.ShowForItem

IF condition: NOT TblshtFound
- Source: Table5943.txt:131
- Assignment provenance: path_specific; symbolic only, not evaluated
    - TblshtFound := TblshtgSetup.FINDFIRST (source line 130)
      - Upstream TblshtgSetup.FINDFIRST has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TblshtFound
- Source: Table5943.txt:136
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TblshtFound) = True
    - TblshtFound := TblshtgSetup.FINDFIRST (source line 134)
      - Upstream TblshtgSetup.FINDFIRST has no tracked assignment on this path
  - Incoming path 2: IF (NOT TblshtFound) = False
    - TblshtFound := TblshtgSetup.FINDFIRST (source line 130)
      - Upstream TblshtgSetup.FINDFIRST has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByDate

IF condition: FieldCaption <> ''
- Source: Codeunit353.txt:719
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK
- Source: Codeunit353.txt:723
- Table field references:
  - ItemAvailByPeriods.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByPeriods.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByPeriods.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldDate <> NewDate
- Source: Codeunit353.txt:725
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 724)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 724)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)
- Source: Codeunit353.txt:726
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 724)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByPeriods.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByPeriods.GetLastDate (source line 724)
      - Upstream ItemAvailByPeriods.GetLastDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByEvent

IF condition: FieldCaption <> ''
- Source: Codeunit353.txt:681
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IncludeForecast
- Source: Codeunit353.txt:684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: IncludeForecast
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: IncludeForecast
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ForecastName <> ''
- Source: Codeunit353.txt:686
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True
    - Unresolved incoming values: ForecastName
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True
    - Unresolved incoming values: ForecastName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByEvent.RUNMODAL = ACTION::LookupOK
- Source: Codeunit353.txt:689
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
- Source: Codeunit353.txt:691
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 3: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = False -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)
- Source: Codeunit353.txt:692
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = True -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 3: IF (FieldCaption <> '') = True -> IF (IncludeForecast) = True -> IF (ForecastName <> '') = False -> IF (ItemAvailByEvent.RUNMODAL = ACTION::LookupOK) = True -> IF ((NewDate <> 0D) AND (NewDate <> OldDate)) = True
    - NewDate := ItemAvailByEvent.GetSelectedDate (source line 690)
      - Upstream ItemAvailByEvent.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailByLoc

IF condition: FieldCaption <> ''
- Source: Codeunit353.txt:702
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByLoc.RUNMODAL = ACTION::LookupOK
- Source: Codeunit353.txt:706
- Table field references:
  - ItemAvailByLoc.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByLoc.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByLoc.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldLocationCode <> NewLocationCode
- Source: Codeunit353.txt:708
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 707)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: OldLocationCode
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 707)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: OldLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldLocationCode,NewLocationCode)
- Source: Codeunit353.txt:709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True -> IF (OldLocationCode <> NewLocationCode) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 707)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldLocationCode
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByLoc.RUNMODAL = ACTION::LookupOK) = True -> IF (OldLocationCode <> NewLocationCode) = True
    - NewLocationCode := ItemAvailByLoc.GetLastLocation (source line 707)
      - Upstream ItemAvailByLoc.GetLastLocation has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldLocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowItemAvailVariant

IF condition: FieldCaption <> ''
- Source: Codeunit353.txt:736
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByVariant.RUNMODAL = ACTION::LookupOK
- Source: Codeunit353.txt:740
- Table field references:
  - ItemAvailByVariant.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByVariant.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByVariant.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldVariant <> NewVariant
- Source: Codeunit353.txt:742
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 741)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: OldVariant
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 741)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: OldVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldVariant,NewVariant)
- Source: Codeunit353.txt:743
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True -> IF (OldVariant <> NewVariant) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 741)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldVariant
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByVariant.RUNMODAL = ACTION::LookupOK) = True -> IF (OldVariant <> NewVariant) = True
    - NewVariant := ItemAvailByVariant.GetLastVariant (source line 741)
      - Upstream ItemAvailByVariant.GetLastVariant has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldVariant
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmt

IF condition: Actual
- Source: Codeunit5804.txt:276
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.CalculateCostAmtACY

IF condition: Actual
- Source: Codeunit5804.txt:291
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Actual
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.ExcludeOpenOutbndCosts

IF condition: OpenItemLedgEntry.FIND('-')
- Source: Codeunit5804.txt:313
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit5804.txt:316
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OpenItemLedgEntry.FIND('-')) = True
  - Incoming path 2: IF (OpenItemLedgEntry.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5804.GetGLSetup

IF condition: NOT GLSetupRead
- Source: Codeunit5804.txt:356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GLSetupRead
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

### Codeunit 7380.CalcPeriod

IF condition: LastDate = 0D
- Source: Codeunit7380.txt:297
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CountFrequency
- Source: Codeunit7380.txt:310
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StartDate > LastCountDate
- Source: Codeunit7380.txt:313
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LastDate = 0D) = False -> CASE CountFrequency IN (1,2,3,4,6,12)
    - Unresolved incoming values: StartDate, LastCountDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NextCountingStartDate <> 0D
- Source: Codeunit7380.txt:348
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = True
    - NextCountingStartDate := StartDate (source line 338)
      - Upstream StartDate has no tracked assignment on this path
  - Incoming path 2: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = False
    - NextCountingStartDate := StartDate (source line 338)
      - Upstream StartDate has no tracked assignment on this path
  - Incoming path 3: IF (LastDate = 0D) = True -> CASE CountFrequency unmatched
    - NextCountingStartDate := StartDate (source line 338)
      - Upstream StartDate has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastCountDate < OldStartDate
- Source: Codeunit7380.txt:353
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = True -> IF (NextCountingStartDate <> 0D) = True
    - OldStartDate := CALCDATE('<-1D>',Calendar.GETRANGEMIN("Period Start")) (source line 352)
    - Unresolved incoming values: LastCountDate
  - Incoming path 2: IF (LastDate = 0D) = True -> CASE CountFrequency IN (1,2,3,4,6,12) -> IF (StartDate > LastCountDate) = False -> IF (NextCountingStartDate <> 0D) = True
    - OldStartDate := CALCDATE('<-1D>',Calendar.GETRANGEMIN("Period Start")) (source line 352)
    - Unresolved incoming values: LastCountDate
  - Incoming path 3: IF (LastDate = 0D) = True -> CASE CountFrequency unmatched -> IF (NextCountingStartDate <> 0D) = True
    - OldStartDate := CALCDATE('<-1D>',Calendar.GETRANGEMIN("Period Start")) (source line 352)
    - Unresolved incoming values: LastCountDate
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateCountingPeriod
- Source: Codeunit7380.txt:357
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
- Source: Codeunit7380.txt:358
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
- Source: Codeunit7380.txt:369
- Table field references:
  - PhysInvtCount -> Table 7381 (Phys. Invt. Counting Period).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PhysInvtCount.Code, PhysInvtCountCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.UpdateRecord

IF condition: TestKeyFields(RecRef)
- Source: Codeunit8612.txt:35
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestKeyFields(RecRef)
- Source: Codeunit8612.txt:39
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TestKeyFields(RecRef)) = False
    - Unresolved incoming values: RecRef
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 353.ShowBOMLevelAbleToMake

IF condition: FieldCaption <> ''
- Source: Codeunit353.txt:775
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldCaption
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK
- Source: Codeunit353.txt:777
- Table field references:
  - ItemAvailByBOMLevel.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True
    - Unresolved incoming values: ItemAvailByBOMLevel.RUNMODAL, ACTION
  - Incoming path 2: IF (FieldCaption <> '') = False
    - Unresolved incoming values: ItemAvailByBOMLevel.RUNMODAL, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldDate <> NewDate
- Source: Codeunit353.txt:779
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByBOMLevel.GetSelectedDate (source line 778)
      - Upstream ItemAvailByBOMLevel.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK) = True
    - NewDate := ItemAvailByBOMLevel.GetSelectedDate (source line 778)
      - Upstream ItemAvailByBOMLevel.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: OldDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text012,TRUE,FieldCaption,OldDate,NewDate)
- Source: Codeunit353.txt:780
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FieldCaption <> '') = True -> IF (ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByBOMLevel.GetSelectedDate (source line 778)
      - Upstream ItemAvailByBOMLevel.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
  - Incoming path 2: IF (FieldCaption <> '') = False -> IF (ItemAvailByBOMLevel.RUNMODAL = ACTION::LookupOK) = True -> IF (OldDate <> NewDate) = True
    - NewDate := ItemAvailByBOMLevel.GetSelectedDate (source line 778)
      - Upstream ItemAvailByBOMLevel.GetSelectedDate has no tracked assignment on this path
    - Unresolved incoming values: Text012, FieldCaption, OldDate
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

### Codeunit 8612.InsertRecordWithKeyFields

IF condition: ConfigTemplateLine.FINDFIRST
- Source: Codeunit8612.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ConfigTemplateLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: KeyRef.FIELDCOUNT <> 1
- Source: Codeunit8612.txt:163
- Table field references:
  - KeyRef.FIELDCOUNT: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ConfigTemplateLine.FINDFIRST) = False
    - Unresolved incoming values: KeyRef.FIELDCOUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RecRef1.FIND('=')
- Source: Codeunit8612.txt:169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ConfigTemplateLine.FINDFIRST) = True
  - Incoming path 2: IF (ConfigTemplateLine.FINDFIRST) = False -> IF (KeyRef.FIELDCOUNT <> 1) = True
  - Incoming path 3: IF (ConfigTemplateLine.FINDFIRST) = False -> IF (KeyRef.FIELDCOUNT <> 1) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UpdatingRelatedTable
- Source: Codeunit8612.txt:170
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ConfigTemplateLine.FINDFIRST) = True -> IF (RecRef1.FIND('=')) = True
    - Unresolved incoming values: UpdatingRelatedTable
  - Incoming path 2: IF (ConfigTemplateLine.FINDFIRST) = False -> IF (KeyRef.FIELDCOUNT <> 1) = True -> IF (RecRef1.FIND('=')) = True
    - Unresolved incoming values: UpdatingRelatedTable
  - Incoming path 3: IF (ConfigTemplateLine.FINDFIRST) = False -> IF (KeyRef.FIELDCOUNT <> 1) = False -> IF (RecRef1.FIND('=')) = True
    - Unresolved incoming values: UpdatingRelatedTable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.InsertTemplate

IF condition: ConfigTemplateLine.FINDSET
- Source: Codeunit8612.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ConfigTemplateLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 8612.TestKeyFields

IF condition: FORMAT(FieldRef.VALUE) = ''
- Source: Codeunit8612.txt:94
- Table field references:
  - FieldRef.VALUE: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FieldRef.VALUE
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

### Codeunit 8617.ValidateFieldValue

IF condition: (LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)
- Source: Codeunit8617.txt:33
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LanguageID, GLOBALLANGUAGE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Field.Class <> Field.Class::Normal
- Source: Codeunit8617.txt:38
- Table field references:
  - Field.Class: unresolved (table_metadata_not_found)
- Option member: Class::Normal - unresolved
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True
    - Unresolved incoming values: Field.Class
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False
    - Unresolved incoming values: Field.Class
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SkipValidation
- Source: Codeunit8617.txt:41
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True
    - Unresolved incoming values: SkipValidation
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True
    - Unresolved incoming values: SkipValidation
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False
    - Unresolved incoming values: SkipValidation
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Field.Type <> Field.Type::Option
- Source: Codeunit8617.txt:44
- Table field references:
  - Field.Type: unresolved (table_metadata_not_found)
- Option member: Type::Option - unresolved
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: Field.Type
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: Field.Type
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: Field.Type
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Value <> ''
- Source: Codeunit8617.txt:45
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True
    - Unresolved incoming values: Value
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True
    - Unresolved incoming values: Value
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True
    - Unresolved incoming values: Value
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OptionAsInteger <> -1
- Source: Codeunit8617.txt:49
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = False
    - OptionAsInteger := GetOptionNo(Value,FieldRef.OPTIONCAPTION) (source line 48)
      - Upstream Value has no tracked assignment on this path
      - Upstream FieldRef.OPTIONCAPTION has no tracked assignment on this path
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = False
    - OptionAsInteger := GetOptionNo(Value,FieldRef.OPTIONCAPTION) (source line 48)
      - Upstream Value has no tracked assignment on this path
      - Upstream FieldRef.OPTIONCAPTION has no tracked assignment on this path
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = False
    - OptionAsInteger := GetOptionNo(Value,FieldRef.OPTIONCAPTION) (source line 48)
      - Upstream Value has no tracked assignment on this path
      - Upstream FieldRef.OPTIONCAPTION has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SkipValidation
- Source: Codeunit8617.txt:53
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True
    - Unresolved incoming values: SkipValidation
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True
    - Unresolved incoming values: SkipValidation
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True
    - Unresolved incoming values: SkipValidation
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MainLanguageID <> GLOBALLANGUAGE
- Source: Codeunit8617.txt:59
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: MainLanguageID, GLOBALLANGUAGE
  - Incoming path 2: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = False -> IF (Field.Class <> Field.Class::Normal) = True -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: MainLanguageID, GLOBALLANGUAGE
  - Incoming path 3: IF ((LanguageID <> 0) AND (LanguageID <> GLOBALLANGUAGE)) = True -> IF (Field.Class <> Field.Class::Normal) = False -> IF (NOT SkipValidation) = True -> IF (Field.Type <> Field.Type::Option) = True -> IF (Value <> '') = True -> IF (NOT SkipValidation) = True
    - Unresolved incoming values: MainLanguageID, GLOBALLANGUAGE
  - 61 additional incoming paths omitted.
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

### Page 5530.UpdateItemRequestFields

IF condition: Item.GETFILTER("Location Filter") <> ''
- Source: Page5530.txt:470
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GETFILTER("Variant Filter") <> ''
- Source: Page5530.txt:473
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GETFILTER("Location Filter") <> '') = True
  - Incoming path 2: IF (Item.GETFILTER("Location Filter") <> '') = False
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
| Table 352 — Default Dimension | DELETE | 2 | 1 |
| Table 50017 — P2B Item | DELETE | 2 | 1 |
| Table 5847 — Average Cost Calc. Overview | DELETE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 8618 — Config. Template Header | DELETE | 1 | 0 |
| Table 8619 — Config. Template Line | DELETE | 2 | 0 |
| Table 27 — Item | DELETEALL | 1 | 0 |
| Table 279 — Extended Text Header | DELETEALL | 1 | 0 |
| Table 30 — Item Translation | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 2 | 0 |
| Table 459 — Sales Prepayment % | DELETEALL | 1 | 0 |
| Table 460 — Purchase Prepayment % | DELETEALL | 1 | 0 |
| Table 5401 — Item Variant | DELETEALL | 1 | 0 |
| Table 5404 — Item Unit of Measure | DELETEALL | 1 | 0 |
| Table 5700 — Stockkeeping Unit | DELETEALL | 1 | 0 |
| Table 5715 — Item Substitution | DELETEALL | 2 | 0 |
| Table 5717 — Item Cross Reference | DELETEALL | 1 | 0 |
| Table 5945 — Troubleshooting Setup | DELETEALL | 1 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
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
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 6 | 0 |
| Table 352 — Default Dimension | INSERT | 4 | 1 |
| Table 50017 — P2B Item | INSERT | 2 | 1 |
| Table 5404 — Item Unit of Measure | INSERT | 1 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 5 | 0 |
| Table 8618 — Config. Template Header | INSERT | 1 | 0 |
| Table 8619 — Config. Template Line | INSERT | 3 | 0 |
| Table 99000775 — Routing Comment Line | INSERT | 1 | 0 |
| Table 99000779 — Production BOM Version | INSERT | 1 | 0 |
| Table 99000786 — Routing Version | INSERT | 1 | 0 |
| Table 99000802 — Routing Tool | INSERT | 1 | 0 |
| Table 99000803 — Routing Personnel | INSERT | 1 | 0 |
| Table 99000805 — Routing Quality Measure | INSERT | 1 | 0 |
| Table 27 — Item | MODIFY | 2 | 0 |
| Table 337 — Reservation Entry | MODIFY | 6 | 0 |
| Table 352 — Default Dimension | MODIFY | 2 | 1 |
| Table 37 — Sales Line | MODIFY | 3 | 1 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 50017 — P2B Item | MODIFY | 1 | 1 |
| Table 5718 — Nonstock Item | MODIFY | 1 | 0 |
| Table 5940 — Service Item | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 8618 — Config. Template Header | MODIFY | 1 | 0 |
| Table 8619 — Config. Template Line | MODIFY | 1 | 0 |
| Table 99000764 — Routing Line | MODIFY | 8 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
| Table 5941 — Service Item Component | MODIFYALL | 1 | 0 |
| Table 99000764 — Routing Line | MODIFYALL | 4 | 0 |
| Table 1003 — Job Planning Line | READ | 4 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 14 — Location | READ | 2 | 0 |
| Table 156 — Resource | READ | 3 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 233 — Item Journal Batch | READ | 3 | 0 |
| Table 246 — Requisition Line | READ | 4 | 0 |
| Table 27 — Item | READ | 109 | 1 |
| Table 279 — Extended Text Header | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 0 |
| Table 313 — Inventory Setup | READ | 4 | 0 |
| Table 32 — Item Ledger Entry | READ | 90 | 0 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 336 — Tracking Specification | READ | 37 | 0 |
| Table 337 — Reservation Entry | READ | 116 | 1 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 348 — Dimension | READ | 6 | 1 |
| Table 352 — Default Dimension | READ | 8 | 1 |
| Table 36 — Sales Header | READ | 1 | 1 |
| Table 37 — Sales Line | READ | 11 | 0 |
| Table 39 — Purchase Line | READ | 14 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 459 — Sales Prepayment % | READ | 1 | 0 |
| Table 460 — Purchase Prepayment % | READ | 1 | 0 |
| Table 50011 — Category POD | READ | 7 | 1 |
| Table 50017 — P2B Item | READ | 3 | 1 |
| Table 50076 — Brand | READ | 2 | 1 |
| Table 5401 — Item Variant | READ | 4 | 0 |
| Table 5404 — Item Unit of Measure | READ | 4 | 0 |
| Table 5406 — Prod. Order Line | READ | 4 | 0 |
| Table 5407 — Prod. Order Component | READ | 10 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 11 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 9 | 0 |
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
| Table 5802 — Value Entry | READ | 20 | 0 |
| Table 5821 — Item Statistics Buffer | READ | 11 | 0 |
| Table 5841 — Standard Cost Worksheet | READ | 7 | 0 |
| Table 5847 — Average Cost Calc. Overview | READ | 15 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 9 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 3 | 0 |
| Table 5940 — Service Item | READ | 3 | 0 |
| Table 5941 — Service Item Component | READ | 2 | 0 |
| Table 5943 — Troubleshooting Header | READ | 2 | 0 |
| Table 5945 — Troubleshooting Setup | READ | 30 | 0 |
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
| Table 8616 — Config. Package Field | READ | 3 | 0 |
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
| Table 98 — General Ledger Setup | READ | 11 | 1 |
| Table 99 — Item Vendor | READ | 6 | 0 |
| Table 99000754 — Work Center | READ | 10 | 0 |
| Table 99000758 — Machine Center | READ | 3 | 0 |
| Table 99000763 — Routing Header | READ | 3 | 0 |
| Table 99000764 — Routing Line | READ | 107 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 3 | 0 |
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
| Table 110 — Sales Shipment Header | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 2 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 2000000004 — Permission Set | REF | 1 | 0 |
| Table 2000000005 — Permission | REF | 1 | 0 |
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
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 4 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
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
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 14 — Location | RELATION | 3 | 0 |
| Table 204 — Unit of Measure | RELATION | 4 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 260 — Tariff Number | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 9 | 0 |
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
| Table 99000754 — Work Center | RELATION | 2 | 0 |
| Table 99000756 — Work Center Group | RELATION | 1 | 0 |
| Table 99000758 — Machine Center | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 2 | 0 |
| Table 99000771 — Production BOM Header | RELATION | 1 | 0 |
| Table 99000777 — Routing Link | RELATION | 1 | 0 |
| Table 99000778 — Standard Task | RELATION | 1 | 0 |
| Table 99000780 — Capacity Unit of Measure | RELATION | 4 | 0 |
| Table 99000786 — Routing Version | RELATION | 1 | 0 |
| Table 99000851 — Production Forecast Name | RELATION | 2 | 0 |
| Table 156 — Resource | SOURCE | 1 | 0 |
| Table 27 — Item | SOURCE | 5 | 0 |
| Table 367 — Dimension Code Buffer | SOURCE | 1 | 0 |
| Table 5531 — Inventory Page Data | SOURCE | 1 | 0 |
| Table 5847 — Average Cost Calc. Overview | SOURCE | 1 | 0 |
| Table 5870 — BOM Buffer | SOURCE | 3 | 0 |
| Table 5943 — Troubleshooting Header | SOURCE | 1 | 0 |
| Table 99000790 — Where-Used Line | SOURCE | 1 | 0 |
| Table 27 — Item | VALIDATE | 2 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 13 | 0 |
| Table 37 — Sales Line | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 1 | 0 |
| Table 5404 — Item Unit of Measure | VALIDATE | 2 | 0 |
| Table 5940 — Service Item | VALIDATE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 1003 — Job Planning Line | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 3 | 0 |
| Table 113 — Sales Invoice Line | VAR | 2 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 1 | 0 |
| Table 14 — Location | VAR | 15 | 0 |
| Table 156 — Resource | VAR | 4 | 0 |
| Table 18 — Customer | VAR | 4 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 27 — Item | VAR | 121 | 0 |
| Table 279 — Extended Text Header | VAR | 1 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 0 |
| Table 313 — Inventory Setup | VAR | 4 | 0 |
| Table 32 — Item Ledger Entry | VAR | 39 | 0 |
| Table 325 — VAT Posting Setup | VAR | 2 | 0 |
| Table 336 — Tracking Specification | VAR | 19 | 0 |
| Table 337 — Reservation Entry | VAR | 36 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 348 — Dimension | VAR | 2 | 1 |
| Table 352 — Default Dimension | VAR | 5 | 1 |
| Table 36 — Sales Header | VAR | 1 | 1 |
| Table 367 — Dimension Code Buffer | VAR | 8 | 0 |
| Table 37 — Sales Line | VAR | 13 | 0 |
| Table 39 — Purchase Line | VAR | 8 | 0 |
| Table 4 — Currency | VAR | 2 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 460 — Purchase Prepayment % | VAR | 1 | 0 |
| Table 50011 — Category POD | VAR | 3 | 1 |
| Table 50017 — P2B Item | VAR | 1 | 1 |
| Table 50044 — Bayangan Sales Invoice Line | VAR | 1 | 1 |
| Table 50076 — Brand | VAR | 2 | 1 |
| Table 5401 — Item Variant | VAR | 5 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 3 | 0 |
| Table 5405 — Production Order | VAR | 2 | 0 |
| Table 5406 — Prod. Order Line | VAR | 19 | 0 |
| Table 5407 — Prod. Order Component | VAR | 5 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 6 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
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
| Table 5802 — Value Entry | VAR | 22 | 0 |
| Table 5821 — Item Statistics Buffer | VAR | 3 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 5 | 0 |
| Table 5841 — Standard Cost Worksheet | VAR | 5 | 0 |
| Table 5847 — Average Cost Calc. Overview | VAR | 7 | 0 |
| Table 5874 — BOM Warning Log | VAR | 3 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5901 — Service Item Line | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 8 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5941 — Service Item Component | VAR | 1 | 0 |
| Table 5943 — Troubleshooting Header | VAR | 4 | 0 |
| Table 5945 — Troubleshooting Setup | VAR | 4 | 0 |
| Table 5956 — Resource Skill | VAR | 2 | 0 |
| Table 5964 — Service Contract Line | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 3 | 0 |
| Table 5993 — Service Invoice Line | VAR | 2 | 0 |
| Table 5995 — Service Cr.Memo Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 7 | 0 |
| Table 6504 — Serial No. Information | VAR | 3 | 0 |
| Table 6505 — Lot No. Information | VAR | 3 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6661 — Return Receipt Line | VAR | 2 | 0 |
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
| Table 8616 — Config. Package Field | VAR | 2 | 0 |
| Table 8618 — Config. Template Header | VAR | 5 | 0 |
| Table 8619 — Config. Template Line | VAR | 12 | 0 |
| Table 870 — Social Listening Setup | VAR | 5 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 4 | 0 |
| Table 90 — BOM Component | VAR | 4 | 0 |
| Table 900 — Assembly Header | VAR | 14 | 0 |
| Table 901 — Assembly Line | VAR | 3 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 910 — Posted Assembly Header | VAR | 3 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 7 | 1 |
| Table 99 — Item Vendor | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 10 | 0 |
| Table 99000758 — Machine Center | VAR | 5 | 0 |
| Table 99000763 — Routing Header | VAR | 11 | 0 |
| Table 99000764 — Routing Line | VAR | 19 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 3 | 0 |
| Table 99000771 — Production BOM Header | VAR | 7 | 0 |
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
| Page 30.EnablePlanningControls | MODIFIED_STANDARD | Codeunit 99000855.SetUpPlanningControls | STANDARD_UNCHANGED |
| Page 30.SetSocialListeningFactboxVisibility | MODIFIED_STANDARD | Codeunit 871.GetItemFactboxVisibility | STANDARD_UNCHANGED |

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

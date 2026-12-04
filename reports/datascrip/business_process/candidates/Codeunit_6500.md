# NAV Business Process: Codeunit 6500

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 6500`
- Maximum call depth: `2`
- Procedures discovered: `176`
- CALL edges: `191`
- Procedures with condition analysis: `176`
- Table metadata loaded: `147`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 176 |
| Call edges | 191 |
| Tables referenced | 184 |
| Unresolved call targets | 0 |
| Table usage READ | 2366 |
| Table usage REF | 538 |
| Table usage RELATION | 290 |
| Table usage SOURCE | 1 |
| Table usage VAR | 1494 |
| Table usage WRITE | 245 |
| Source effect commit | 1 |
| Source effect error | 20 |
| Source effect exit | 206 |
| Source effect message | 2 |
| Source effect object_run | 7 |
| Source effect record_calculation | 6 |
| Source effect record_filter | 449 |
| Source effect record_lookup | 70 |
| Source effect record_validation | 49 |
| Source effect record_write | 121 |

## 3. Procedure call paths

### Codeunit 6500.AddTempRecordToSet

- Depth: 0
- Call path: Codeunit 6500.AddTempRecordToSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923958` — `TempItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923959` — `TempItemLedgEntry.SETRANGE("Serial No.",TempItemLedgEntry2."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923960` — `TempItemLedgEntry.SETRANGE("Lot No.",TempItemLedgEntry2."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923961` — `TempItemLedgEntry.SETRANGE("Warranty Date",TempItemLedgEntry2."Warranty Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923962` — `TempItemLedgEntry.SETRANGE("Expiration Date",TempItemLedgEntry2."Expiration Date");`
- **record_write** — IF (TempItemLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923967` — `TempItemLedgEntry.MODIFY;`
- **record_write** — IF (TempItemLedgEntry.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923969` — `TempItemLedgEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923971` — `TempItemLedgEntry.RESET;`

---

### Codeunit 6500.AdjustQuantityRounding

- Depth: 0
- Call path: Codeunit 6500.AdjustQuantityRounding
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.CalcWhseItemTrkgLine

- Depth: 0
- Call path: Codeunit 6500.CalcWhseItemTrkgLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 1 |
| Table 5407 | REF | 1 |
| Table 7319 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 7326 | REF | 1 |
| Table 7332 | REF | 1 |
| Table 7334 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924613` — `WhseItemTrkgLine.CALCFIELDS("Put-away Qty. (Base)","Pick Qty. (Base)");`
- **record_validation** — IF (NOT Registering) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924621-2924622` — `WhseItemTrkgLine.VALIDATE("Quantity Handled (Base)",
          WhseActivQtyBase + WhseItemTrkgLine."Qty. Registered (Base)")`
- **record_validation** — IF (NOT Registering) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924624-2924625` — `WhseItemTrkgLine.VALIDATE("Quantity Handled (Base)",
          WhseItemTrkgLine."Qty. Registered (Base)");`
- **record_validation** — IF (WhseItemTrkgLine."Quantity (Base)" >= WhseItemTrkgLine."Quantity Handled (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924628-2924629` — `WhseItemTrkgLine.VALIDATE("Qty. to Handle (Base)",
          WhseItemTrkgLine."Quantity (Base)" - WhseItemTrkgLine."Quantity Handled (Base)");`

---

### Codeunit 6500.CallItemTrackingEntryForm

- Depth: 0
- Call path: Codeunit 6500.CallItemTrackingEntryForm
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

### Codeunit 6500.CallPostedItemTrackingForm

- Depth: 0
- Call path: Codeunit 6500.CallPostedItemTrackingForm
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **object_run** — IF (NOT TempItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923560` — `PAGE.RUNMODAL(PAGE::"Posted Item Tracking Lines",TempItemLedgEntry);`
- **exit** — IF (NOT TempItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923561` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923563` — `EXIT(FALSE);`

---

### Codeunit 6500.CallPostedItemTrackingForm2

- Depth: 0
- Call path: Codeunit 6500.CallPostedItemTrackingForm2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6507 | READ | 6 |
| Table 111 | REF | 1 |
| Table 121 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5745 | REF | 1 |
| Table 5747 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923589` — `ItemEntryRelation.SETCURRENTKEY("Order No.","Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923590` — `ItemEntryRelation.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923591` — `ItemEntryRelation.SETRANGE("Order No.",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923592` — `ItemEntryRelation.SETRANGE("Order Line No.",RefNo);`
- **record_lookup** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923595-2923596` — `REPEAT
          ItemLedgEntry.GET(ItemEntryRelation."Item Entry No.");`
- **object_run** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923600` — `PAGE.RUNMODAL(PAGE::"Posted Item Tracking Lines",TempItemLedgEntry);`
- **exit** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923601` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923603` — `EXIT(FALSE);`

---

### Codeunit 6500.CallPostedItemTrackingForm3

- Depth: 0
- Call path: Codeunit 6500.CallPostedItemTrackingForm3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **object_run** — IF (NOT TempItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923614` — `PAGE.RUNMODAL(PAGE::"Posted Item Tracking Lines",TempItemLedgEntry);`
- **exit** — IF (NOT TempItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923615` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923617` — `EXIT(FALSE);`

---

### Codeunit 6500.CallPostedItemTrackingForm4

- Depth: 0
- Call path: Codeunit 6500.CallPostedItemTrackingForm4
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 10 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923628-2923629` — `ItemLedgEntry.SETCURRENTKEY("Order Type","Order No.","Order Line No.",
        "Entry Type","Prod. Order Comp. Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923631` — `ItemLedgEntry.SETRANGE("Order Type",ItemLedgEntry."Order Type"::Production);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923632` — `ItemLedgEntry.SETRANGE("Order No.",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923633` — `ItemLedgEntry.SETRANGE("Order Line No.",ProdOrderLine);`
- **record_filter** — CASE (Type) = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923638` — `ItemLedgEntry.SETRANGE("Entry Type",ItemLedgEntry."Entry Type"::Output);`
- **record_filter** — CASE (Type) = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923639` — `ItemLedgEntry.SETRANGE("Prod. Order Comp. Line No.",0);`
- **record_filter** — CASE (Type) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923643` — `ItemLedgEntry.SETRANGE("Entry Type",ItemLedgEntry."Entry Type"::Consumption);`
- **record_filter** — CASE (Type) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923644` — `ItemLedgEntry.SETRANGE("Prod. Order Comp. Line No.",RefNo);`
- **exit** — CASE (Type) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923647` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923654` — `TempItemLedgEntry.INSERT;`
- **exit** — IF (TempItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923659` — `EXIT(FALSE);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923661` — `PAGE.RUNMODAL(PAGE::"Posted Item Tracking Lines",TempItemLedgEntry);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923662` — `EXIT(TRUE);`

---

### Codeunit 6500.CheckItemTrkgInfBeforePost

- Depth: 0
- Call path: Codeunit 6500.CheckItemTrkgInfBeforePost
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — IF (TempGlobalWhseItemTrkgLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926533` — `TempItemLotInfo.DELETEALL;`
- **error** — IF (ErrorFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926574` — `ERROR(ErrMsgTxt);`

---

### Codeunit 6500.CheckWhseItemTrkg

- Depth: 0
- Call path: Codeunit 6500.CheckWhseItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 24

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 11 |
| Table 6550 | READ | 15 |
| Table 5407 | REF | 3 |
| Table 6550 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925165-2925167` — `SourceItemTrkgLine.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925168` — `SourceItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925169` — `SourceItemTrkgLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925170` — `SourceItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925171` — `SourceItemTrkgLine.SETRANGE("Source Batch Name",'');`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925173` — `SourceItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925174` — `SourceItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925176` — `SourceItemTrkgLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925177` — `SourceItemTrkgLine.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — IF (SourceItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925180-2925185` — `REPEAT
            IF (SourceItemTrkgLine."Serial No." <> '') OR
               (SourceItemTrkgLine."Lot No." <> '')
            THEN BEGIN
              TempWhseItemTrkgLine.SETCURRENTKEY(
                "Source ID","Source Type","Source Subtype","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925186` — `TempWhseItemTrkgLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925187` — `TempWhseItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925188` — `TempWhseItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925189` — `TempWhseItemTrkgLine.SETRANGE("Serial No.",SourceItemTrkgLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925190` — `TempWhseItemTrkgLine.SETRANGE("Lot No.",SourceItemTrkgLine."Lot No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925192` — `TempWhseItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925193` — `TempWhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925195` — `TempWhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925196` — `TempWhseItemTrkgLine.SETRANGE("Source Prod. Order Line",0);`
- **record_write** — IF (TempWhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925200` — `TempWhseItemTrkgLine.DELETE`
- **record_write** — IF (TempWhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925229` — `WhseItemTrackingLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925234` — `TempWhseItemTrkgLine.RESET;`
- **record_lookup** — IF (TempWhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925236-2925241` — `REPEAT
            IF ((TempWhseItemTrkgLine."Serial No." <> '') OR
                (TempWhseItemTrkgLine."Lot No." <> '')) AND
               (TempWhseItemTrkgLine."Quantity Handled (Base)" = 0)
            THEN BEGIN
              WhseItemTrackingLine.GET(TempWhseItemTrkgLine."Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925242` — `WhseItemTrackingLine.DELETE;`

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 0
- Call path: Codeunit 6500.CheckWhseItemTrkgSetup
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924848` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN → IF (ItemTrackingCode.Code <> Item."Item Tracking Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924851` — `ItemTrackingCode.GET(Item."Item Tracking Code");`
- **error** — IF (NOT (SNRequired OR LNRequired) AND ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924856` — `ERROR(Text005,Item.FIELDCAPTION("No."),ItemNo);`

---

### Codeunit 6500.CollectItemEntryRelation

- Depth: 0
- Call path: Codeunit 6500.CollectItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6507 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923928` — `TempItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923929` — `TempItemLedgEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923930` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923931` — `ItemEntryRelation.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923932` — `ItemEntryRelation.SETRANGE("Source Subtype",SourceSubtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923933` — `ItemEntryRelation.SETRANGE("Source ID",SourceID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923934` — `ItemEntryRelation.SETRANGE("Source Batch Name",SourceBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923935` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",SourceProdOrderLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923936` — `ItemEntryRelation.SETRANGE("Source Ref. No.",SourceRefNo);`
- **record_lookup** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923938-2923939` — `REPEAT
          ItemLedgEntry.GET(ItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923941` — `TempItemLedgEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923944` — `EXIT(Quantity = TotalQty);`

---

### Codeunit 6500.CollectItemTrkgInfWhseJnlLine

- Depth: 0
- Call path: Codeunit 6500.CollectItemTrkgInfWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 11 |
| Table 7311 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926498-2926505` — `WhseItemTrkgLinLocal.SETCURRENTKEY(
        "Source ID",
        "Source Type",
        "Source Subtype",
        "Source Batch Name",
        "Source Prod. Order Line",
        "Source Ref. No.",
        "Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926506` — `WhseItemTrkgLinLocal.SETRANGE("Source ID",WhseJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926507` — `WhseItemTrkgLinLocal.SETRANGE("Source Type",DATABASE::"Warehouse Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926508` — `WhseItemTrkgLinLocal.SETRANGE("Source Batch Name",WhseJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926509` — `WhseItemTrkgLinLocal.SETRANGE("Source Ref. No.",WhseJnlLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926510` — `WhseItemTrkgLinLocal.SETRANGE("Location Code",WhseJnlLine."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926511` — `WhseItemTrkgLinLocal.SETRANGE("Item No.",WhseJnlLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926512` — `WhseItemTrkgLinLocal.SETRANGE("Variant Code",WhseJnlLine."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926513` — `WhseItemTrkgLinLocal.SETRANGE("Qty. per Unit of Measure",WhseJnlLine."Qty. per Unit of Measure");`

---

### Codeunit 6500.CollectItemTrkgPerPstdDocLine

- Depth: 0
- Call path: Codeunit 6500.CollectItemTrkgPerPstdDocLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926204` — `TempItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926205` — `TempItemLedgEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926213` — `TempItemLedgEntry.RESET;`

---

### Codeunit 6500.ComposeRowID

- Depth: 0
- Call path: Codeunit 6500.ComposeRowID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923549` — `EXIT(STRSUBSTNO('"%1";"%2";"%3";"%4";"%5";"%6"',Type,Subtype,StrArray[1],StrArray[2],ProdOrderLine,RefNo));`

---

### Codeunit 6500.CopyHandledItemTrkgToInvLine

- Depth: 0
- Call path: Codeunit 6500.CopyHandledItemTrkgToInvLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 1 |
| Table 6507 | READ | 12 |
| Table 111 | REF | 1 |
| Table 6661 | REF | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (FromSalesLine.Type <> FromSalesLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923771` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923773` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923774` — `ItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923775` — `ItemEntryRelation.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923776` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923781` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Sales Shipment Line");`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923782` — `ItemEntryRelation.SETRANGE("Source ID",ToSalesInvLine."Shipment No.");`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923783` — `ItemEntryRelation.SETRANGE("Source Ref. No.",ToSalesInvLine."Shipment Line No.");`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923787` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Return Receipt Line");`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923788` — `ItemEntryRelation.SETRANGE("Source ID",ToSalesInvLine."Return Receipt No.");`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923789` — `ItemEntryRelation.SETRANGE("Source Ref. No.",ToSalesInvLine."Return Receipt Line No.");`
- **record_validation** — CASE (ToSalesInvLine."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923792` — `ToSalesInvLine.FIELDERROR("Document Type",FORMAT(ToSalesInvLine."Document Type"));`
- **exit** — IF (NOT ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923796` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923798-2923799` — `REPEAT
        TrackingSpecification.GET(ItemEntryRelation."Item Entry No.");`
- **record_validation** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923809` — `ReservEntry.VALIDATE("Quantity (Base)",QtyBase);`
- **record_write** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923812` — `ReservEntry.INSERT;`

---

### Codeunit 6500.CopyHandledItemTrkgToInvLine2

- Depth: 0
- Call path: Codeunit 6500.CopyHandledItemTrkgToInvLine2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 1 |
| Table 6507 | READ | 12 |
| Table 121 | REF | 1 |
| Table 6651 | REF | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (FromPurchLine.Type <> FromPurchLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923826` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923828` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923829` — `ItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923830` — `ItemEntryRelation.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923831` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923836` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Purch. Rcpt. Line");`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923837` — `ItemEntryRelation.SETRANGE("Source ID",ToPurchInvLine."Receipt No.");`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923838` — `ItemEntryRelation.SETRANGE("Source Ref. No.",ToPurchInvLine."Receipt Line No.");`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923842` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Return Shipment Line");`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923843` — `ItemEntryRelation.SETRANGE("Source ID",ToPurchInvLine."Return Shipment No.");`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923844` — `ItemEntryRelation.SETRANGE("Source Ref. No.",ToPurchInvLine."Return Shipment Line No.");`
- **record_validation** — CASE (ToPurchInvLine."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923847` — `ToPurchInvLine.FIELDERROR("Document Type",FORMAT(ToPurchInvLine."Document Type"));`
- **exit** — IF (NOT ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923851` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923853-2923854` — `REPEAT
        TrackingSpecification.GET(ItemEntryRelation."Item Entry No.");`
- **record_validation** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923864` — `ReservEntry.VALIDATE("Quantity (Base)",QtyBase);`
- **record_write** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923867` — `ReservEntry.INSERT;`

---

### Codeunit 6500.CopyHandledItemTrkgToServLine

- Depth: 0
- Call path: Codeunit 6500.CopyHandledItemTrkgToServLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 1 |
| Table 6507 | READ | 9 |
| Table 5991 | REF | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (FromServLine.Type <> FromServLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923881` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923883` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923884` — `ItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923885` — `ItemEntryRelation.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923886` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — CASE (ToServLine."Document Type") = ToServLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923891` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Service Shipment Line");`
- **record_filter** — CASE (ToServLine."Document Type") = ToServLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923892` — `ItemEntryRelation.SETRANGE("Source ID",ToServLine."Shipment No.");`
- **record_filter** — CASE (ToServLine."Document Type") = ToServLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923893` — `ItemEntryRelation.SETRANGE("Source Ref. No.",ToServLine."Shipment Line No.");`
- **record_validation** — CASE (ToServLine."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923896` — `ToServLine.FIELDERROR("Document Type",FORMAT(ToServLine."Document Type"));`
- **exit** — IF (NOT ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923900` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923902-2923903` — `REPEAT
        TrackingSpecification.GET(ItemEntryRelation."Item Entry No.");`
- **record_validation** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923913` — `ReservEntry.VALIDATE("Quantity (Base)",QtyBase);`
- **record_write** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923916` — `ReservEntry.INSERT;`

---

### Codeunit 6500.CopyInfoComment

- Depth: 0
- Call path: Codeunit 6500.CopyInfoComment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6506 | READ | 12 |
| Table 6506 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (SerialLotNo = NewSerialLotNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925302` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925304` — `ItemTrackingComment1.SETRANGE(Type,InfoType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925305` — `ItemTrackingComment1.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925306` — `ItemTrackingComment1.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925307` — `ItemTrackingComment1.SETRANGE("Serial/Lot No.",NewSerialLotNo);`
- **record_write** — IF (NOT ItemTrackingComment1.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925310` — `ItemTrackingComment1.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925312` — `ItemTrackingComment.SETRANGE(Type,InfoType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925313` — `ItemTrackingComment.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925314` — `ItemTrackingComment.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925315` — `ItemTrackingComment.SETRANGE("Serial/Lot No.",SerialLotNo);`
- **exit** — IF (ItemTrackingComment.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925318` — `EXIT;`
- **record_write** — IF (ItemTrackingComment.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925324` — `ItemTrackingComment1.INSERT;`

---

### Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn

- Depth: 0
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 39 | REF | 1 |
| Table 337 | WRITE | 1 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR
         (ToPurchLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926098` — `EXIT;`
- **record_validation** — IF (ToPurchLine."Job No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926151` — `ReservEntry.VALIDATE("Quantity (Base)","Remaining Quantity" * SignFactor)`
- **record_lookup** — IF (ToPurchLine."Job No." = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926153` — `ItemLedgEntry.GET("Entry No.");`
- **record_validation** — IF (ToPurchLine."Job No." = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926154` — `ReservEntry.VALIDATE("Quantity (Base)",ABS(ItemLedgEntry.Quantity) * SignFactor);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926183` — `ReservEntry.INSERT;`
- **record_validation** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926190-2926192` — `ToPurchLine.VALIDATE(
              "Unit Cost (LCY)",
              ABS(TotalCostLCY / ItemLedgEntryQty) * ToPurchLine."Qty. per Unit of Measure");`
- **record_write** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926197` — `ToPurchLine.MODIFY;`

---

### Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn

- Depth: 0
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |
| Table 337 | WRITE | 1 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR
         (ToSalesLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925994` — `EXIT;`
- **record_validation** — IF (FillExactCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926034` — `ReservEntry.VALIDATE("Quantity (Base)","Shipped Qty. Not Returned" * SignFactor)`
- **record_validation** — IF (FillExactCostRevLink) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926036` — `ReservEntry.VALIDATE("Quantity (Base)",Quantity * SignFactor);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926064` — `ReservEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926066` — `TempReservEntry.INSERT;`
- **record_validation** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926071-2926073` — `ToSalesLine.VALIDATE(
              "Unit Cost (LCY)",
              ABS(TotalCostLCY / ItemLedgEntryQty) * ToSalesLine."Qty. per Unit of Measure");`
- **record_write** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926078` — `ToSalesLine.MODIFY;`

---

### Codeunit 6500.CopyItemTracking

- Depth: 0
- Call path: Codeunit 6500.CopyItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.CopyItemTracking2

- Depth: 0
- Call path: Codeunit 6500.CopyItemTracking2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.CopyItemTracking3

- Depth: 0
- Call path: Codeunit 6500.CopyItemTracking3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (SkipReservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923729` — `ReservEntry.SETFILTER("Reservation Status",'<>%1',ReservEntry."Reservation Status"::Reservation);`
- **record_write** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923745` — `TempReservEntry.INSERT;`
- **record_filter** — IF (TempReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923752` — `ReservEntry1.RESET;`
- **record_write** — IF (TempReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923756` — `ReservEntry1.INSERT;`

---

### Codeunit 6500.CopyLotNoInformation

- Depth: 0
- Call path: Codeunit 6500.CopyLotNoInformation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6505 | READ | 1 |
| Table 6505 | WRITE | 2 |

**Source-level effects by branch**

- **error** — IF (NewLotNoInfo.GET(LotNoInfo."Item No.",LotNoInfo."Variant Code",NewLotNo)) THEN → IF (NOT CONFIRM(text008,FALSE,LotNoInfo.TABLECAPTION,LotNoInfo.FIELDCAPTION("Lot No."),NewLotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925255` — `ERROR('');`
- **record_write** — IF (NewLotNoInfo.GET(LotNoInfo."Item No.",LotNoInfo."Variant Code",NewLotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925257` — `NewLotNoInfo.MODIFY;`
- **record_write** — IF (NewLotNoInfo.GET(LotNoInfo."Item No.",LotNoInfo."Variant Code",NewLotNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925261` — `NewLotNoInfo.INSERT;`

---

### Codeunit 6500.CopySerialNoInformation

- Depth: 0
- Call path: Codeunit 6500.CopySerialNoInformation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6504 | READ | 1 |
| Table 6504 | WRITE | 2 |

**Source-level effects by branch**

- **error** — IF (NewSerialNoInfo.GET(SerialNoInfo."Item No.",SerialNoInfo."Variant Code",NewSerialNo)) THEN → IF (NOT CONFIRM(text008,FALSE,SerialNoInfo.TABLECAPTION,SerialNoInfo.FIELDCAPTION("Serial No."),NewSerialNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925279` — `ERROR('');`
- **record_write** — IF (NewSerialNoInfo.GET(SerialNoInfo."Item No.",SerialNoInfo."Variant Code",NewSerialNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925281` — `NewSerialNoInfo.MODIFY;`
- **record_write** — IF (NewSerialNoInfo.GET(SerialNoInfo."Item No.",SerialNoInfo."Variant Code",NewSerialNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925285` — `NewSerialNoInfo.INSERT;`

---

### Codeunit 6500.CreateTrackingSpecification

- Depth: 0
- Call path: Codeunit 6500.CreateTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.CreateWhseItemTrkgBatch

- Depth: 0
- Call path: Codeunit 6500.CreateWhseItemTrkgBatch
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 11 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924494-2924497` — `WITH WhseWkshLine DO BEGIN
        SourceItemTrackingLine.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924498` — `SourceItemTrackingLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924499` — `SourceItemTrackingLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924500` — `SourceItemTrackingLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924501` — `SourceItemTrackingLine.SETRANGE("Source Batch Name",'');`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924505` — `SourceItemTrackingLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924506` — `SourceItemTrackingLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — CASE (SourceType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924509` — `SourceItemTrackingLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — CASE (SourceType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924510` — `SourceItemTrackingLine.SETRANGE("Source Prod. Order Line",0);`

---

### Codeunit 6500.CreateWhseItemTrkgForReceipt

- Depth: 0
- Call path: Codeunit 6500.CreateWhseItemTrkgForReceipt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6509 | READ | 7 |
| Table 6550 | READ | 1 |
| Table 7319 | REF | 2 |
| Table 6550 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924447-2924448` — `WITH WhseWkshLine DO BEGIN
        WhseItemTrackingLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924452-2924453` — `WhseItemEntryRelation.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924454` — `WhseItemEntryRelation.SETRANGE("Source ID","Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924455` — `WhseItemEntryRelation.SETRANGE("Source Type",DATABASE::"Posted Whse. Receipt Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924456` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924457` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.","Whse. Document Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924471` — `ItemLedgEntry.GET(WhseItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924481` — `WhseItemTrackingLine.INSERT;`

---

### Codeunit 6500.CreateWhseItemTrkgForResEntry

- Depth: 0
- Call path: Codeunit 6500.CreateWhseItemTrkgForResEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 1 |
| Table 5407 | REF | 1 |
| Table 7319 | REF | 2 |
| Table 7321 | REF | 2 |
| Table 901 | REF | 2 |
| Table 6550 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::Reservation) OR
              IsResEntryReservedAgainstInventory(SourceItemTrackingLine))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924530` — `EXIT;`
- **exit** — IF ((SourceItemTrackingLine."Serial No." = '') AND
         (SourceItemTrackingLine."Lot No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924535` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924590` — `WhseItemTrackingLine.INSERT;`

---

### Codeunit 6500.DecomposeRowID

- Depth: 0
- Call path: Codeunit 6500.DecomposeRowID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.DeleteItemEntryRelation

- Depth: 0
- Call path: Codeunit 6500.DeleteItemEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6507 | READ | 8 |
| Table 6507 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924035` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924036` — `ItemEntryRelation.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924037` — `ItemEntryRelation.SETRANGE("Source Subtype",SourceSubtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924038` — `ItemEntryRelation.SETRANGE("Source ID",SourceID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924039` — `ItemEntryRelation.SETRANGE("Source Batch Name",SourceBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924040` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",SourceProdOrderLine);`
- **record_filter** — IF (NOT DeleteAllDocLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924042` — `ItemEntryRelation.SETRANGE("Source Ref. No.",SourceRefNo);`
- **record_write** — IF (NOT ItemEntryRelation.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924044` — `ItemEntryRelation.DELETEALL;`

---

### Codeunit 6500.DeleteRelatedTrkgSpecification

- Depth: 0
- Call path: Codeunit 6500.DeleteRelatedTrkgSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 1 |
| Table 336 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923098` — `TrackingSpecification.SETCURRENTKEY("Source ID");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923101` — `TrackingSpecification.DELETEALL;`

---

### Codeunit 6500.DeleteValueEntryRelation

- Depth: 0
- Call path: Codeunit 6500.DeleteValueEntryRelation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6508 | READ | 3 |
| Table 6508 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924051` — `ValueEntryRelation.SETCURRENTKEY("Source RowId");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924052` — `ValueEntryRelation.SETRANGE("Source RowId",RowID);`
- **record_write** — IF (NOT ValueEntryRelation.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924054` — `ValueEntryRelation.DELETEALL;`

---

### Codeunit 6500.DeleteWhseItemTrkgLines

- Depth: 0
- Call path: Codeunit 6500.DeleteWhseItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | REF | 1 |

---

### Codeunit 6500.ExistingExpirationDate

- Depth: 0
- Call path: Codeunit 6500.ExistingExpirationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925358` — `EXIT;`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925365` — `ItemLedgEntry.SETFILTER("Expiration Date",'<>%1',ItemLedgEntry."Expiration Date");`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925366` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **error** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN → IF (NOT ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925368` — `ERROR(Text007,LotNo);`

---

### Codeunit 6500.ExistingExpirationDateAndQty

- Depth: 0
- Call path: Codeunit 6500.ExistingExpirationDateAndQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925378` — `EXIT;`

---

### Codeunit 6500.ExistingWarrantyDate

- Depth: 0
- Call path: Codeunit 6500.ExistingWarrantyDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925392` — `EXIT;`

---

### Codeunit 6500.FillTrackingSpecBuffer

- Depth: 0
- Call path: Codeunit 6500.FillTrackingSpecBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925870` — `TempTrackingSpecBuffer.RESET;`
- **record_write** — IF (ItemTrackingExistsInBuffer(TempTrackingSpecBuffer,Type,Subtype,ID,BatchName,ProdOrderLine,RefNo,LN,SN)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925876` — `TempTrackingSpecBuffer.MODIFY;`
- **record_write** — IF (ItemTrackingExistsInBuffer(TempTrackingSpecBuffer,Type,Subtype,ID,BatchName,ProdOrderLine,RefNo,LN,SN)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925883` — `TempTrackingSpecBuffer.INSERT;`

---

### Codeunit 6500.FillTrackingSpecBufferFromILE

- Depth: 0
- Call path: Codeunit 6500.FillTrackingSpecBufferFromILE
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.FilterReservEntries

- Depth: 0
- Call path: Codeunit 6500.FilterReservEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925904-2925905` — `ReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name",
        "Source Prod. Order Line","Reservation Status","Shipment Date","Expected Receipt Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925906` — `ReservEntry.SETRANGE("Source ID",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925907` — `ReservEntry.SETRANGE("Source Ref. No.",RefNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925908` — `ReservEntry.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925909` — `ReservEntry.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925910` — `ReservEntry.SETRANGE("Source Batch Name",BatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925911` — `ReservEntry.SETRANGE("Source Prod. Order Line",ProdOrderLine);`

---

### Codeunit 6500.FilterTrackingEntries

- Depth: 0
- Call path: Codeunit 6500.FilterTrackingEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925918-2925919` — `TrackingSpec.SETCURRENTKEY("Source ID","Source Type","Source Subtype","Source Batch Name",
        "Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925920` — `TrackingSpec.SETRANGE("Source ID",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925921` — `TrackingSpec.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925922` — `TrackingSpec.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925923` — `TrackingSpec.SETRANGE("Source Batch Name",BatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925924` — `TrackingSpec.SETRANGE("Source Prod. Order Line",ProdOrderLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925925` — `TrackingSpec.SETRANGE("Source Ref. No.",RefNo);`

---

### Codeunit 6500.FindInInventory

- Depth: 0
- Call path: Codeunit 6500.FindInInventory
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924061` — `ItemLedgerEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924062` — `ItemLedgerEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924063` — `ItemLedgerEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924064` — `ItemLedgerEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924065` — `ItemLedgerEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924066` — `ItemLedgerEntry.SETRANGE(Positive,TRUE);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924068` — `ItemLedgerEntry.SETRANGE("Serial No.",SerialNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924069` — `EXIT(ItemLedgerEntry.FINDFIRST);`

---

### Codeunit 6500.FindItemEntries

- Depth: 0
- Call path: Codeunit 6500.FindItemEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.FindReservEntries

- Depth: 0
- Call path: Codeunit 6500.FindReservEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

---

### Codeunit 6500.FindTrackingEntries

- Depth: 0
- Call path: Codeunit 6500.FindTrackingEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 2 |

---

### Codeunit 6500.FindValueEntries

- Depth: 0
- Call path: Codeunit 6500.FindValueEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.GetItemTrackingSettings

- Depth: 0
- Call path: Codeunit 6500.GetItemTrackingSettings
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (ItemTrackingCode.Code = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923113` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923115` — `ItemTrackingCode.GET(ItemTrackingCode.Code);`

---

### Codeunit 6500.GetLotSNDataSet

- Depth: 0
- Call path: Codeunit 6500.GetLotSNDataSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925331` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925332` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive,"Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925334` — `ItemLedgEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925335` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925336` — `ItemLedgEntry.SETRANGE("Variant Code",Variant);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925338` — `ItemLedgEntry.SETRANGE("Lot No.",LotNo)`
- **record_filter** — IF (LotNo <> '') ELSE → IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925341` — `ItemLedgEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925342` — `ItemLedgEntry.SETRANGE(Positive,TRUE);`
- **exit** — IF (NOT ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925345` — `EXIT(ItemLedgEntry.FINDLAST);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925347` — `ItemLedgEntry.SETRANGE(Open);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925348` — `EXIT(ItemLedgEntry.FINDLAST);`

---

### Codeunit 6500.GetWhseExpirationDate

- Depth: 0
- Call path: Codeunit 6500.GetWhseExpirationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (EntriesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925478` — `EXIT(TRUE);`
- **exit** — IF (EntriesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925482` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925485` — `EXIT(FALSE);`

---

### Codeunit 6500.GetWhseWarrantyDate

- Depth: 0
- Call path: Codeunit 6500.GetWhseWarrantyDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (EntriesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925494` — `EXIT(TRUE);`
- **exit** — IF (EntriesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925498` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925501` — `EXIT(FALSE);`

---

### Codeunit 6500.InitCollectItemTrkgInformation

- Depth: 0
- Call path: Codeunit 6500.InitCollectItemTrkgInformation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926490` — `TempGlobalWhseItemTrkgLine.DELETEALL;`

---

### Codeunit 6500.InitItemTrkgForTempWkshLine

- Depth: 0
- Call path: Codeunit 6500.InitItemTrkgForTempWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.InitTrackingSpecBuffer

- Depth: 0
- Call path: Codeunit 6500.InitTrackingSpecBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.InitTrackingSpecification

- Depth: 0
- Call path: Codeunit 6500.InitTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 11 |
| Table 7319 | READ | 3 |
| Table 5407 | REF | 3 |
| Table 7319 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 901 | REF | 2 |
| Table 6550 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924391-2924393` — `WITH WhseWkshLine DO BEGIN
        IF "Whse. Document Type" = "Whse. Document Type"::Receipt THEN BEGIN
          PostedWhseReceiptLine.SETRANGE("No.","Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924400-2924401` — `WhseItemTrkgLine.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924403` — `WhseItemTrkgLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924405` — `WhseItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924406` — `WhseItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924407` — `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924408` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924410` — `WhseItemTrkgLine.SETRANGE("Source ID","Whse. Document No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924411` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Whse. Document Line No.");`
- **record_write** — IF (WhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924418` — `WhseItemTrkgLine.MODIFY;`
- **record_write** — IF (WhseItemTrkgLine.FINDSET) THEN → IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924421` — `TempWhseItemTrkgLine.INSERT;`

---

### Codeunit 6500.InitWhseWkshLine

- Depth: 0
- Call path: Codeunit 6500.InitWhseWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.InsertTrackingSpecification

- Depth: 0
- Call path: Codeunit 6500.InsertTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 1 |
| Table 336 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923091` — `TrackingSpecification.INSERT;`

---

### Codeunit 6500.InsertWhseItemTrkgLines

- Depth: 0
- Call path: Codeunit 6500.InsertWhseItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6509 | READ | 7 |
| Table 6550 | READ | 10 |
| Table 6550 | WRITE | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924690-2924691` — `WITH PostedWhseReceiptLine DO BEGIN
        WhseItemEntryRelation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924692-2924693` — `WhseItemEntryRelation.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924694` — `WhseItemEntryRelation.SETRANGE("Source ID","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924695` — `WhseItemEntryRelation.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924696` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924697` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.","Line No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924699` — `WhseItemTrkgLine.SETCURRENTKEY("Source ID","Source Type","Source Subtype");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924700` — `WhseItemTrkgLine.SETRANGE("Source ID","No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924701` — `WhseItemTrkgLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924702` — `WhseItemTrkgLine.SETRANGE("Source Subtype",0);`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924703` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Line No.");`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924704` — `WhseItemTrkgLine.DELETEALL;`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924705` — `WhseItemTrkgLine.SETCURRENTKEY("Serial No.","Lot No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924706-2924707` — `REPEAT
            WhseItemTrkgLine.SETRANGE("Serial No.",WhseItemEntryRelation."Serial No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924708` — `WhseItemTrkgLine.SETRANGE("Lot No.",WhseItemEntryRelation."Lot No.");`
- **record_lookup** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924709` — `ItemLedgEntry.GET(WhseItemEntryRelation."Item Entry No.");`
- **record_validation** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924733` — `WhseItemTrkgLine.VALIDATE("Quantity (Base)",ItemLedgEntry.Quantity);`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924734` — `WhseItemTrkgLine.INSERT;`
- **record_validation** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924736` — `WhseItemTrkgLine.VALIDATE("Quantity (Base)",WhseItemTrkgLine."Quantity (Base)" + ItemLedgEntry.Quantity);`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924739` — `WhseItemTrkgLine.MODIFY;`

---

### Codeunit 6500.IsOrderNetworkEntity

- Depth: 0
- Call path: Codeunit 6500.IsOrderNetworkEntity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (Type) = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924011` — `EXIT(Subtype IN [1,5]);`
- **exit** — CASE (Type) = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924013` — `EXIT(Subtype IN [1,5]);`
- **exit** — CASE (Type) = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924015` — `EXIT(Subtype IN [2,3]);`
- **exit** — CASE (Type) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924017` — `EXIT(Subtype IN [2,3]);`
- **exit** — CASE (Type) = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924019` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924021` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924023` — `EXIT(TRUE);`
- **exit** — CASE (Type) = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924025` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924027` — `EXIT(FALSE);`

---

### Codeunit 6500.IsResEntryReservedAgainstATO

- Depth: 0
- Call path: Codeunit 6500.IsResEntryReservedAgainstATO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 37 | READ | 1 |
| Table 37 | REF | 1 |
| Table 900 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF ((ReservationEntry."Source Type" <> DATABASE::"Sales Line") OR
         (ReservationEntry."Source Subtype" <> SalesLine."Document Type"::Order) OR
         (NOT SalesLine.GET(ReservationEntry."Source Subtype",ReservationEntry."Source ID",ReservationEntry."Source Ref. No.")) OR
         (NOT AssembleToOrderLink.AsmExistsForSalesLine(SalesLine))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923459` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923461` — `ReservationEntry2.GET(ReservationEntry."Entry No.",NOT ReservationEntry.Positive);`
- **exit** — IF ((ReservationEntry2."Source Type" <> DATABASE::"Assembly Header") OR
         (ReservationEntry2."Source Subtype" <> AssembleToOrderLink."Assembly Document Type") OR
         (ReservationEntry2."Source ID" <> AssembleToOrderLink."Assembly Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923466` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923468` — `EXIT(TRUE);`

---

### Codeunit 6500.IsResEntryReservedAgainstInventory

- Depth: 0
- Call path: Codeunit 6500.IsResEntryReservedAgainstInventory
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 32 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF ((ReservationEntry."Reservation Status" <> ReservationEntry."Reservation Status"::Reservation) OR
         ReservationEntry.Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923439` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923441` — `ReservationEntry2.GET(ReservationEntry."Entry No.",NOT ReservationEntry.Positive);`
- **exit** — IF (ReservationEntry2."Source Type" = DATABASE::"Item Ledger Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923443` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923445` — `EXIT(IsResEntryReservedAgainstATO(ReservationEntry));`

---

### Codeunit 6500.ItemTrackingExistsInBuffer

- Depth: 0
- Call path: Codeunit 6500.ItemTrackingExistsInBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925827-2925828` — `TempTrackingSpecBuffer.SETCURRENTKEY("Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925829` — `TempTrackingSpecBuffer.SETRANGE("Source ID",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925830` — `TempTrackingSpecBuffer.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925831` — `TempTrackingSpecBuffer.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925832` — `TempTrackingSpecBuffer.SETRANGE("Source Batch Name",BatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925833` — `TempTrackingSpecBuffer.SETRANGE("Source Prod. Order Line",ProdOrderLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925834` — `TempTrackingSpecBuffer.SETRANGE("Source Ref. No.",RefNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925835` — `TempTrackingSpecBuffer.SETRANGE("Serial No.",SN);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925836` — `TempTrackingSpecBuffer.SETRANGE("Lot No.",LN);`
- **record_lookup** — IF (NOT TempTrackingSpecBuffer.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925839` — `TempTrackingSpecBuffer.FINDFIRST;`
- **exit** — IF (NOT TempTrackingSpecBuffer.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925840` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925842` — `EXIT(FALSE);`

---

### Codeunit 6500.ItemTrackingOption

- Depth: 0
- Call path: Codeunit 6500.ItemTrackingOption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.ItemTrkgIsManagedByWhse

- Depth: 0
- Call path: Codeunit 6500.ItemTrkgIsManagedByWhse
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 26

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 8 |
| Table 7321 | READ | 6 |
| Table 7326 | READ | 8 |
| Table 7328 | READ | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 3 |
| Table 5407 | REF | 3 |
| Table 5741 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT (Type IN [DATABASE::"Sales Line",
                       DATABASE::"Purchase Line",
                       DATABASE::"Transfer Line",
                       DATABASE::"Assembly Header",
                       DATABASE::"Assembly Line",
                       DATABASE::"Prod. Order Line",
                       DATABASE::"Prod. Order Component"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924787` — `EXIT(FALSE);`
- **exit** — IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924790` — `EXIT(FALSE);`
- **exit** — IF (NOT (SNRequired OR LNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924794` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924796-2924797` — `WhseShipmentLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924798` — `WhseShipmentLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924799` — `WhseShipmentLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924800` — `WhseShipmentLine.SETRANGE("Source No.",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924801` — `WhseShipmentLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (NOT WhseShipmentLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924803` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924805-2924806` — `WhseWkshLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924807` — `WhseWkshLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924808` — `WhseWkshLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924809` — `WhseWkshLine.SETRANGE("Source No.",ID);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924811` — `WhseWkshLine.SETRANGE("Source Line No.",ProdOrderLine);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924812` — `WhseWkshLine.SETRANGE("Source Subline No.",RefNo);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924814` — `WhseWkshLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (WhseWkshLine.FINDFIRST) THEN → IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) THEN → IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924818` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924820-2924821` — `WhseActivLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924822` — `WhseActivLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924823` — `WhseActivLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924824` — `WhseActivLine.SETRANGE("Source No.",ID);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924826` — `WhseActivLine.SETRANGE("Source Line No.",ProdOrderLine);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924827` — `WhseActivLine.SETRANGE("Source Subline No.",RefNo);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924829` — `WhseActivLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (WhseActivLine.FINDFIRST) THEN → IF (WhseActivLine."Activity Type" IN [WhseActivLine."Activity Type"::Pick,
                                             WhseActivLine."Activity Type"::"Invt. Put-away",
                                             WhseActivLine."Activity Type"::"Invt. Pick"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924835` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924837` — `EXIT(FALSE);`

---

### Codeunit 6500.ItemTrkgQtyPostedOnSource

- Depth: 0
- Call path: Codeunit 6500.ItemTrkgQtyPostedOnSource
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 10 |
| Table 337 | READ | 9 |
| Table 5741 | READ | 1 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926390-2926393` — `WITH SourceTrackingSpec DO BEGIN
        TrackingSpecification.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926395` — `TrackingSpecification.SETRANGE("Source ID","Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926396` — `TrackingSpecification.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926397` — `TrackingSpecification.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926398` — `TrackingSpecification.SETRANGE("Source Batch Name","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926399` — `TrackingSpecification.SETRANGE("Source Prod. Order Line","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926400` — `TrackingSpecification.SETRANGE("Source Ref. No.","Source Ref. No.");`
- **record_lookup** — IF (NOT TrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926402` — `TrackingSpecification.FINDSET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926408` — `ReservEntry.SETRANGE("Source ID","Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926409` — `ReservEntry.SETRANGE("Source Ref. No.","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926410` — `ReservEntry.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926411` — `ReservEntry.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926412` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926413` — `ReservEntry.SETRANGE("Source Prod. Order Line","Source Prod. Order Line");`
- **record_lookup** — IF (NOT ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926415` — `ReservEntry.FINDSET;`
- **record_lookup** — IF ("Source Type" = DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926421` — `TransferLine.GET("Source ID","Source Ref. No.");`

---

### Codeunit 6500.LookupLotSerialNoInfo

- Depth: 0
- Call path: Codeunit 6500.LookupLotSerialNoInfo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6504 | READ | 1 |
| Table 6505 | READ | 1 |

**Source-level effects by branch**

- **error** — CASE (LookupType) = LookupType::"Serial No." → IF (NOT SerialNoInfo.GET(ItemNo,Variant,LookupNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923061` — `ERROR(Text003,SerialNoInfo.FIELDCAPTION("Serial No."),LookupNo);`
- **object_run** — CASE (LookupType) = LookupType::"Serial No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923062` — `PAGE.RUNMODAL(0,SerialNoInfo);`
- **error** — CASE (LookupType) = LookupType::"Lot No." → IF (NOT LotNoInfo.GET(ItemNo,Variant,LookupNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923067` — `ERROR(Text003,LotNoInfo.FIELDCAPTION("Lot No."),LookupNo);`
- **object_run** — CASE (LookupType) = LookupType::"Lot No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923068` — `PAGE.RUNMODAL(0,LotNoInfo);`

---

### Codeunit 6500.ModifLocCode

- Depth: 0
- Call path: Codeunit 6500.ModifLocCode
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 2 |
| Table 337 | READ | 4 |
| Table 36 | READ | 1 |
| Table 6502 | READ | 1 |
| Table 337 | WRITE | 1 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN → IF ((SalesLine."Location Code" = NewLoc) AND (SalesLine.Owner = NewOwner)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926642` — `EXIT;`
- **record_filter** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926644` — `ResEntry.SETRANGE(ResEntry."Source ID",SalesLine."Document No.");`
- **record_filter** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926645` — `ResEntry.SETRANGE(ResEntry."Source Ref. No.",SalesLine."Line No.");`
- **record_filter** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926646` — `ResEntry.SETRANGE(ResEntry."Source Type",37);`
- **record_filter** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926647` — `ResEntry.SETRANGE(ResEntry."Source Subtype",5);`
- **record_write** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926648` — `ResEntry.MODIFYALL(ResEntry."Location Code",NewLoc);`
- **record_write** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926652` — `SalesLine.MODIFY(FALSE);`
- **record_write** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) ELSE → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926658` — `SalesLine.MODIFY;`
- **error** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926663` — `ERROR('the document must be open')`

---

### Codeunit 6500.ModifyTemp337SetIfTransfer

- Depth: 0
- Call path: Codeunit 6500.ModifyTemp337SetIfTransfer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 1 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925027` — `TransLine.GET(TempReservEntry."Source ID",TempReservEntry."Source Ref. No.");`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925028` — `TempReservEntry.MODIFYALL("Reservation Status",TempReservEntry."Reservation Status"::Surplus);`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925030` — `TempReservEntry.MODIFYALL("Location Code",TransLine."Transfer-from Code");`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925031` — `TempReservEntry.MODIFYALL("Expected Receipt Date",0D);`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925032` — `TempReservEntry.MODIFYALL("Shipment Date",TransLine."Shipment Date");`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925034` — `TempReservEntry.MODIFYALL("Location Code",TransLine."Transfer-to Code");`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925035` — `TempReservEntry.MODIFYALL("Expected Receipt Date",TransLine."Receipt Date");`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925036` — `TempReservEntry.MODIFYALL("Shipment Date",0D);`

---

### Codeunit 6500.RDITPurchase

- Depth: 0
- Call path: Codeunit 6500.RDITPurchase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 39 | READ | 5 |
| Table 39 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925592` — `PurchaseLine.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925593` — `PurchaseLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT PurchaseLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925595` — `PurchaseLine.FINDSET;`
- **record_lookup** — IF (NOT PurchaseLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925596-2925601` — `REPEAT
          IF (PurchaseLine.Type = PurchaseLine.Type::Item) AND
             (PurchaseLine."Quantity (Base)" <> 0)
          THEN BEGIN
            IF Item.GET(PurchaseLine."No.") THEN
              Descr := Item.Description;`

---

### Codeunit 6500.RDITSales

- Depth: 0
- Call path: Codeunit 6500.RDITSales
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 37 | READ | 5 |
| Table 37 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925617` — `SalesLine.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925618` — `SalesLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT SalesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925620` — `SalesLine.FINDSET;`
- **record_lookup** — IF (NOT SalesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925621-2925627` — `REPEAT
          IF (SalesLine.Type = SalesLine.Type::Item) AND
             (SalesLine."No." <> '') AND
             (SalesLine."Quantity (Base)" <> 0)
          THEN BEGIN
            IF Item.GET(SalesLine."No.") THEN
              Descr := Item.Description;`

---

### Codeunit 6500.RDITSalesInvoice

- Depth: 0
- Call path: Codeunit 6500.RDITSalesInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 113 | READ | 4 |
| Table 27 | READ | 1 |
| Table 113 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925704` — `SalesInvoiceLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT SalesInvoiceLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925706` — `SalesInvoiceLine.FINDSET;`
- **record_lookup** — IF (NOT SalesInvoiceLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925707-2925713` — `REPEAT
          IF (SalesInvoiceLine.Type = SalesInvoiceLine.Type::Item) AND
             (SalesInvoiceLine."No." <> '') AND
             (SalesInvoiceLine."Quantity (Base)" <> 0)
          THEN BEGIN
            IF Item.GET(SalesInvoiceLine."No.") THEN
              Descr := Item.Description;`

---

### Codeunit 6500.RDITSalesShipment

- Depth: 0
- Call path: Codeunit 6500.RDITSalesShipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 4 |
| Table 27 | READ | 1 |
| Table 911 | READ | 3 |
| Table 111 | REF | 1 |
| Table 911 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925671` — `SalesShipmentLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT SalesShipmentLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925673` — `SalesShipmentLine.FINDSET;`
- **record_lookup** — IF (NOT SalesShipmentLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925674-2925680` — `REPEAT
          IF (SalesShipmentLine.Type = SalesShipmentLine.Type::Item) AND
             (SalesShipmentLine."No." <> '') AND
             (SalesShipmentLine."Quantity (Base)" <> 0)
          THEN BEGIN
            IF Item.GET(SalesShipmentLine."No.") THEN
              Descr := Item.Description;`
- **record_filter** — IF (NOT SalesShipmentLine.ISEMPTY) THEN → IF (RetrieveAsmItemTracking) THEN → IF (SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925685` — `PostedAsmLine.SETRANGE("Document No.",PostedAsmHeader."No.");`

---

### Codeunit 6500.RDITService

- Depth: 0
- Call path: Codeunit 6500.RDITService
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5902 | READ | 5 |
| Table 5902 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925643` — `ServLine.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925644` — `ServLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT ServLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925646` — `ServLine.FINDSET;`
- **record_lookup** — IF (NOT ServLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925647-2925653` — `REPEAT
          IF (ServLine.Type = ServLine.Type::Item) AND
             (ServLine."No." <> '') AND
             (ServLine."Quantity (Base)" <> 0)
          THEN BEGIN
            IF Item.GET(ServLine."No.") THEN
              Descr := Item.Description;`

---

### Codeunit 6500.RDITServiceInvoice

- Depth: 0
- Call path: Codeunit 6500.RDITServiceInvoice
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5993 | READ | 4 |
| Table 5993 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925750` — `ServInvLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT ServInvLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925752` — `ServInvLine.FINDSET;`
- **record_lookup** — IF (NOT ServInvLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925753-2925759` — `REPEAT
          IF (ServInvLine.Type = ServInvLine.Type::Item) AND
             (ServInvLine."No." <> '') AND
             (ServInvLine."Quantity (Base)" <> 0)
          THEN BEGIN
            IF Item.GET(ServInvLine."No.") THEN
              Descr := Item.Description;`

---

### Codeunit 6500.RDITServiceShipment

- Depth: 0
- Call path: Codeunit 6500.RDITServiceShipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5991 | READ | 4 |
| Table 5991 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925727` — `ServShptLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT ServShptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925729` — `ServShptLine.FINDSET;`
- **record_lookup** — IF (NOT ServShptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925730-2925736` — `REPEAT
          IF (ServShptLine.Type = ServShptLine.Type::Item) AND
             (ServShptLine."No." <> '') AND
             (ServShptLine."Quantity (Base)" <> 0)
          THEN BEGIN
            IF Item.GET(ServShptLine."No.") THEN
              Descr := Item.Description;`

---

### Codeunit 6500.RegisteredPutAwayQtyBase

- Depth: 0
- Call path: Codeunit 6500.RegisteredPutAwayQtyBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5773 | READ | 10 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924750-2924751` — `WITH PostedWhseReceiptLine DO BEGIN
        RegisteredWhseActivityLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924752-2924754` — `RegisteredWhseActivityLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",
          "Whse. Document No.","Serial No.","Lot No.","Action Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924755` — `RegisteredWhseActivityLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924756` — `RegisteredWhseActivityLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924757` — `RegisteredWhseActivityLine.SETRANGE("Source No.","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924758` — `RegisteredWhseActivityLine.SETRANGE("Source Line No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924759` — `RegisteredWhseActivityLine.SETRANGE("Whse. Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924760` — `RegisteredWhseActivityLine.SETRANGE("Serial No.",WhseItemEntryRelation."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924761` — `RegisteredWhseActivityLine.SETRANGE("Lot No.",WhseItemEntryRelation."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924762` — `RegisteredWhseActivityLine.SETRANGE("Action Type",RegisteredWhseActivityLine."Action Type"::Take);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924763` — `RegisteredWhseActivityLine.CALCSUMS("Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924766` — `EXIT(RegisteredWhseActivityLine."Qty. (Base)");`

---

### Codeunit 6500.RemoveItemTrkgFromReservEntry

- Depth: 0
- Call path: Codeunit 6500.RemoveItemTrkgFromReservEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924353` — `WarehouseShipmentLine.SETRANGE("No.",SourceID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924354` — `WarehouseShipmentLine.SETRANGE("Line No.",SourceRefNo);`

---

### Codeunit 6500.RetrieveAppliedExpirationDate

- Depth: 0
- Call path: Codeunit 6500.RetrieveAppliedExpirationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 339 | READ | 4 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926369-2926371` — `WITH TempItemLedgEntry DO BEGIN
        IF Positive THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926373` — `ItemApplnEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926374` — `ItemApplnEntry.SETCURRENTKEY("Outbound Item Entry No.","Item Ledger Entry No.","Cost Application");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926375` — `ItemApplnEntry.SETRANGE("Outbound Item Entry No.","Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926376` — `ItemApplnEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **record_lookup** — IF (ItemApplnEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926378` — `ItemLedgEntry.GET(ItemApplnEntry."Inbound Item Entry No.");`

---

### Codeunit 6500.RetrieveConsumpItemTracking

- Depth: 0
- Call path: Codeunit 6500.RetrieveConsumpItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 10 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923328` — `ItemJnlLine.TESTFIELD("Order Type",ItemJnlLine."Order Type"::Production);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923329-2923331` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923332` — `ReservEntry.SETRANGE("Source ID",ItemJnlLine."Order No.");`
- **record_filter** — IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923334` — `ReservEntry.SETRANGE("Source Ref. No.",ItemJnlLine."Prod. Order Comp. Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923335` — `ReservEntry.SETRANGE("Source Type",DATABASE::"Prod. Order Component");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923336` — `ReservEntry.SETRANGE("Source Subtype",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923337` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923338` — `ReservEntry.SETRANGE("Source Prod. Order Line",ItemJnlLine."Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923339` — `ReservEntry.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923340` — `ReservEntry.SETRANGE("Serial No.",ItemJnlLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923341` — `ReservEntry.SETRANGE("Lot No.",ItemJnlLine."Lot No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923344` — `EXIT(SumUpItemTracking(ReservEntry,TempHandlingSpecification,TRUE,TRUE));`

---

### Codeunit 6500.RetrieveDocumentItemTracking

- Depth: 0
- Call path: Codeunit 6500.RetrieveDocumentItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | REF | 1 |
| Table 112 | REF | 1 |
| Table 36 | REF | 1 |
| Table 38 | REF | 1 |
| Table 5900 | REF | 1 |
| Table 5990 | REF | 1 |
| Table 5992 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925561` — `TrackingSpecBuffer.DELETEALL;`
- **error** — CASE (SourceType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925579` — `ERROR(Text009,SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925582` — `TrackingSpecBuffer.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925583` — `EXIT(TrackingSpecBuffer.COUNT);`

---

### Codeunit 6500.RetrieveILEFromPostedInv

- Depth: 0
- Call path: Codeunit 6500.RetrieveILEFromPostedInv
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 5802 | READ | 1 |
| Table 6508 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925962` — `ValueEntryRelation.SETCURRENTKEY("Source RowId");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925963` — `ValueEntryRelation.SETRANGE("Source RowId",InvoiceRowID);`
- **record_lookup** — IF (ValueEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925966-2925967` — `REPEAT
          ValueEntry.GET(ValueEntryRelation."Value Entry No.");`
- **record_lookup** — IF (ValueEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925968` — `ItemLedgEntry.GET(ValueEntry."Item Ledger Entry No.");`

---

### Codeunit 6500.RetrieveILEFromShptRcpt

- Depth: 0
- Call path: Codeunit 6500.RetrieveILEFromShptRcpt
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6507 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925936` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925937` — `ItemEntryRelation.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925938` — `ItemEntryRelation.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925939` — `ItemEntryRelation.SETRANGE("Source ID",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925940` — `ItemEntryRelation.SETRANGE("Source Batch Name",BatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925941` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",ProdOrderLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925942` — `ItemEntryRelation.SETRANGE("Source Ref. No.",RefNo);`
- **record_lookup** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925945-2925946` — `REPEAT
          ItemLedgEntry.GET(ItemEntryRelation."Item Entry No.");`

---

### Codeunit 6500.RetrieveInvoiceSpecification

- Depth: 0
- Call path: Codeunit 6500.RetrieveInvoiceSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923206` — `TempInvoicingSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923207` — `TempInvoicingSpecification.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923211-2923212` — `TrackingSpecification.SETCURRENTKEY("Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923214` — `TrackingSpecification.SETRANGE("Source Type",SourceSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923215` — `TrackingSpecification.SETRANGE("Source Subtype",SourceSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923216` — `TrackingSpecification.SETRANGE("Source ID",SourceSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923217` — `TrackingSpecification.SETRANGE("Source Batch Name",SourceSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923218` — `TrackingSpecification.SETRANGE("Source Prod. Order Line",SourceSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923219` — `TrackingSpecification.SETRANGE("Source Ref. No.",SourceSpecification."Source Ref. No.");`
- **record_validation** — IF (TrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923221-2923222` — `REPEAT
          TrackingSpecification.TESTFIELD("Qty. to Handle (Base)",0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923223` — `TrackingSpecification.TESTFIELD("Qty. to Handle",0);`
- **record_write** — IF (NOT TrackingSpecification.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923230` — `TempInvoicingSpecification.INSERT;`
- **error** — IF (SourceSpecification."Qty. to Invoice (Base)" <> 0) THEN → IF (TempInvoicingSpecification.FINDFIRST) THEN → IF ((TotalQtyToInvoiceBase <>
              SourceSpecification."Qty. to Invoice (Base)" - SourceSpecification."Qty. to Handle (Base)") AND
             (TotalQtyToInvoiceBase <> 0) AND
             NOT IsConsume) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923241` — `ERROR(Text001,Text010);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923245` — `TempInvoicingSpecification.SETFILTER("Qty. to Invoice (Base)",'<>0');`

---

### Codeunit 6500.RetrieveInvoiceSpecWithService

- Depth: 0
- Call path: Codeunit 6500.RetrieveInvoiceSpecWithService
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.RetrieveItemTracking

- Depth: 0
- Call path: Codeunit 6500.RetrieveItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 10 |
| Table 83 | REF | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (ItemJnlLine.Subcontracting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923261` — `EXIT(RetrieveSubcontrItemTracking(ItemJnlLine,TempHandlingSpecification));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923263-2923265` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923266` — `ReservEntry.SETRANGE("Source ID",ItemJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923267` — `ReservEntry.SETRANGE("Source Ref. No.",ItemJnlLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923268` — `ReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923269` — `ReservEntry.SETRANGE("Source Subtype",ItemJnlLine."Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923270` — `ReservEntry.SETRANGE("Source Batch Name",ItemJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923271` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923272` — `ReservEntry.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_filter** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923275` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Prospect);`
- **record_write** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN → IF (NOT ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923277` — `ReservEntry.DELETEALL;`
- **exit** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923278` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923280` — `EXIT(FALSE);`

---

### Codeunit 6500.RetrieveSubcontrItemTracking

- Depth: 0
- Call path: Codeunit 6500.RetrieveSubcontrItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 10 |
| Table 5409 | READ | 1 |
| Table 5406 | REF | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ItemJnlLine.Subcontracting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923289` — `EXIT(FALSE);`
- **exit** — IF (ItemJnlLine."Operation No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923292` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923294` — `ItemJnlLine.TESTFIELD("Routing No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923295` — `ItemJnlLine.TESTFIELD("Order Type",ItemJnlLine."Order Type"::Production);`
- **exit** — IF (NOT ProdOrderRtngLine.GET(
           ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",
           ItemJnlLine."Routing Reference No.",ItemJnlLine."Routing No.",ItemJnlLine."Operation No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923300` — `EXIT(FALSE);`
- **exit** — IF (NOT (ProdOrderRtngLine."Next Operation No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923302` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923304-2923306` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923307` — `ReservEntry.SETRANGE("Source ID",ItemJnlLine."Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923308` — `ReservEntry.SETRANGE("Source Ref. No.",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923309` — `ReservEntry.SETRANGE("Source Type",DATABASE::"Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923310` — `ReservEntry.SETRANGE("Source Subtype",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923311` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923312` — `ReservEntry.SETRANGE("Source Prod. Order Line",ItemJnlLine."Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923313` — `ReservEntry.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_filter** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923316` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Prospect);`
- **record_write** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN → IF (NOT ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923318` — `ReservEntry.DELETEALL;`
- **exit** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923319` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923321` — `EXIT(FALSE);`

---

### Codeunit 6500.SetDeleteReservationEntries

- Depth: 0
- Call path: Codeunit 6500.SetDeleteReservationEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SetGlobalParameters

- Depth: 0
- Call path: Codeunit 6500.SetGlobalParameters
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924866` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 6500.SetPick

- Depth: 0
- Call path: Codeunit 6500.SetPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SetPointerFilter

- Depth: 0
- Call path: Codeunit 6500.SetPointerFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SetRegistering

- Depth: 0
- Call path: Codeunit 6500.SetRegistering
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SetRetrieveAsmItemTracking

- Depth: 0
- Call path: Codeunit 6500.SetRetrieveAsmItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SetWhseSerialLotNo

- Depth: 0
- Call path: Codeunit 6500.SetWhseSerialLotNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SplitInternalPutAwayLine

- Depth: 0
- Call path: Codeunit 6500.SplitInternalPutAwayLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 10 |
| Table 7332 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924275` — `TempPostedWhseRcptlLine.DELETEALL;`
- **record_write** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924280` — `TempPostedWhseRcptlLine.INSERT;`
- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924281` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924284` — `WhseItemTrackingLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924285-2924287` — `WhseItemTrackingLine.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype","Source Batch Name",
        "Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924288` — `WhseItemTrackingLine.SETRANGE("Source Type",DATABASE::"Whse. Internal Put-away Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924289` — `WhseItemTrackingLine.SETRANGE("Source ID",PostedWhseRcptLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924290` — `WhseItemTrackingLine.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924291` — `WhseItemTrackingLine.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924292` — `WhseItemTrackingLine.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924293` — `WhseItemTrackingLine.SETRANGE("Source Ref. No.",PostedWhseRcptLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924294` — `WhseItemTrackingLine.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924307` — `TempPostedWhseRcptlLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924311` — `TempPostedWhseRcptlLine.INSERT;`

---

### Codeunit 6500.SplitPostedWhseRcptLine

- Depth: 0
- Call path: Codeunit 6500.SplitPostedWhseRcptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6509 | READ | 7 |
| Table 7319 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924185` — `TempPostedWhseRcptlLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924186` — `TempPostedWhseRcptlLine.DELETEALL;`
- **record_write** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924191` — `TempPostedWhseRcptlLine.INSERT;`
- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924192` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924195` — `WhseItemEntryRelation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924196-2924197` — `WhseItemEntryRelation.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924198` — `WhseItemEntryRelation.SETRANGE("Source ID",PostedWhseRcptLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924199` — `WhseItemEntryRelation.SETRANGE("Source Type",DATABASE::"Posted Whse. Receipt Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924200` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924201` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.",PostedWhseRcptLine."Line No.");`
- **record_lookup** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924203-2924204` — `REPEAT
          ItemLedgEntry.GET(WhseItemEntryRelation."Item Entry No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924205` — `TempPostedWhseRcptlLine.SETRANGE("Serial No.",ItemLedgEntry."Serial No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924206` — `TempPostedWhseRcptlLine.SETRANGE("Lot No.",ItemLedgEntry."Lot No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924207` — `TempPostedWhseRcptlLine.SETRANGE("Warranty Date",ItemLedgEntry."Warranty Date");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924208` — `TempPostedWhseRcptlLine.SETRANGE("Expiration Date",ItemLedgEntry."Expiration Date");`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (TempPostedWhseRcptlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924213` — `TempPostedWhseRcptlLine.MODIFY;`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (TempPostedWhseRcptlLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924219` — `TempPostedWhseRcptlLine.RESET;`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (TempPostedWhseRcptlLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924229` — `TempPostedWhseRcptlLine.INSERT;`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924260` — `TempPostedWhseRcptlLine.MODIFY;`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924264` — `TempPostedWhseRcptlLine.INSERT;`

---

### Codeunit 6500.SplitWhseJnlLine

- Depth: 0
- Call path: Codeunit 6500.SplitWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 7311 | REF | 1 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924082` — `TempWhseJnlLine2.DELETEALL;`
- **record_write** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924087` — `TempWhseJnlLine2.INSERT;`
- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924088` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924166` — `TempWhseJnlLine2.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924170` — `TempWhseJnlLine2.INSERT;`

---

### Codeunit 6500.StrictExpirationPosting

- Depth: 0
- Call path: Codeunit 6500.StrictExpirationPosting
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926588` — `Item.GET(ItemNo);`
- **exit** — IF (Item."Item Tracking Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926590` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926591` — `ItemTrackingCode.GET(Item."Item Tracking Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926592` — `EXIT(ItemTrackingCode."Strict Expiration Posting");`

---

### Codeunit 6500.SumNewLotOnTrackingSpec

- Depth: 0
- Call path: Codeunit 6500.SumNewLotOnTrackingSpec
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925511` — `TempTrackingSpecification.SETRANGE("New Lot No.",TempTrackingSpecification."New Lot No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925517` — `EXIT(SumLot);`

---

### Codeunit 6500.SumUpItemTracking

- Depth: 0
- Call path: Codeunit 6500.SumUpItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923354` — `TempHandlingSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923355` — `TempHandlingSpecification.DELETEALL;`
- **record_filter** — IF (SumPerLotSN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923357` — `TempHandlingSpecification.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923360-2923363` — `REPEAT
          IF (ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '') THEN BEGIN
            IF SumPerLine THEN
              TempHandlingSpecification.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — IF (SumPerLotSN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923365` — `TempHandlingSpecification.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — IF (SumPerLotSN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923366` — `TempHandlingSpecification.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_filter** — IF (SumPerLotSN) THEN → IF (ReservEntry."New Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923368` — `TempHandlingSpecification.SETRANGE("New Serial No.",ReservEntry."New Serial No." );`
- **record_filter** — IF (SumPerLotSN) THEN → IF (ReservEntry."New Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923370` — `TempHandlingSpecification.SETRANGE("New Lot No.",ReservEntry."New Lot No.");`
- **record_write** — IF (TempHandlingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923386` — `TempHandlingSpecification.MODIFY;`
- **record_write** — IF (TempHandlingSpecification.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923406` — `TempHandlingSpecification.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923411` — `TempHandlingSpecification.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923412` — `EXIT(TempHandlingSpecification.FINDFIRST);`

---

### Codeunit 6500.SumUpItemTrackingOnlyInventoryOrATO

- Depth: 0
- Call path: Codeunit 6500.SumUpItemTrackingOnlyInventoryOrATO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923425` — `TempReservationEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923429` — `EXIT(SumUpItemTracking(TempReservationEntry,TrackingSpecification,SumPerLine,SumPerLotSN));`

---

### Codeunit 6500.SynchronizeItemTracking

- Depth: 0
- Call path: Codeunit 6500.SynchronizeItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SynchronizeItemTracking2

- Depth: 0
- Call path: Codeunit 6500.SynchronizeItemTracking2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |
| Table 5741 | REF | 3 |

**Source-level effects by branch**

- **exit** — IF (ReservEntry2.ISEMPTY) THEN → IF (FromReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924921` — `EXIT;`
- **message** — IF (ReservEntry2.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924924` — `MESSAGE(Text006);`
- **exit** — IF (ReservEntry2.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924925` — `EXIT;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924959` — `TempTrkgSpec1.RESET;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924960` — `TempTrkgSpec2.RESET;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924961` — `TempTrkgSpec1.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924962` — `TempTrkgSpec2.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924964-2924965` — `REPEAT
            TempTrkgSpec2.SETRANGE("Lot No.",TempTrkgSpec1."Lot No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924966` — `TempTrkgSpec2.SETRANGE("Serial No.",TempTrkgSpec1."Serial No.");`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN → IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924970-2924971` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",
                  (TempTrkgSpec1."Quantity (Base)" * SignFactor1 - TempTrkgSpec2."Quantity (Base)" * SignFactor2));`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN → IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924973` — `TempTrkgSpec3.INSERT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924975` — `TempTrkgSpec2.DELETE;`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924978` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",TempTrkgSpec1."Quantity (Base)" * SignFactor1);`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924980` — `TempTrkgSpec3.INSERT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924983` — `TempTrkgSpec1.DELETE;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924986` — `TempTrkgSpec2.RESET;`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924991` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",-TempTrkgSpec2."Quantity (Base)" * SignFactor2);`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924993` — `TempTrkgSpec3.INSERT;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924997` — `TempTrkgSpec3.RESET;`
- **message** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925002` — `MESSAGE(Text006);`
- **exit** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925003` — `EXIT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925007` — `TempTrkgSpec3.MODIFYALL("Location Code",ReservEntry2."Location Code");`

---

### Codeunit 6500.SynchronizeItemTrkgTransfer

- Depth: 0
- Call path: Codeunit 6500.SynchronizeItemTrkgTransfer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 7 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926436` — `FromReservEntry.SETRANGE("Source Subtype",0);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926440` — `TempReservEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926443-2926444` — `TempReservEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Item Tracking","Reservation Status","Lot No.","Serial No.");`
- **record_filter** — IF (TempReservEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926446-2926447` — `REPEAT
          FromReservEntry.SETRANGE("Lot No.",TempReservEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926448` — `FromReservEntry.SETRANGE("Serial No.",TempReservEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926461` — `TempReservEntry.SETRANGE("Lot No.",TempReservEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926462` — `TempReservEntry.SETRANGE("Serial No.",TempReservEntry."Serial No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926468` — `TempReservEntry.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926470` — `TempReservEntry.SETRANGE("Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926471` — `TempReservEntry.SETRANGE("Serial No.");`
- **record_write** — IF (QtyToHandleBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926483` — `ToReservEntry.MODIFY;`

---

### Codeunit 6500.SynchronizeWhseActivItemTrkg

- Depth: 0
- Call path: Codeunit 6500.SynchronizeWhseActivItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 18

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |
| Table 37 | READ | 1 |
| Table 37 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 900 | REF | 1 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN → IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferReceipt) ELSE → IF (IsATOPosting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926252` — `ATOSalesLine.GET("Source Subtype","Source No.","Source Line No.");`
- **record_write** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926283` — `TempReservEntry.INSERT;`
- **exit** — IF (TempReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926288` — `EXIT;`
- **record_filter** — IF (IsTransferReceipt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926299` — `ReservEntry.SETRANGE("Source Ref. No.");`
- **record_filter** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926302-2926303` — `REPEAT
          TempTrackingSpec.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926304` — `TempTrackingSpec.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_validation** — IF (TempTrackingSpec.FINDFIRST) THEN → IF (ABS(TempTrackingSpec."Qty. to Handle (Base)") > ABS(ReservEntry."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926307` — `ReservEntry.VALIDATE("Qty. to Handle (Base)",ReservEntry."Quantity (Base)")`
- **record_validation** — IF (TempTrackingSpec.FINDFIRST) THEN → IF (ABS(TempTrackingSpec."Qty. to Handle (Base)") > ABS(ReservEntry."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926309` — `ReservEntry.VALIDATE("Qty. to Handle (Base)",TempTrackingSpec."Qty. to Handle (Base)");`
- **record_validation** — IF (TempTrackingSpec.FINDFIRST) THEN → IF (ABS(TempTrackingSpec."Qty. to Invoice (Base)") > ABS(ReservEntry."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926312` — `ReservEntry.VALIDATE("Qty. to Invoice (Base)",ReservEntry."Quantity (Base)")`
- **record_validation** — IF (TempTrackingSpec.FINDFIRST) THEN → IF (ABS(TempTrackingSpec."Qty. to Invoice (Base)") > ABS(ReservEntry."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926314` — `ReservEntry.VALIDATE("Qty. to Invoice (Base)",TempTrackingSpec."Qty. to Invoice (Base)");`
- **record_write** — IF (TempTrackingSpec.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926318` — `TempTrackingSpec.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926335` — `ReservEntry.MODIFY;`
- **record_validation** — IF (IsTransferReceipt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926338` — `ReservEntry.VALIDATE("Qty. to Handle (Base)",0);`
- **record_validation** — IF (IsTransferReceipt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926339` — `ReservEntry.VALIDATE("Qty. to Invoice (Base)",0);`
- **record_write** — IF (IsTransferReceipt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926340` — `ReservEntry.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926345` — `TempTrackingSpec.RESET;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926346` — `TempTrackingSpec.CALCSUMS("Qty. to Handle (Base)","Qty. to Invoice (Base)");`
- **error** — IF ((TempTrackingSpec."Qty. to Handle (Base)" <> 0) OR (TempTrackingSpec."Qty. to Invoice (Base)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926348` — `ERROR(Text002);`

---

### Codeunit 6500.SynchronizeWhseItemTracking

- Depth: 0
- Call path: Codeunit 6500.SynchronizeWhseItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 32

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 13 |
| Table 5773 | READ | 10 |
| Table 7321 | READ | 1 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925058-2925060` — `RegisteredWhseActLine.SETCURRENTKEY(
                  "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",
                  "Whse. Document No.","Serial No.","Lot No.","Action Type");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925061` — `RegisteredWhseActLine.SETRANGE("Activity Type",RegisteredWhseActLine."Activity Type"::Pick);`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925062` — `RegisteredWhseActLine.SETRANGE("Source No.",TempTrackingSpecification."Source ID");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925063` — `RegisteredWhseActLine.SETRANGE("Source Line No.",TempTrackingSpecification."Source Ref. No.");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925064` — `RegisteredWhseActLine.SETRANGE("Source Type",TempTrackingSpecification."Source Type");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925065` — `RegisteredWhseActLine.SETRANGE("Source Subtype",TempTrackingSpecification."Source Subtype");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925066` — `RegisteredWhseActLine.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925067` — `RegisteredWhseActLine.SETRANGE("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925068` — `RegisteredWhseActLine.SETFILTER("No.",'<> %1',RegPickNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925083-2925085` — `ReservEntry.SETCURRENTKEY(
                "Source ID","Source Ref. No.","Source Type","Source Subtype",
                "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925087` — `ReservEntry.SETRANGE("Source ID",TempTrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925088` — `ReservEntry.SETRANGE("Source Ref. No.",TempTrackingSpecification."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925089` — `ReservEntry.SETRANGE("Source Type",TempTrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925090` — `ReservEntry.SETRANGE("Source Subtype",TempTrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925091` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925092` — `ReservEntry.SETRANGE("Source Prod. Order Line",TempTrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925093` — `ReservEntry.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925094` — `ReservEntry.SETRANGE("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925101` — `ReservEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925121` — `ReservEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925124` — `TempTrackingSpecification.DELETE;`
- **record_filter** — IF (TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925129-2925130` — `REPEAT
          TempTrackingSpecification.SETRANGE("Source ID",TempTrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925131` — `TempTrackingSpecification.SETRANGE("Source Type",TempTrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925132` — `TempTrackingSpecification.SETRANGE("Source Subtype",TempTrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925133` — `TempTrackingSpecification.SETRANGE("Source Prod. Order Line",TempTrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925134` — `TempTrackingSpecification.SETRANGE("Source Ref. No.",TempTrackingSpecification."Source Ref. No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925136` — `TempTrackingSpecification.CALCSUMS("Qty. to Handle (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925147` — `TempTrackingSpecification.SETRANGE("Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925148` — `TempTrackingSpecification.SETRANGE("Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925149` — `TempTrackingSpecification.SETRANGE("Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925150` — `TempTrackingSpecification.SETRANGE("Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925151` — `TempTrackingSpecification.SETRANGE("Source Ref. No.");`

---

### Codeunit 6500.TableSignFactor

- Depth: 0
- Call path: Codeunit 6500.TableSignFactor
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | REF | 1 |
| Table 113 | REF | 1 |
| Table 125 | REF | 1 |
| Table 37 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5745 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 5991 | REF | 1 |
| Table 5993 | REF | 1 |
| Table 6651 | REF | 1 |
| Table 911 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (TableNo IN [
                     DATABASE::"Sales Line",
                     DATABASE::"Sales Shipment Line",
                     DATABASE::"Sales Invoice Line",
                     DATABASE::"Purch. Cr. Memo Line",
                     DATABASE::"Prod. Order Component",
                     DATABASE::"Transfer Shipment Line",
                     DATABASE::"Return Shipment Line",
                     DATABASE::"Planning Component",
                     DATABASE::"Posted Assembly Line",
                     DATABASE::"Service Line",
                     DATABASE::"Service Shipment Line",
                     DATABASE::"Service Invoice Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923990` — `EXIT(-1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2923992` — `EXIT(1);`

---

### Codeunit 6500.TableSignFactor2

- Depth: 0
- Call path: Codeunit 6500.TableSignFactor2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (EVALUATE(TableNo,RowID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924002` — `EXIT(TableSignFactor(TableNo));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924004` — `EXIT(1);`

---

### Codeunit 6500.TestExpDateOnTrackingSpec

- Depth: 0
- Call path: Codeunit 6500.TestExpDateOnTrackingSpec
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — IF ((TempTrackingSpecification."Lot No." = '') OR (TempTrackingSpecification."Serial No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925523` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925524` — `TempTrackingSpecification.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925525` — `TempTrackingSpecification.SETFILTER("Expiration Date",'<>%1',TempTrackingSpecification."Expiration Date");`
- **error** — IF (NOT TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925527` — `ERROR(Text007,TempTrackingSpecification."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925528` — `TempTrackingSpecification.SETRANGE("Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925529` — `TempTrackingSpecification.SETRANGE("Expiration Date");`

---

### Codeunit 6500.TestExpDateOnTrackingSpecNew

- Depth: 0
- Call path: Codeunit 6500.TestExpDateOnTrackingSpecNew
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — IF (TempTrackingSpecification."New Lot No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925535` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925536` — `TempTrackingSpecification.SETRANGE("New Lot No.",TempTrackingSpecification."New Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925537` — `TempTrackingSpecification.SETFILTER("New Expiration Date",'<>%1',TempTrackingSpecification."New Expiration Date");`
- **error** — IF (NOT TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925539` — `ERROR(Text007,TempTrackingSpecification."New Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925540` — `TempTrackingSpecification.SETRANGE("New Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925541` — `TempTrackingSpecification.SETRANGE("New Expiration Date");`

---

### Codeunit 6500.UpdateWhseItemTrkgLines

- Depth: 0
- Call path: Codeunit 6500.UpdateWhseItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 12 |
| Table 6550 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (TempWhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924659-2924660` — `REPEAT
          WhseItemTrkgLine.SETCURRENTKEY("Serial No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924661` — `WhseItemTrkgLine.SETRANGE("Serial No.",TempWhseItemTrkgLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924662` — `WhseItemTrkgLine.SETRANGE("Lot No.",TempWhseItemTrkgLine."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924663` — `WhseItemTrkgLine.SETRANGE("Source Type",TempWhseItemTrkgLine."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924664` — `WhseItemTrkgLine.SETRANGE("Source Subtype",TempWhseItemTrkgLine."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924665` — `WhseItemTrkgLine.SETRANGE("Source ID",TempWhseItemTrkgLine."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924666` — `WhseItemTrkgLine.SETRANGE("Source Batch Name",TempWhseItemTrkgLine."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924667` — `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line",TempWhseItemTrkgLine."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924668` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.",TempWhseItemTrkgLine."Source Ref. No.");`
- **record_write** — IF (WhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2924672` — `WhseItemTrkgLine.MODIFY;`

---

### Codeunit 6500.WhseActivitySignFactor

- Depth: 0
- Call path: Codeunit 6500.WhseActivitySignFactor
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Pick") THEN → IF (WhseActivityLine."Assemble to Order") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926355` — `EXIT(1);`
- **exit** — IF (WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926356` — `EXIT(-1);`
- **exit** — IF (WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Put-away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926359` — `EXIT(1);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926361` — `ERROR(Text011,WhseActivityLine.FIELDCAPTION("Activity Type"),WhseActivityLine."Activity Type");`

---

### Codeunit 6500.WhseExistingExpirationDate

- Depth: 0
- Call path: Codeunit 6500.WhseExistingExpirationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Location."Adjustment Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925407` — `EXIT;`
- **exit** — IF (ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925422` — `EXIT;`

---

### Codeunit 6500.WhseExistingWarrantyDate

- Depth: 0
- Call path: Codeunit 6500.WhseExistingWarrantyDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Location."Adjustment Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925444` — `EXIT;`
- **exit** — IF (ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2925459` — `EXIT;`

---

### Codeunit 6500.WhseItemTrkgLineExists

- Depth: 0
- Call path: Codeunit 6500.WhseItemTrkgLineExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2926619` — `EXIT(NOT ISEMPTY);`

---

### Codeunit 5775.GetSourceType

- Depth: 1
- Call path: Codeunit 6500.CreateWhseItemTrkgBatch → Codeunit 5775.GetSourceType
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | REF | 1 |
| Table 7319 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 7332 | REF | 1 |
| Table 7334 | REF | 1 |
| Table 901 | REF | 1 |

---

### Codeunit 6520.SpecificTracking

- Depth: 1
- Call path: Codeunit 6500.ExistingExpirationDate → Codeunit 6520.SpecificTracking
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (((SerialNo <> '') AND ItemTrackingCode."SN Specific Tracking") OR
         ((LotNo <> '') AND ItemTrackingCode."Lot Specific Tracking")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2929484` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2929486` — `EXIT(FALSE);`

---

### Codeunit 6620.CalculateRevPurchLineAmount

- Depth: 1
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 6620.CalculateRevPurchLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934777` — `PurchLine.VALIDATE("Direct Unit Cost",DirectUnitCost);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934778` — `PurchLine.VALIDATE("Line Discount Amount",LineDiscAmt);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934779` — `PurchLine.VALIDATE("Inv. Discount Amount",InvDiscAmt);`

---

### Codeunit 6620.CalculateRevSalesLineAmount

- Depth: 1
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 6620.CalculateRevSalesLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934737` — `SalesLine.VALIDATE("Unit Price",UnitPrice);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934738` — `SalesLine.VALIDATE("Line Discount Amount",LineDiscAmt);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934739` — `SalesLine.VALIDATE("Inv. Discount Amount",InvDiscAmt);`

---

### Codeunit 99000830.SignFactor

- Depth: 1
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000830.SignFactor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002428` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002430` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002433` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002435` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002438` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002440` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002443` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002446` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002448` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002450` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Ledger Entry" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002452` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002454` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002456` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002458` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002460` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002462` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002465` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002467` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002470` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002472` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3002474` — `EXIT(-1);`

---

### Codeunit 99000831.UpdateOrderTracking

- Depth: 1
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000831.UpdateOrderTracking
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 1 |
| Table 32 | REF | 1 |
| Table 337 | WRITE | 3 |

**Source-level effects by branch**

- **record_write** — IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003751` — `ReservEntry.DELETE;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003754` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003759` — `SurplusEntry.TESTFIELD("Entry No.",0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003760` — `TempReservEntry.TESTFIELD("Item No.",Item."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003765` — `TempReservEntry.DELETE;`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003768` — `ReservEntry.DELETE`
- **record_validation** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003770` — `ReservEntry.VALIDATE("Quantity (Base)");`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003771` — `ReservEntry.MODIFY;`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (NOT TempReservEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003775` — `TempReservEntry.MODIFY;`

---

### Codeunit 99000845.DeleteReservEntries

- Depth: 1
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.DeleteReservEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 8 |
| Table 246 | REF | 2 |
| Table 99000829 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012048` — `CalcReservEntry4.RESET;`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012052` — `CalcReservEntry4.SETRANGE("Reservation Status",CalcReservEntry4."Reservation Status"::Reservation);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012054` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012057` — `CalcReservEntry4.SETFILTER("Reservation Status",'<>%1',CalcReservEntry4."Reservation Status"::Reservation);`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012058` — `CalcReservEntry4.SETFILTER("Item Tracking",'<>%1',CalcReservEntry4."Item Tracking"::None);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012060` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`

---

### Codeunit 99000845.GetSourceRecordValue

- Depth: 1
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012968-3012971` — `WITH ReservEntry DO
        CASE "Source Type" OF
          DATABASE::"Item Ledger Entry":
            EXIT(GetSourceItemLedgEntryValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012972-3012973` — `DATABASE::"Sales Line":
            EXIT(GetSourceSalesLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012974-3012975` — `DATABASE::"Requisition Line":
            EXIT(GetSourceReqLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012976-3012977` — `DATABASE::"Purchase Line":
            EXIT(GetSourcePurchLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012978-3012979` — `DATABASE::"Item Journal Line":
            EXIT(GetSourceItemJnlLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012980-3012981` — `DATABASE::"Job Journal Line":
            EXIT(GetSourceJobJnlLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012982-3012983` — `DATABASE::"Prod. Order Line":
            EXIT(GetSourceProdOrderLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012984-3012985` — `DATABASE::"Prod. Order Component":
            EXIT(GetSourceProdOrderCompValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012986-3012987` — `DATABASE::"Assembly Header":
            EXIT(GetSourceAsmHeaderValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012988-3012989` — `DATABASE::"Assembly Line":
            EXIT(GetSourceAsmLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012990-3012991` — `DATABASE::"Planning Component":
            EXIT(GetSourcePlanningCompValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012992-3012993` — `DATABASE::"Transfer Line":
            EXIT(GetSourceTransLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012994-3012995` — `DATABASE::"Service Line":
            EXIT(GetSourceServLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012996-3012997` — `DATABASE::"Job Planning Line":
            EXIT(GetSourceJobPlanningLineValue(ReservEntry,SetAsCurrent,ReturnOption));`

---

### Codeunit 99000845.SetPointerFilter

- Depth: 1
- Call path: Codeunit 6500.CopyItemTracking2 → Codeunit 99000845.SetPointerFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012677-3012680` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012681` — `ReservEntry.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012682` — `ReservEntry.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012683` — `ReservEntry.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012684` — `ReservEntry.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012685` — `ReservEntry.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012686` — `ReservEntry.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`

---

### Codeunit 99000845.SetPurchLine

- Depth: 1
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.SetPurchLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3010372` — `TempTrackingSpecification.DELETEALL;`

---

### Codeunit 99000845.SetSalesLine

- Depth: 1
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000845.SetSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3010303` — `TempTrackingSpecification.DELETEALL;`

---

### Page 6510.RegisterItemTrackingLines

- Depth: 1
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Page 6510.RegisterItemTrackingLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311987` — `SourceSpecification.TESTFIELD("Source Type");`
- **record_filter** — IF (NOT CalledFromSynchWhseItemTrkg) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311989` — `TempSpecification.RESET;`
- **exit** — IF (NOT TempSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311991` — `EXIT;`
- **error** — IF (UpdateUndefinedQty) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3312043-3312044` — `ERROR(Text014,TotalItemTrackingLine."Quantity (Base)",
          LOWERCASE(TempReservEntry.TextCaption),SourceQuantityArray[1]);`

---

### Page 6510.SetCalledFromSynchWhseItemTrkg

- Depth: 1
- Call path: Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.SetCalledFromSynchWhseItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6510.SetFormRunMode

- Depth: 1
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Page 6510.SetFormRunMode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6510.SetPick

- Depth: 1
- Call path: Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.SetPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 111.AsmToShipmentExists

- Depth: 1
- Call path: Codeunit 6500.RDITSalesShipment → Table 111.AsmToShipmentExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 910 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT PostedAssembleToOrderLink.AsmExistsForPostedShipmentLine(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:40889` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:40890` — `EXIT(PostedAsmHeader.GET(PostedAssembleToOrderLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:40890` — `EXIT(PostedAsmHeader.GET(PostedAssembleToOrderLink."Assembly Document No."));`

---

### Table 14.RequirePicking

- Depth: 1
- Call path: Codeunit 6500.ItemTrkgIsManagedByWhse → Table 14.RequirePicking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1645` — `EXIT(Location."Require Pick");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1646` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1647` — `EXIT(WhseSetup."Require Pick");`

---

### Table 14.RequirePutaway

- Depth: 1
- Call path: Codeunit 6500.ItemTrkgIsManagedByWhse → Table 14.RequirePutaway
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1661` — `EXIT(Location."Require Put-away");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1662` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1663` — `EXIT(WhseSetup."Require Put-away");`

---

### Table 337.SetPointer

- Depth: 1
- Call path: Codeunit 6500.CopyItemTracking2 → Table 337.SetPointer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.UpdateItemTracking

- Depth: 1
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Table 337.UpdateItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.AsmToOrderExists

- Depth: 1
- Call path: Codeunit 6500.SynchronizeWhseActivItemTrkg → Table 37.AsmToOrderExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ATOLink.AsmExistsForSalesLine(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19611` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19612` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19612` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`

---

### Table 37.IsShipment

- Depth: 1
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Table 37.IsShipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:19313` — `EXIT(SignedXX("Quantity (Base)") < 0);`

---

### Table 37.UpdateWithWarehouseShip

- Depth: 1
- Call path: Codeunit 6500.ModifLocCode → Table 37.UpdateWithWarehouseShip
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 39.Signed

- Depth: 1
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Table 39.Signed
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — CASE ("Document Type") = "Document Type"::Quote,
        "Document Type"::Order,
        "Document Type"::Invoice,
        "Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26727` — `EXIT(Value);`
- **exit** — CASE ("Document Type") = "Document Type"::"Return Order",
        "Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:26730` — `EXIT(-Value);`

---

### Table 904.AsmExistsForSalesLine

- Depth: 1
- Call path: Codeunit 6500.IsResEntryReservedAgainstATO → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97993` — `EXIT(FINDFIRST);`

---

### Codeunit 6520.GetItemTrackingCode

- Depth: 2
- Call path: Codeunit 6500.ExistingExpirationDate → Codeunit 6520.SpecificTracking → Codeunit 6520.GetItemTrackingCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6502 | READ | 1 |

---

### Codeunit 6620.UpdateRevPurchLineAmount

- Depth: 2
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 6620.CalculateRevPurchLineAmount → Codeunit 6620.UpdateRevPurchLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((OrgQtyBase = 0) OR (PurchLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934747` — `EXIT;`

---

### Codeunit 6620.UpdateRevSalesLineAmount

- Depth: 2
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 6620.CalculateRevSalesLineAmount → Codeunit 6620.UpdateRevSalesLineAmount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((OrgQtyBase = 0) OR (SalesLine.Quantity = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2934707` — `EXIT;`

---

### Codeunit 99000778.DerivePlanningFilter

- Depth: 2
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000778.DerivePlanningFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | READ | 1 |
| Table 99000829 | READ | 1 |
| Table 246 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) THEN → IF (NOT FilterPlanningComponent.GET(FromReservEntry.GETFILTER("Source ID"),FromReservEntry.GETFILTER("Source Batch Name"),
               FilterPlanningComponent."Worksheet Line No.",FilterPlanningComponent."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2996258` — `EXIT(FALSE);`
- **exit** — IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) ELSE → IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) THEN → IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),
                 FromReservEntry.GETFILTER("Source Batch Name"),FilterReqLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2996282` — `EXIT(FALSE);`

---

### Codeunit 99000831.GetItem

- Depth: 2
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000831.UpdateOrderTracking → Codeunit 99000831.GetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003798` — `Item.GET(ItemNo);`

---

### Codeunit 99000845.AutoTrack

- Depth: 2
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.AutoTrack
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012769` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (CalcReservEntry."Item No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012771` — `EXIT;`
- **exit** — IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012775` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]) THEN → IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012779` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) THEN → IF (CalcReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012784` — `EXIT;`
- **exit** — IF (QtyToTrack = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012792` — `EXIT;`

---

### Codeunit 99000845.CallCalcReservedQtyOnPick

- Depth: 2
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.SetPurchLine → Codeunit 99000845.CallCalcReservedQtyOnPick
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

---

### Codeunit 99000845.DeleteReservEntries2

- Depth: 2
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.DeleteReservEntries2
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | READ | 1 |
| Table 337 | READ | 15 |
| Table 99000849 | READ | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 337 | WRITE | 6 |
| Table 99000849 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012091` — `ReservEntry.SETRANGE("Reservation Status");`
- **exit** — IF (ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012093` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012099` — `ReservEntry.TESTFIELD("Source Type");`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012116` — `ReservEntry.SETRANGE("Serial No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012117` — `ReservEntry.SETRANGE("Lot No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012126` — `ReservEntry.SETRANGE("Serial No.",CurrentSerialNo);`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012127` — `ReservEntry.SETRANGE("Lot No.",CurrentLotNo);`
- **exit** — IF (SignFactor * QtyTracked * DownToQuantity < 0) ELSE → IF (ABS(QtyTracked) < ABS(DownToQuantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012138` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012142-3012143` — `FOR Status := Status::Prospect DOWNTO Status::Reservation DO BEGIN
        ReservEntry.SETRANGE("Reservation Status",Status);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) THEN → CASE (Status) = Status::Prospect (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012147-3012149` — `REPEAT
                IF (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll THEN BEGIN
                  ReservEntry.DELETE;`
- **record_validation** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012153` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012154` — `ReservEntry.MODIFY;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012159-3012162` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012159-3012162` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) THEN → IF (NOT DeleteAll AND
                     ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012171` — `CalcReservEntry4.INSERT;`
- **record_validation** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012175` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012176` — `ReservEntry.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012182-3012186` — `Status::Tracking,Status::Reservation:
              FOR Release := Release::"Non-Inventory" TO Release::Inventory DO BEGIN
                // Release non-inventory reservations in first cycle
                REPEAT
                  CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012193` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012194` — `ReservEntry.MODIFY;`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE → IF (NOT QuantityIsValidated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012221` — `CalcReservEntry4.VALIDATE("Quantity (Base)",-ReservEntry."Quantity (Base)");`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012223` — `CalcReservEntry4.MODIFY;`

---

### Codeunit 99000845.GetItemSetup

- Depth: 2
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.SetPurchLine → Codeunit 99000845.GetItemSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013222` — `Item.GET(ReservEntry."Item No.");`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN → IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013224` — `ItemTrackingCode.GET(Item."Item Tracking Code")`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013229` — `MfgSetup.GET;`

---

### Codeunit 99000845.GetSourceAsmHeaderValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceAsmHeaderValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013129` — `AssemblyHeader.GET(ReservEntry."Source Subtype",ReservEntry."Source ID");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013134` — `EXIT(AssemblyHeader."Remaining Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013136` — `EXIT(AssemblyHeader."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceAsmLineValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceAsmLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013144` — `AssemblyLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013149` — `EXIT(AssemblyLine."Remaining Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013151` — `EXIT(AssemblyLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceItemJnlLineValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceItemJnlLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013065` — `ItemJnlLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013070` — `EXIT(ItemJnlLine."Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013072` — `EXIT(ItemJnlLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceItemLedgEntryValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceItemLedgEntryValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013005` — `ItemLedgEntry.GET(ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013010` — `EXIT(ItemLedgEntry."Remaining Quantity");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013012` — `EXIT(ItemLedgEntry.Quantity);`

---

### Codeunit 99000845.GetSourceJobJnlLineValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceJobJnlLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013080` — `JobJnlLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013085` — `EXIT(JobJnlLine."Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013087` — `EXIT(JobJnlLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceJobPlanningLineValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceJobPlanningLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013206` — `JobPlanningLine.SETCURRENTKEY("Job Contract Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013207` — `JobPlanningLine.SETRANGE("Job Contract Entry No.",ReservEntry."Source Ref. No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013208` — `JobPlanningLine.FINDFIRST;`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013213` — `EXIT(JobPlanningLine."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013215` — `EXIT(JobPlanningLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourcePlanningCompValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourcePlanningCompValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000829 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013159-3013161` — `PlanningComponent.GET(
        ReservEntry."Source ID",ReservEntry."Source Batch Name",
        ReservEntry."Source Prod. Order Line",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013166` — `EXIT(PlanningComponent."Net Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013168` — `EXIT(PlanningComponent."Expected Quantity (Base)");`

---

### Codeunit 99000845.GetSourceProdOrderCompValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceProdOrderCompValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013110-3013114` — `ProdOrderComp.GET(
        ReservEntry."Source Subtype",
        ReservEntry."Source ID",
        ReservEntry."Source Prod. Order Line",
        ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013119` — `EXIT(ProdOrderComp."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013121` — `EXIT(ProdOrderComp."Expected Qty. (Base)");`

---

### Codeunit 99000845.GetSourceProdOrderLineValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceProdOrderLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5406 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013095` — `ProdOrderLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Prod. Order Line");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013100` — `EXIT(ProdOrderLine."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013102` — `EXIT(ProdOrderLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourcePurchLineValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourcePurchLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013050` — `PurchLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013055` — `EXIT(PurchLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013057` — `EXIT(PurchLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceReqLineValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceReqLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 246 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013035` — `ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013040` — `EXIT(ReqLine."Net Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013042` — `EXIT(ReqLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceSalesLineValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceSalesLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013020` — `SalesLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013025` — `EXIT(SalesLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013027` — `EXIT(SalesLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceServLineValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceServLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013191` — `ServLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013196` — `EXIT(ServLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013198` — `EXIT(ServLine."Quantity (Base)");`

---

### Codeunit 99000845.GetSourceTransLineValue

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Codeunit 99000845.GetSourceRecordValue → Codeunit 99000845.GetSourceTransLineValue
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013176` — `TransLine.GET(ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013181` — `EXIT(TransLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3013183` — `EXIT(TransLine."Quantity (Base)");`

---

### Codeunit 99000845.MatchSurplus

- Depth: 2
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Codeunit 99000831.UpdateOrderTracking → Codeunit 99000845.MatchSurplus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 13 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (QtyToTrack = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012819` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012822-3012824` — `SurplusEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Reservation Status",
        "Shipment Date","Expected Receipt Date","Serial No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012825` — `SurplusEntry.SETRANGE("Item No.",ReservEntry."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012826` — `SurplusEntry.SETRANGE("Variant Code",ReservEntry."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012827` — `SurplusEntry.SETRANGE("Location Code",ReservEntry."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012828` — `SurplusEntry.SETRANGE("Reservation Status",SurplusEntry."Reservation Status"::Surplus);`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012833` — `SurplusEntry.SETFILTER("Expected Receipt Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012834` — `SurplusEntry.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012839` — `SurplusEntry.SETFILTER("Shipment Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012840` — `SurplusEntry.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012843` — `SurplusEntry.SETFILTER("Lot No.",GetFieldFilter);`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012845` — `SurplusEntry.SETFILTER("Serial No.",GetFieldFilter);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012855` — `SurplusEntry.DELETE;`
- **record_validation** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012859` — `SurplusEntry.VALIDATE("Quantity (Base)",SurplusEntry."Quantity (Base)" + QtyToTrack);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012860` — `SurplusEntry.MODIFY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012868` — `EXIT(QtyToTrack);`

---

### Codeunit 99000845.SourceQuantity

- Depth: 2
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn → Codeunit 99000845.DeleteReservEntries → Codeunit 99000845.SourceQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3012963` — `EXIT(GetSourceRecordValue(ReservEntry,SetAsCurrent,0));`

---

### Page 6510.CalculateSums

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Page 6510.RegisterItemTrackingLines → Page 6510.CalculateSums
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6510.CheckLine

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Page 6510.RegisterItemTrackingLines → Page 6510.CheckLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) THEN → IF (SourceQuantityArray[1] < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311083` — `ERROR(Text002,Text003)`
- **error** — IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) THEN → IF (SourceQuantityArray[1] < 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311085` — `ERROR(Text002,Text004);`

---

### Page 6510.NextEntryNo

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Page 6510.RegisterItemTrackingLines → Page 6510.NextEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311196` — `EXIT(LastEntryNo);`

---

### Page 6510.SetSource

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Page 6510.RegisterItemTrackingLines → Page 6510.SetSource
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 24

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 9 |
| Table 337 | READ | 11 |
| Table 5406 | REF | 1 |
| Table 5741 | REF | 3 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310745` — `TempTrackingSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310746` — `TempItemTrackLineInsert.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310747` — `TempItemTrackLineModify.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310748` — `TempItemTrackLineDelete.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310750` — `TempReservEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310803-3310805` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310807` — `ReservEntry.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310808` — `ReservEntry.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310809` — `ReservEntry.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310810` — `ReservEntry.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310811` — `ReservEntry.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310812` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310819` — `ReservEntry.SETRANGE("Source Subtype",0);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310821` — `ReservEntry.SETRANGE("Source Subtype",1);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310822` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Ref. No.");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310823` — `ReservEntry.SETRANGE("Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310832-3310834` — `TrackingSpecification.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310836` — `TrackingSpecification.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310837` — `TrackingSpecification.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310838` — `TrackingSpecification.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310839` — `TrackingSpecification.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310840` — `TrackingSpecification.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310841` — `TrackingSpecification.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3310846` — `TempTrackingSpecification.INSERT;`

---

### Page 6510.SynchronizeLinkedSources

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Page 6510.RegisterItemTrackingLines → Page 6510.SynchronizeLinkedSources
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (CurrentSourceRowID = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3312054` — `EXIT(FALSE);`
- **exit** — IF (SecondSourceRowID = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3312056` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3312059` — `EXIT(TRUE);`

---

### Page 6510.UpdateUndefinedQty

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Page 6510.RegisterItemTrackingLines → Page 6510.UpdateUndefinedQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (ProdOrderLineHandling) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311107` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311108` — `EXIT(ABS(SourceQuantityArray[1]) >= ABS(TotalItemTrackingLine."Quantity (Base)"));`

---

### Page 6510.WriteToDatabase

- Depth: 2
- Call path: Codeunit 6500.SynchronizeItemTracking2 → Page 6510.RegisterItemTrackingLines → Page 6510.WriteToDatabase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Source-level effects by branch**

- **record_lookup** — IF (CurrentFormIsOpen) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311223` — `NoOfLines := TempItemTrackLineInsert.COUNT + TempItemTrackLineModify.COUNT + TempItemTrackLineDelete.COUNT;`
- **record_write** — IF (CurrentFormIsOpen) THEN → IF (TempItemTrackLineDelete.FIND('-')) THEN → IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311231` — `TempItemTrackLineModify.DELETE;`
- **record_write** — IF (CurrentFormIsOpen) THEN → IF (TempItemTrackLineDelete.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311233` — `TempItemTrackLineDelete.DELETEALL;`
- **record_lookup** — IF (CurrentFormIsOpen) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311236-3311241` — `FOR ModifyLoop := 1 TO 2 DO BEGIN
          IF TempItemTrackLineModify.FIND('-') THEN
            REPEAT
              IF xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.") THEN BEGIN
                // Process decreases before increases
                Decrease := (xTempItemTrackingLine."Quantity (Base)" > TempItemTrackLineModify."Quantity (Base)");`
- **record_write** — IF (CurrentFormIsOpen) THEN → IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311262` — `TempItemTrackLineModify.DELETE;`
- **record_write** — IF (CurrentFormIsOpen) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311266` — `TempItemTrackLineModify.DELETE;`
- **error** — IF (TempItemTrackLineInsert.FIND('-')) THEN → IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity (Base)")) THEN → IF (NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311282` — `ERROR(Text005);`
- **record_write** — IF (TempItemTrackLineInsert.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311289` — `TempItemTrackLineInsert.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311306` — `xTempItemTrackingLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311308` — `xTempItemTrackingLine.SETCURRENTKEY("Entry No.");`
- **record_write** — IF (FIND('-')) THEN → IF (RegisterChange(xTempItemTrackingLine,Rec,ChangeType::Modify,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311318` — `xTempItemTrackingLine.MODIFY;`
- **record_write** — IF (FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311324` — `xTempItemTrackingLine.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311334` — `xTempItemTrackingLine.INSERT;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311336` — `ERROR(Text005);`
- **commit** — IF (NOT BlockCommit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3311346` — `COMMIT;`

---

### Table 14.RequireReceive

- Depth: 2
- Call path: Codeunit 6500.ModifLocCode → Table 37.UpdateWithWarehouseShip → Table 14.RequireReceive
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1653` — `EXIT(Location."Require Receive");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1654` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1655` — `EXIT(WhseSetup."Require Receive");`

---

### Table 14.RequireShipment

- Depth: 2
- Call path: Codeunit 6500.ModifLocCode → Table 37.UpdateWithWarehouseShip → Table 14.RequireShipment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 5769 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1637` — `EXIT(Location."Require Shipment");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1638` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1639` — `EXIT(WhseSetup."Require Shipment");`

---

### Table 37.SetDefaultQuantity

- Depth: 2
- Call path: Codeunit 6500.ModifLocCode → Table 37.UpdateWithWarehouseShip → Table 37.SetDefaultQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 37.SignedXX

- Depth: 2
- Call path: Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn → Table 37.IsShipment → Table 37.SignedXX
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — CASE ("Document Type") = "Document Type"::Quote,
        "Document Type"::Order,
        "Document Type"::Invoice,
        "Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18135` — `EXIT(-Value);`
- **exit** — CASE ("Document Type") = "Document Type"::"Return Order",
        "Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18138` — `EXIT(Value);`

---

### Table 914.AsmExistsForPostedShipmentLine

- Depth: 2
- Call path: Codeunit 6500.RDITSalesShipment → Table 111.AsmToShipmentExists → Table 914.AsmExistsForPostedShipmentLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:98814` — `EXIT(FINDFIRST);`

---

## 4. Condition-to-data lineage

### Codeunit 6500.AddTempRecordToSet

IF condition: SignFactor <> 1
- Source: AllObjects.txt:2923951
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.FINDFIRST
- Source: AllObjects.txt:2923963
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SignFactor <> 1) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDFIRST
  - Incoming path 2: IF (SignFactor <> 1) = False
    - Unresolved incoming values: TempItemLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.AdjustQuantityRounding

IF condition: FloatingFactor < 1
- Source: AllObjects.txt:2924878
- Assignment provenance: path_specific; symbolic only, not evaluated
    - FloatingFactor := QtyToBeHandledBase / NonDistrQuantityBase (source line 2924876)
      - Upstream QtyToBeHandledBase has no tracked assignment on this path
      - Upstream NonDistrQuantityBase has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CalcWhseItemTrkgLine

CASE condition: WhseItemTrkgLine."Source Type"
- Source: AllObjects.txt:2924597
- Table field references:
  - WhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Put-away Qty. (Base)" > 0
- Source: AllObjects.txt:2924615
- Table field references:
  - WhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Put-away Qty. (Base) [Field 92, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line")
    - Unresolved incoming values: WhseItemTrkgLine."Put-away Qty. (Base)"
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line")
    - Unresolved incoming values: WhseItemTrkgLine."Put-away Qty. (Base)"
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line")
    - Unresolved incoming values: WhseItemTrkgLine."Put-away Qty. (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Pick Qty. (Base)" > 0
- Source: AllObjects.txt:2924617
- Table field references:
  - WhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Pick Qty. (Base) [Field 93, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True
    - Unresolved incoming values: WhseItemTrkgLine."Pick Qty. (Base)"
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True
    - Unresolved incoming values: WhseItemTrkgLine."Pick Qty. (Base)"
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True
    - Unresolved incoming values: WhseItemTrkgLine."Pick Qty. (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Registering
- Source: AllObjects.txt:2924620
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True
    - Unresolved incoming values: Registering
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True
    - Unresolved incoming values: Registering
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True
    - Unresolved incoming values: Registering
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Quantity (Base)" >= WhseItemTrkgLine."Quantity Handled (Base)"
- Source: AllObjects.txt:2924627
- Table field references:
  - WhseItemTrkgLine.Quantity (Base) Quantity Handled (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Posted Whse. Receipt Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True -> IF (NOT Registering) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", WhseItemTrkgLine."Quantity Handled (Base)"
  - Incoming path 2: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Whse. Internal Put-away Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True -> IF (NOT Registering) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", WhseItemTrkgLine."Quantity Handled (Base)"
  - Incoming path 3: CASE WhseItemTrkgLine."Source Type" IN (DATABASE::"Warehouse Shipment Line") -> IF (WhseItemTrkgLine."Put-away Qty. (Base)" > 0) = True -> IF (WhseItemTrkgLine."Pick Qty. (Base)" > 0) = True -> IF (NOT Registering) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", WhseItemTrkgLine."Quantity Handled (Base)"
  - 61 additional incoming paths omitted.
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

### Codeunit 6500.CallPostedItemTrackingForm

IF condition: NOT TempItemLedgEntry.ISEMPTY
- Source: AllObjects.txt:2923559
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CallPostedItemTrackingForm2

CASE condition: Type
- Source: AllObjects.txt:2923575
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subtype = 0
- Source: AllObjects.txt:2923583
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Type IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: Subtype
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemEntryRelation.FINDSET
- Source: AllObjects.txt:2923593
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Type IN (DATABASE::"Sales Line")
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - Incoming path 2: CASE Type IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - Incoming path 3: CASE Type IN (DATABASE::"Prod. Order Component")
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CallPostedItemTrackingForm3

IF condition: NOT TempItemLedgEntry.ISEMPTY
- Source: AllObjects.txt:2923613
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CallPostedItemTrackingForm4

CASE condition: Type
- Source: AllObjects.txt:2923635
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDSET
- Source: AllObjects.txt:2923650
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Type IN (DATABASE::"Prod. Order Line")
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 2: CASE Type IN (DATABASE::"Prod. Order Component")
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 3: CASE Type unmatched
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.ISEMPTY
- Source: AllObjects.txt:2923658
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Type IN (DATABASE::"Prod. Order Line") -> IF (ItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: TempItemLedgEntry.ISEMPTY
  - Incoming path 2: CASE Type IN (DATABASE::"Prod. Order Component") -> IF (ItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: TempItemLedgEntry.ISEMPTY
  - Incoming path 3: CASE Type unmatched -> IF (ItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: TempItemLedgEntry.ISEMPTY
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CheckItemTrkgInfBeforePost

IF condition: TempGlobalWhseItemTrkgLine.FIND('-')
- Source: AllObjects.txt:2926532
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLotInfo.INSERT
- Source: AllObjects.txt:2926540
- Table field references:
  - TempItemLotInfo.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: TempItemLotInfo.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLotInfo.FIND('-')
- Source: AllObjects.txt:2926544
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = True
  - Incoming path 2: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = False
  - Incoming path 3: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalWhseItemTrkgLine.FIND('-')
- Source: AllObjects.txt:2926548
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = True -> IF (TempItemLotInfo.FIND('-')) = True
  - Incoming path 2: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = False -> IF (TempItemLotInfo.FIND('-')) = True
  - Incoming path 3: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = False -> IF (TempItemLotInfo.FIND('-')) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalWhseItemTrkgLine."New Expiration Date" <> CheckExpDate
- Source: AllObjects.txt:2926558
- Table field references:
  - TempGlobalWhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).New Expiration Date [Field 6505, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = True -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: TempGlobalWhseItemTrkgLine."New Expiration Date", CheckExpDate
  - Incoming path 2: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = False -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: TempGlobalWhseItemTrkgLine."New Expiration Date", CheckExpDate
  - Incoming path 3: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = False -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: TempGlobalWhseItemTrkgLine."New Expiration Date", CheckExpDate
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ErrorFound
- Source: AllObjects.txt:2926567
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = True -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine."New Expiration Date" <> CheckExpDate) = True
    - Unresolved incoming values: ErrorFound
  - Incoming path 2: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = False -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine."New Expiration Date" <> CheckExpDate) = True
    - Unresolved incoming values: ErrorFound
  - Incoming path 3: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = False -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine."New Expiration Date" <> CheckExpDate) = True
    - Unresolved incoming values: ErrorFound
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalWhseItemTrkgLine.NEXT = 0
- Source: AllObjects.txt:2926568
- Table field references:
  - TempGlobalWhseItemTrkgLine.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = True -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine."New Expiration Date" <> CheckExpDate) = True -> IF (NOT ErrorFound) = True
    - Unresolved incoming values: TempGlobalWhseItemTrkgLine.NEXT
  - Incoming path 2: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = False -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine."New Expiration Date" <> CheckExpDate) = True -> IF (NOT ErrorFound) = True
    - Unresolved incoming values: TempGlobalWhseItemTrkgLine.NEXT
  - Incoming path 3: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = False -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine."New Expiration Date" <> CheckExpDate) = True -> IF (NOT ErrorFound) = True
    - Unresolved incoming values: TempGlobalWhseItemTrkgLine.NEXT
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ErrorFound
- Source: AllObjects.txt:2926573
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemLotInfo.INSERT) = True -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine."New Expiration Date" <> CheckExpDate) = True -> IF (NOT ErrorFound) = True -> IF (TempGlobalWhseItemTrkgLine.NEXT = 0) = True
    - Unresolved incoming values: ErrorFound
  - Incoming path 2: IF (TempItemLotInfo.INSERT) = False -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine."New Expiration Date" <> CheckExpDate) = True -> IF (NOT ErrorFound) = True -> IF (TempGlobalWhseItemTrkgLine.NEXT = 0) = True
    - Unresolved incoming values: ErrorFound
  - Incoming path 3: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = False -> IF (TempItemLotInfo.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempGlobalWhseItemTrkgLine."New Expiration Date" <> CheckExpDate) = True -> IF (NOT ErrorFound) = True -> IF (TempGlobalWhseItemTrkgLine.NEXT = 0) = True
    - Unresolved incoming values: ErrorFound
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CheckWhseItemTrkg

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2925172
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceItemTrkgLine.FINDSET
- Source: AllObjects.txt:2925179
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: SourceItemTrkgLine.FINDSET
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: SourceItemTrkgLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2925191
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: DATABASE
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: DATABASE
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False
    - Unresolved incoming values: DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine.FINDFIRST
- Source: AllObjects.txt:2925199
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDFIRST
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDFIRST
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2925213
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False
    - Unresolved incoming values: DATABASE
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False
    - Unresolved incoming values: DATABASE
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False
    - Unresolved incoming values: DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. (Base)" = "Qty. to Handle (Base)"
- Source: AllObjects.txt:2925225
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine.FINDSET
- Source: AllObjects.txt:2925235
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CheckWhseItemTrkgSetup

IF condition: Item."No." <> ItemNo
- Source: AllObjects.txt:2924847
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2924849
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.Code <> Item."Item Tracking Code"
- Source: AllObjects.txt:2924850
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Code [Field 1, Code10]
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF (Item."Item Tracking Code" <> '') = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SNRequired OR LNRequired) AND ShowError
- Source: AllObjects.txt:2924855
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 2924852)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 2924853)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 2924852)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 2924853)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 3: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = False
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 2924852)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 2924853)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CollectItemEntryRelation

IF condition: ItemEntryRelation.FINDSET
- Source: AllObjects.txt:2923937
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CollectItemTrkgInfWhseJnlLine

IF condition: WhseItemTrkgLinLocal.FINDSET
- Source: AllObjects.txt:2926515
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgLinLocal.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalWhseItemTrkgLine.INSERT
- Source: AllObjects.txt:2926519
- Table field references:
  - TempGlobalWhseItemTrkgLine.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLinLocal.FINDSET) = True
    - Unresolved incoming values: TempGlobalWhseItemTrkgLine.INSERT
  - Incoming path 2: IF (WhseItemTrkgLinLocal.FINDSET) = False
    - Unresolved incoming values: TempGlobalWhseItemTrkgLine.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CollectItemTrkgPerPstdDocLine

IF condition: ItemLedgEntry.FINDSET
- Source: AllObjects.txt:2926207
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyHandledItemTrkgToInvLine

IF condition: FromSalesLine.Type <> FromSalesLine.Type::Item
- Source: AllObjects.txt:2923770
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromSalesLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToSalesInvLine."Document Type"
- Source: AllObjects.txt:2923778
- Table field references:
  - ToSalesInvLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemEntryRelation.FINDSET
- Source: AllObjects.txt:2923795
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesLine.Type <> FromSalesLine.Type::Item) = True -> CASE ToSalesInvLine."Document Type" IN (ToSalesInvLine."Document Type"::Invoice)
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - Incoming path 2: IF (FromSalesLine.Type <> FromSalesLine.Type::Item) = True -> CASE ToSalesInvLine."Document Type" IN (ToSalesInvLine."Document Type"::"Credit Memo")
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - Incoming path 3: IF (FromSalesLine.Type <> FromSalesLine.Type::Item) = True -> CASE ToSalesInvLine."Document Type" unmatched
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyBase <> 0
- Source: AllObjects.txt:2923801
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesLine.Type <> FromSalesLine.Type::Item) = True -> CASE ToSalesInvLine."Document Type" IN (ToSalesInvLine."Document Type"::Invoice) -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 2923800)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (FromSalesLine.Type <> FromSalesLine.Type::Item) = True -> CASE ToSalesInvLine."Document Type" IN (ToSalesInvLine."Document Type"::"Credit Memo") -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 2923800)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (FromSalesLine.Type <> FromSalesLine.Type::Item) = True -> CASE ToSalesInvLine."Document Type" unmatched -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 2923800)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyHandledItemTrkgToInvLine2

IF condition: FromPurchLine.Type <> FromPurchLine.Type::Item
- Source: AllObjects.txt:2923825
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromPurchLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToPurchInvLine."Document Type"
- Source: AllObjects.txt:2923833
- Table field references:
  - ToPurchInvLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemEntryRelation.FINDSET
- Source: AllObjects.txt:2923850
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> CASE ToPurchInvLine."Document Type" IN (ToPurchInvLine."Document Type"::Invoice)
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - Incoming path 2: IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> CASE ToPurchInvLine."Document Type" IN (ToPurchInvLine."Document Type"::"Credit Memo")
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - Incoming path 3: IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> CASE ToPurchInvLine."Document Type" unmatched
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyBase <> 0
- Source: AllObjects.txt:2923856
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> CASE ToPurchInvLine."Document Type" IN (ToPurchInvLine."Document Type"::Invoice) -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 2923855)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> CASE ToPurchInvLine."Document Type" IN (ToPurchInvLine."Document Type"::"Credit Memo") -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 2923855)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> CASE ToPurchInvLine."Document Type" unmatched -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 2923855)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyHandledItemTrkgToServLine

IF condition: FromServLine.Type <> FromServLine.Type::Item
- Source: AllObjects.txt:2923880
- Table field references:
  - FromServLine -> Table 5902 (Service Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, Item, Resource, Cost, G/L Account]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromServLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToServLine."Document Type"
- Source: AllObjects.txt:2923888
- Table field references:
  - ToServLine -> Table 5902 (Service Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemEntryRelation.FINDSET
- Source: AllObjects.txt:2923899
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServLine.Type <> FromServLine.Type::Item) = True -> CASE ToServLine."Document Type" IN (ToServLine."Document Type"::Invoice)
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - Incoming path 2: IF (FromServLine.Type <> FromServLine.Type::Item) = True -> CASE ToServLine."Document Type" unmatched
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - Incoming path 3: IF (FromServLine.Type <> FromServLine.Type::Item) = False -> CASE ToServLine."Document Type" IN (ToServLine."Document Type"::Invoice)
    - Unresolved incoming values: ItemEntryRelation.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyBase <> 0
- Source: AllObjects.txt:2923905
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServLine.Type <> FromServLine.Type::Item) = True -> CASE ToServLine."Document Type" IN (ToServLine."Document Type"::Invoice) -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 2923904)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (FromServLine.Type <> FromServLine.Type::Item) = True -> CASE ToServLine."Document Type" unmatched -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 2923904)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (FromServLine.Type <> FromServLine.Type::Item) = False -> CASE ToServLine."Document Type" IN (ToServLine."Document Type"::Invoice) -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 2923904)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyInfoComment

IF condition: SerialLotNo = NewSerialLotNo
- Source: AllObjects.txt:2925301
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialLotNo, NewSerialLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTrackingComment1.ISEMPTY
- Source: AllObjects.txt:2925309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SerialLotNo = NewSerialLotNo) = True
    - Unresolved incoming values: ItemTrackingComment1.ISEMPTY
  - Incoming path 2: IF (SerialLotNo = NewSerialLotNo) = False
    - Unresolved incoming values: ItemTrackingComment1.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingComment.ISEMPTY
- Source: AllObjects.txt:2925317
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SerialLotNo = NewSerialLotNo) = True -> IF (NOT ItemTrackingComment1.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingComment.ISEMPTY
  - Incoming path 2: IF (SerialLotNo = NewSerialLotNo) = False -> IF (NOT ItemTrackingComment1.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingComment.ISEMPTY
  - Incoming path 3: IF (SerialLotNo = NewSerialLotNo) = True -> IF (NOT ItemTrackingComment1.ISEMPTY) = False
    - Unresolved incoming values: ItemTrackingComment.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingComment.FINDSET
- Source: AllObjects.txt:2925320
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SerialLotNo = NewSerialLotNo) = True -> IF (NOT ItemTrackingComment1.ISEMPTY) = True -> IF (ItemTrackingComment.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingComment.FINDSET
  - Incoming path 2: IF (SerialLotNo = NewSerialLotNo) = False -> IF (NOT ItemTrackingComment1.ISEMPTY) = True -> IF (ItemTrackingComment.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingComment.FINDSET
  - Incoming path 3: IF (SerialLotNo = NewSerialLotNo) = True -> IF (NOT ItemTrackingComment1.ISEMPTY) = False -> IF (ItemTrackingComment.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingComment.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn

IF condition: (ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)
- Source: AllObjects.txt:2926095
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - ToPurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine.Type, ToPurchLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: AllObjects.txt:2926100
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: AllObjects.txt:2926103
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True
    - FillExactCostRevLink := ToPurchLine.Signed(ToPurchLine."Quantity (Base)") < 0 (source line 2926101)
      - Upstream ToPurchLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True
    - FillExactCostRevLink := ToPurchLine.Signed(ToPurchLine."Quantity (Base)") < 0 (source line 2926101)
      - Upstream ToPurchLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False
    - Unresolved incoming values: FillExactCostRevLink
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::"Credit Memo"]) AND            (ToPurchLine."Job No." <> '')
- Source: AllObjects.txt:2926104
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
  - ToPurchLine -> Table 39 (Purchase Line).Job No. [Field 45, Code20]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ToPurchLine."Document Type", ToPurchLine."Job No."
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ToPurchLine."Document Type", ToPurchLine."Job No."
  - Incoming path 3: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ToPurchLine."Document Type", ToPurchLine."Job No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLine."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2926115
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 3: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Expected Receipt Date" = 0D
- Source: AllObjects.txt:2926120
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Expected Receipt Date [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - Incoming path 3: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True
    - Unresolved incoming values: ToPurchLine."Expected Receipt Date"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Document Type" IN                [ToPurchLine."Document Type"::Order,ToPurchLine."Document Type"::"Return Order"]
- Source: AllObjects.txt:2926139
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - Incoming path 3: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True
    - Unresolved incoming values: ToPurchLine."Document Type"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LinkThisEntry AND ("Lot No." = '')
- Source: AllObjects.txt:2926146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True -> IF (ToPurchLine."Document Type" IN                [ToPurchLine."Document Type"::Order,ToPurchLine."Docu…) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 2: IF (FillExactCostRevLink) = True -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True -> IF (ToPurchLine."Document Type" IN                [ToPurchLine."Document Type"::Order,ToPurchLine."Docu…) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 3: IF (FillExactCostRevLink) = False -> IF (FillExactCostRevLink) = True -> IF ((ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::…) = True -> IF (ToPurchLine."Document Type" IN              [ToPurchLine."Document Type"::"Return Order",ToPurchLin…) = True -> IF (ToPurchLine."Expected Receipt Date" = 0D) = True -> IF (ToPurchLine."Document Type" IN                [ToPurchLine."Document Type"::Order,ToPurchLine."Docu…) = True
    - Unresolved incoming values: LinkThisEntry
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine."Job No." = ''
- Source: AllObjects.txt:2926150
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Job No. [Field 45, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ToPurchLine."Job No."
  - Incoming path 2: CASE 
    - Unresolved incoming values: ToPurchLine."Job No."
  - Incoming path 3: CASE 
    - Unresolved incoming values: ToPurchLine."Job No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.Positive
- Source: AllObjects.txt:2926158
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE 
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 2926156)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE 
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 2926156)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE 
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 2926156)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: AllObjects.txt:2926166
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE 
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE 
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 3: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE 
    - Unresolved incoming values: FillExactCostRevLink
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LinkThisEntry
- Source: AllObjects.txt:2926167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 2: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 3: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MissingExCostRevLink
- Source: AllObjects.txt:2926169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - Incoming path 2: IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - Incoming path 3: IF (ToPurchLine."Job No." = '') = True -> CASE  -> IF (ReservEntry.Positive) = True -> CASE  -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink AND NOT LinkThisEntry
- Source: AllObjects.txt:2926185
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True -> IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, LinkThisEntry
  - Incoming path 2: IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True -> IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, LinkThisEntry
  - Incoming path 3: IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True -> IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, LinkThisEntry
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink AND NOT MissingExCostRevLink
- Source: AllObjects.txt:2926189
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT LinkThisEntry) = True -> CASE 
    - MissingExCostRevLink := TRUE (source line 2926186)
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: CASE  -> CASE 
    - MissingExCostRevLink := TRUE (source line 2926186)
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 3: IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT LinkThisEntry) = True -> CASE 
    - MissingExCostRevLink := TRUE (source line 2926186)
    - Unresolved incoming values: FillExactCostRevLink
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: AllObjects.txt:2926193
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT LinkThisEntry) = True -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT LinkThisEntry) = True -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn

IF condition: (ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)
- Source: AllObjects.txt:2925991
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - ToSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: AllObjects.txt:2925996
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLine."Document Type"::"Credit Memo"]
- Source: AllObjects.txt:2926005
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Credit Memo - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False
    - Unresolved incoming values: ToSalesLine."Document Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Document Type"::"Return Order"]
- Source: AllObjects.txt:2926026
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True
    - Unresolved incoming values: ToSalesLine."Document Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: AllObjects.txt:2926033
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True
    - Unresolved incoming values: FillExactCostRevLink
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.Positive
- Source: AllObjects.txt:2926039
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 2926037)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 2926037)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 2926037)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: AllObjects.txt:2926047
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True
    - Unresolved incoming values: FillExactCostRevLink
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LinkThisEntry
- Source: AllObjects.txt:2926048
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 2: IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - Incoming path 3: IF (FillExactCostRevLink) = False -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True
    - Unresolved incoming values: LinkThisEntry
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MissingExCostRevLink
- Source: AllObjects.txt:2926050
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - Incoming path 2: IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - Incoming path 3: IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True -> IF (ReservEntry.Positive) = True -> IF (FillExactCostRevLink) = True -> IF (LinkThisEntry) = True
    - Unresolved incoming values: MissingExCostRevLink
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink AND NOT MissingExCostRevLink
- Source: AllObjects.txt:2926070
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, MissingExCostRevLink
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, MissingExCostRevLink
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: FillExactCostRevLink, MissingExCostRevLink
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: AllObjects.txt:2926074
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 2: CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - Incoming path 3: CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT MissingExCostRevLink) = True
    - Unresolved incoming values: FromShptOrRcpt
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyItemTracking3

IF condition: SkipReservation
- Source: AllObjects.txt:2923728
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipReservation
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET
- Source: AllObjects.txt:2923730
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SkipReservation) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - Incoming path 2: IF (SkipReservation) = False
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SwapSign
- Source: AllObjects.txt:2923736
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SkipReservation) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: SwapSign
  - Incoming path 2: IF (SkipReservation) = False -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: SwapSign
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntry.FINDSET
- Source: AllObjects.txt:2923751
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SkipReservation) = True -> IF (ReservEntry.FINDSET) = True -> IF (SwapSign) = True
    - Unresolved incoming values: TempReservEntry.FINDSET
  - Incoming path 2: IF (SkipReservation) = False -> IF (ReservEntry.FINDSET) = True -> IF (SwapSign) = True
    - Unresolved incoming values: TempReservEntry.FINDSET
  - Incoming path 3: IF (SkipReservation) = True -> IF (ReservEntry.FINDSET) = True -> IF (SwapSign) = False
    - Unresolved incoming values: TempReservEntry.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyLotNoInformation

IF condition: NewLotNoInfo.GET(LotNoInfo."Item No.",LotNoInfo."Variant Code",NewLotNo)
- Source: AllObjects.txt:2925253
- Table field references:
  - LotNoInfo -> Table 6505 (Lot No. Information).Item No. [Field 1, Code20]
  - LotNoInfo -> Table 6505 (Lot No. Information).Variant Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNoInfo."Item No.", LotNoInfo."Variant Code", NewLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(text008,FALSE,LotNoInfo.TABLECAPTION,LotNoInfo.FIELDCAPTION("Lot No."),NewLotNo)
- Source: AllObjects.txt:2925254
- Table field references:
  - LotNoInfo.TABLECAPTION: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewLotNoInfo.GET(LotNoInfo."Item No.",LotNoInfo."Variant Code",NewLotNo)) = True
    - Unresolved incoming values: text008, LotNoInfo.TABLECAPTION, NewLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopySerialNoInformation

IF condition: NewSerialNoInfo.GET(SerialNoInfo."Item No.",SerialNoInfo."Variant Code",NewSerialNo)
- Source: AllObjects.txt:2925277
- Table field references:
  - SerialNoInfo -> Table 6504 (Serial No. Information).Item No. [Field 1, Code20]
  - SerialNoInfo -> Table 6504 (Serial No. Information).Variant Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNoInfo."Item No.", SerialNoInfo."Variant Code", NewSerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(text008,FALSE,SerialNoInfo.TABLECAPTION,SerialNoInfo.FIELDCAPTION("Serial No."),NewSerialNo)
- Source: AllObjects.txt:2925278
- Table field references:
  - SerialNoInfo.TABLECAPTION: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewSerialNoInfo.GET(SerialNoInfo."Item No.",SerialNoInfo."Variant Code",NewSerialNo)) = True
    - Unresolved incoming values: text008, SerialNoInfo.TABLECAPTION, NewSerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CreateWhseItemTrkgBatch

CASE condition: SourceType
- Source: AllObjects.txt:2924502
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceItemTrackingLine.FINDSET
- Source: AllObjects.txt:2924513
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Prod. Order Component")
    - Unresolved incoming values: SourceItemTrackingLine.FINDSET
  - Incoming path 2: CASE SourceType unmatched
    - Unresolved incoming values: SourceItemTrackingLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CreateWhseItemTrkgForReceipt

IF condition: WhseItemTrackingLine.FINDLAST
- Source: AllObjects.txt:2924449
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrackingLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemEntryRelation.FINDSET
- Source: AllObjects.txt:2924458
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrackingLine.FINDLAST) = True
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
  - Incoming path 2: IF (WhseItemTrackingLine.FINDLAST) = False
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. (Base)" = "Qty. to Handle (Base)"
- Source: AllObjects.txt:2924477
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrackingLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = True
  - Incoming path 2: IF (WhseItemTrackingLine.FINDLAST) = False -> IF (WhseItemEntryRelation.FINDSET) = True
  - Incoming path 3: IF (WhseItemTrackingLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CreateWhseItemTrkgForResEntry

IF condition: NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::Reservation) OR               IsResEntryReservedAgainstInventory(SourceItemTrackingLine))
- Source: AllObjects.txt:2924527
- Table field references:
  - SourceItemTrackingLine -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceItemTrackingLine."Reservation Status", SourceItemTrackingLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')
- Source: AllObjects.txt:2924532
- Table field references:
  - SourceItemTrackingLine -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
  - SourceItemTrackingLine -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = True
    - Unresolved incoming values: SourceItemTrackingLine."Serial No.", SourceItemTrackingLine."Lot No."
  - Incoming path 2: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = False
    - Unresolved incoming values: SourceItemTrackingLine."Serial No.", SourceItemTrackingLine."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrackingLine.FINDLAST
- Source: AllObjects.txt:2924539
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = True -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = True
    - Unresolved incoming values: WhseItemTrackingLine.FINDLAST
  - Incoming path 2: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = False -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = True
    - Unresolved incoming values: WhseItemTrackingLine.FINDLAST
  - Incoming path 3: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = True -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = False
    - Unresolved incoming values: WhseItemTrackingLine.FINDLAST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseWkshLine."Qty. (Base)" = WhseWkshLine."Qty. to Handle (Base)"
- Source: AllObjects.txt:2924586
- Table field references:
  - WhseWkshLine.Qty. (Base) Qty. to Handle (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = True -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = True -> IF (WhseItemTrackingLine.FINDLAST) = True
    - Unresolved incoming values: WhseWkshLine."Qty. (Base)", WhseWkshLine."Qty. to Handle (Base)"
  - Incoming path 2: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = False -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = True -> IF (WhseItemTrackingLine.FINDLAST) = True
    - Unresolved incoming values: WhseWkshLine."Qty. (Base)", WhseWkshLine."Qty. to Handle (Base)"
  - Incoming path 3: IF (NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::R…) = True -> IF ((SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')) = False -> IF (WhseItemTrackingLine.FINDLAST) = True
    - Unresolved incoming values: WhseWkshLine."Qty. (Base)", WhseWkshLine."Qty. to Handle (Base)"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.DecomposeRowID

IF condition: Char = '"'
- Source: AllObjects.txt:2923490
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Char
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Count = 0
- Source: AllObjects.txt:2923494
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Char = '"') = False
    - Unresolved incoming values: Count
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Count MOD 2 = 1
- Source: AllObjects.txt:2923497
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Char = '"') = False -> IF (Count = 0) = False
    - Unresolved incoming values: Count
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoWriteSinceLastNext AND (Char = ';')
- Source: AllObjects.txt:2923501
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Char = '"') = False -> IF (Count = 0) = False -> IF (Count MOD 2 = 1) = False
    - Unresolved incoming values: NoWriteSinceLastNext, Char
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Next
- Source: AllObjects.txt:2923515
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Char = '"') = True
    - Unresolved incoming values: Next
  - Incoming path 2: IF (Char = '"') = False -> IF (Count = 0) = True
    - Unresolved incoming values: Next
  - Incoming path 3: IF (Char = '"') = False -> IF (Count = 0) = False -> IF (Count MOD 2 = 1) = True
    - Next := (Char = ';') (source line 2923498)
      - Upstream Char has no tracked assignment on this path
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Write
- Source: AllObjects.txt:2923520
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Char = '"') = True -> IF (Next) = True
    - Write := FALSE (source line 2923491)
  - Incoming path 2: IF (Char = '"') = False -> IF (Count = 0) = True -> IF (Next) = True
    - Write := NOT Next (source line 2923510)
      - Depends on Next assigned FALSE at line 2923517
  - Incoming path 3: IF (Char = '"') = False -> IF (Count = 0) = False -> IF (Count MOD 2 = 1) = True -> IF (Next) = True
    - Write := NOT Next (source line 2923510)
      - Depends on Next assigned FALSE at line 2923517
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.DeleteItemEntryRelation

IF condition: NOT DeleteAllDocLines
- Source: AllObjects.txt:2924041
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DeleteAllDocLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemEntryRelation.ISEMPTY
- Source: AllObjects.txt:2924043
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DeleteAllDocLines) = True
    - Unresolved incoming values: ItemEntryRelation.ISEMPTY
  - Incoming path 2: IF (NOT DeleteAllDocLines) = False
    - Unresolved incoming values: ItemEntryRelation.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.DeleteValueEntryRelation

IF condition: NOT ValueEntryRelation.ISEMPTY
- Source: AllObjects.txt:2924053
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueEntryRelation.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.DeleteWhseItemTrkgLines

IF condition: RelatedToLine
- Source: AllObjects.txt:2924327
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RelatedToLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2924334
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RelatedToLine) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (RelatedToLine) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ExistingExpirationDate

IF condition: NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)
- Source: AllObjects.txt:2925356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Variant, LotNo, SerialNo, ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)
- Source: AllObjects.txt:2925364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry.ISEMPTY
- Source: AllObjects.txt:2925367
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ExistingExpirationDateAndQty

IF condition: NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)
- Source: AllObjects.txt:2925377
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Variant, LotNo, SerialNo, ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDSET
- Source: AllObjects.txt:2925381
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ExistingWarrantyDate

IF condition: NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)
- Source: AllObjects.txt:2925391
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Variant, LotNo, SerialNo, ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.FillTrackingSpecBuffer

IF condition: TempTrackingSpecBuffer.FINDLAST
- Source: AllObjects.txt:2925871
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecBuffer.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingExistsInBuffer(TempTrackingSpecBuffer,Type,Subtype,ID,BatchName,ProdOrderLine,RefNo,LN,SN)
- Source: AllObjects.txt:2925874
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecBuffer.FINDLAST) = True
    - Unresolved incoming values: TempTrackingSpecBuffer, Type, Subtype, ID, BatchName, ProdOrderLine, RefNo, LN (+1 more)
  - Incoming path 2: IF (TempTrackingSpecBuffer.FINDLAST) = False
    - Unresolved incoming values: TempTrackingSpecBuffer, Type, Subtype, ID, BatchName, ProdOrderLine, RefNo, LN (+1 more)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.FillTrackingSpecBufferFromILE

IF condition: TempItemLedgEntry.FINDSET
- Source: AllObjects.txt:2925891
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.FindInInventory

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2924067
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.FindReservEntries

IF condition: ReservEntry.FINDSET
- Source: AllObjects.txt:2925774
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.FindTrackingEntries

IF condition: TrackingSpec.FINDSET
- Source: AllObjects.txt:2925790
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpec.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.GetItemTrackingSettings

IF condition: ItemTrackingCode.Code = ''
- Source: AllObjects.txt:2923111
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemTrackingCode.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking"
- Source: AllObjects.txt:2923123
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
  - Incoming path 2: IF (ItemTrackingCode.Code = '') = False
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: EntryType
- Source: AllObjects.txt:2923126
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923128
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::Purchase)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923133
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::Sale)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923138
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::"Positive Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923143
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::"Negative Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923150
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::Consumption,EntryType::Output)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923155
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::"Assembly Consumption",EntryType::"Assembly Output")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."Lot Specific Tracking"
- Source: AllObjects.txt:2923161
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = True -> IF (ItemTrackingCode."SN Specific Tracking") = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 2: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 3: IF (ItemTrackingCode.Code = '') = True -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::Purchase) -> IF (Inbound) = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking"
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: EntryType
- Source: AllObjects.txt:2923164
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923166
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::Purchase)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923171
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::Sale)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923176
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::"Positive Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923181
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::"Negative Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923188
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::Consumption,EntryType::Output)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: AllObjects.txt:2923193
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::"Assembly Consumption",EntryType::"Assembly Output")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.GetLotSNDataSet

IF condition: LotNo <> ''
- Source: AllObjects.txt:2925337
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2925340
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry.ISEMPTY
- Source: AllObjects.txt:2925344
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 2: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 3: IF (LotNo <> '') = False -> IF (SerialNo <> '') = False
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.GetWhseExpirationDate

IF condition: EntriesExist
- Source: AllObjects.txt:2925477
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EntriesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntriesExist
- Source: AllObjects.txt:2925481
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EntriesExist) = True
    - Unresolved incoming values: EntriesExist
  - Incoming path 2: IF (EntriesExist) = False
    - Unresolved incoming values: EntriesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.GetWhseWarrantyDate

IF condition: EntriesExist
- Source: AllObjects.txt:2925493
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EntriesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntriesExist
- Source: AllObjects.txt:2925497
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EntriesExist) = True
    - Unresolved incoming values: EntriesExist
  - Incoming path 2: IF (EntriesExist) = False
    - Unresolved incoming values: EntriesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.InitTrackingSpecification

IF condition: PostedWhseReceiptLine.FINDSET
- Source: AllObjects.txt:2924394
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedWhseReceiptLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2924404
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False
    - SourceType := WhseManagement.GetSourceType(WhseWkshLine) (source line 2924390)
      - Upstream WhseWkshLine has no tracked assignment on this path
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FINDSET
- Source: AllObjects.txt:2924415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDSET
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDSET
  - Incoming path 3: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: WhseItemTrkgLine.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]
- Source: AllObjects.txt:2924419
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 3: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (WhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempWhseItemTrkgLine.ISEMPTY
- Source: AllObjects.txt:2924424
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True -> IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.ISEMPTY
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (WhseItemTrkgLine.FINDSET) = True -> IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.ISEMPTY
  - Incoming path 3: IF (PostedWhseReceiptLine.FINDSET) = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (WhseItemTrkgLine.FINDSET) = True -> IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) = True
    - Unresolved incoming values: TempWhseItemTrkgLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceType
- Source: AllObjects.txt:2924427
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.InsertTrackingSpecification

IF condition: TrackingSpecification2.FINDLAST
- Source: AllObjects.txt:2923087
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification2.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.InsertWhseItemTrkgLines

IF condition: WhseItemTrkgLine.FINDLAST
- Source: AllObjects.txt:2924685
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemEntryRelation.FINDSET
- Source: AllObjects.txt:2924698
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLine.FINDLAST) = True
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
  - Incoming path 2: IF (WhseItemTrkgLine.FINDLAST) = False
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseItemTrkgLine.FINDFIRST
- Source: AllObjects.txt:2924712
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
  - Incoming path 2: IF (WhseItemTrkgLine.FINDLAST) = False -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.IsOrderNetworkEntity

CASE condition: Type
- Source: AllObjects.txt:2924009
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.IsResEntryReservedAgainstATO

IF condition: (ReservationEntry."Source Type" <> DATABASE::"Sales Line") OR          (ReservationEntry."Source Subtype" <> SalesLine."Document Type"::Order) OR          (NOT SalesLine.GET(ReservationEntry."Source Subtype",ReservationEntry."Source ID",Re…
- Source: AllObjects.txt:2923454
- Table field references:
  - ReservationEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ReservationEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - ReservationEntry -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - ReservationEntry -> Table 337 (Reservation Entry).Source Ref. No. [Field 15, Integer]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservationEntry."Source Type", DATABASE, ReservationEntry."Source Subtype", SalesLine."Document Type", ReservationEntry."Source ID", ReservationEntry."Source Ref. No.", SalesLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservationEntry2."Source Type" <> DATABASE::"Assembly Header") OR          (ReservationEntry2."Source Subtype" <> AssembleToOrderLink."Assembly Document Type") OR          (ReservationEntry2."Source ID" <> AssembleToOrderLink."Assembly D…
- Source: AllObjects.txt:2923462
- Table field references:
  - ReservationEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ReservationEntry2 -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
  - AssembleToOrderLink -> Table 904 (Assemble-to-Order Link).Assembly Document Type [Field 1, Option]
  - ReservationEntry2 -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - AssembleToOrderLink -> Table 904 (Assemble-to-Order Link).Assembly Document No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ReservationEntry."Source Type" <> DATABASE::"Sales Line") OR          (ReservationEntry."Source Su…) = True
    - Unresolved incoming values: ReservationEntry2."Source Type", DATABASE, ReservationEntry2."Source Subtype", AssembleToOrderLink."Assembly Document Type", ReservationEntry2."Source ID", AssembleToOrderLink."Assembly Document No."
  - Incoming path 2: IF ((ReservationEntry."Source Type" <> DATABASE::"Sales Line") OR          (ReservationEntry."Source Su…) = False
    - Unresolved incoming values: ReservationEntry2."Source Type", DATABASE, ReservationEntry2."Source Subtype", AssembleToOrderLink."Assembly Document Type", ReservationEntry2."Source ID", AssembleToOrderLink."Assembly Document No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.IsResEntryReservedAgainstInventory

IF condition: (ReservationEntry."Reservation Status" <> ReservationEntry."Reservation Status"::Reservation) OR          ReservationEntry.Positive
- Source: AllObjects.txt:2923436
- Table field references:
  - ReservationEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
  - ReservationEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservationEntry."Reservation Status", ReservationEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservationEntry2."Source Type" = DATABASE::"Item Ledger Entry"
- Source: AllObjects.txt:2923442
- Table field references:
  - ReservationEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ReservationEntry."Reservation Status" <> ReservationEntry."Reservation Status"::Reservation) OR   …) = True
    - Unresolved incoming values: ReservationEntry2."Source Type", DATABASE
  - Incoming path 2: IF ((ReservationEntry."Reservation Status" <> ReservationEntry."Reservation Status"::Reservation) OR   …) = False
    - Unresolved incoming values: ReservationEntry2."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ItemTrackingExistsInBuffer

IF condition: NOT TempTrackingSpecBuffer.ISEMPTY
- Source: AllObjects.txt:2925838
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecBuffer.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ItemTrackingOption

IF condition: LotNo <> ''
- Source: AllObjects.txt:2925546
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2925549
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: AllObjects.txt:2925550
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ItemTrkgIsManagedByWhse

IF condition: NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",                        DATABASE::"Transfer Line",                        DATABASE::"Assembly Header",                        DATABASE::"Assembly Line",…
- Source: AllObjects.txt:2924779
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))
- Source: AllObjects.txt:2924789
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True
    - Unresolved incoming values: LocationCode
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SNRequired OR LNRequired)
- Source: AllObjects.txt:2924793
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True
    - SNRequired := FALSE (source line 2924792)
    - LNRequired := FALSE (source line 2924792)
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True
    - SNRequired := FALSE (source line 2924792)
    - LNRequired := FALSE (source line 2924792)
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False
    - SNRequired := FALSE (source line 2924792)
    - LNRequired := FALSE (source line 2924792)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShipmentLine.ISEMPTY
- Source: AllObjects.txt:2924802
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True
    - Unresolved incoming values: WhseShipmentLine.ISEMPTY
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True
    - Unresolved incoming values: WhseShipmentLine.ISEMPTY
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False -> IF (NOT (SNRequired OR LNRequired)) = True
    - Unresolved incoming values: WhseShipmentLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]
- Source: AllObjects.txt:2924810
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True
    - Unresolved incoming values: Type, DATABASE
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True
    - Unresolved incoming values: Type, DATABASE
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True
    - Unresolved incoming values: Type, DATABASE
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseWkshLine.FINDFIRST
- Source: AllObjects.txt:2924815
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True
    - Unresolved incoming values: WhseWkshLine.FINDFIRST
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True
    - Unresolved incoming values: WhseWkshLine.FINDFIRST
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True
    - Unresolved incoming values: WhseWkshLine.FINDFIRST
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")
- Source: AllObjects.txt:2924816
- Table field references:
  - WhseWkshLine -> Table 7326 (Whse. Worksheet Line).Worksheet Template Name [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True
    - Unresolved incoming values: WhseWkshLine."Worksheet Template Name"
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True
    - Unresolved incoming values: WhseWkshLine."Worksheet Template Name"
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True
    - Unresolved incoming values: WhseWkshLine."Worksheet Template Name"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick
- Source: AllObjects.txt:2924817
- Table field references:
  - WhseWkshTemplate -> Table 7328 (Whse. Worksheet Template).Type [Field 3, Option]
- Option member: Type::Pick - resolved; allowed values: Put-away, Pick, Movemen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True
    - Unresolved incoming values: WhseWkshTemplate.Type
  - Incoming path 2: IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True
    - Unresolved incoming values: WhseWkshTemplate.Type
  - Incoming path 3: IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True
    - Unresolved incoming values: WhseWkshTemplate.Type
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]
- Source: AllObjects.txt:2924825
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick) = True
    - Unresolved incoming values: Type, DATABASE
  - Incoming path 2: IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick) = True
    - Unresolved incoming values: Type, DATABASE
  - Incoming path 3: IF (NOT (SNRequired OR LNRequired)) = True -> IF (NOT WhseShipmentLine.ISEMPTY) = True -> IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) = True -> IF (WhseWkshLine.FINDFIRST) = True -> IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) = True -> IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick) = True
    - Unresolved incoming values: Type, DATABASE
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FINDFIRST
- Source: AllObjects.txt:2924830
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: WhseActivLine.FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: WhseActivLine.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: WhseActivLine.FINDFIRST
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Activity Type" IN [WhseActivLine."Activity Type"::Pick,                                              WhseActivLine."Activity Type"::"Invt. Put-away",                                              WhseActivLine."Activity Type"…
- Source: AllObjects.txt:2924831
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Put-away - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (WhseActivLine.FINDFIRST) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 2: CASE  -> IF (WhseActivLine.FINDFIRST) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 3: CASE  -> IF (WhseActivLine.FINDFIRST) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ItemTrkgQtyPostedOnSource

IF condition: NOT TrackingSpecification.ISEMPTY
- Source: AllObjects.txt:2926401
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.ISEMPTY
- Source: AllObjects.txt:2926414
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 2: IF (NOT TrackingSpecification.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Type" = DATABASE::"Transfer Line"
- Source: AllObjects.txt:2926420
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecification.ISEMPTY) = True -> IF (NOT ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: DATABASE
  - Incoming path 2: IF (NOT TrackingSpecification.ISEMPTY) = False -> IF (NOT ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: DATABASE
  - Incoming path 3: IF (NOT TrackingSpecification.ISEMPTY) = True -> IF (NOT ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.LookupLotSerialNoInfo

CASE condition: LookupType
- Source: AllObjects.txt:2923057
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SerialNoInfo.GET(ItemNo,Variant,LookupNo)
- Source: AllObjects.txt:2923060
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupType IN (LookupType::"Serial No.")
    - Unresolved incoming values: ItemNo, Variant, LookupNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT LotNoInfo.GET(ItemNo,Variant,LookupNo)
- Source: AllObjects.txt:2923066
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupType IN (LookupType::"Lot No.")
    - Unresolved incoming values: ItemNo, Variant, LookupNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ModifLocCode

IF condition: SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)
- Source: AllObjects.txt:2926637
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - SalesLine -> Table 37 (Sales Line).Document No. [Field 3, Code20]
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Open - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Document Type", SalesLine."Document No.", SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND          ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"          AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")
- Source: AllObjects.txt:2926639
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesLine -> Table 37 (Sales Line).Outstanding Quantity [Field 16, Decimal]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHe…) = True
    - Unresolved incoming values: SalesLine.Type, SalesLine."No.", Item."Item Tracking Code", ItemTrackingCode."Lot Specific Tracking", SalesLine.Quantity, SalesLine."Outstanding Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine."Location Code" = NewLoc) AND (SalesLine.Owner = NewOwner)
- Source: AllObjects.txt:2926642
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
  - SalesLine -> Table 37 (Sales Line).Owner [Field 50008, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHe…) = True -> IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND          ItemTrackingCode.G…) = True
    - Unresolved incoming values: SalesLine."Location Code", NewLoc, SalesLine.Owner, NewOwner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")
- Source: AllObjects.txt:2926654
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
  - SalesLine -> Table 37 (Sales Line).Outstanding Quantity [Field 16, Decimal]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHe…) = True -> IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND          ItemTrackingCode.G…) = False
    - Unresolved incoming values: SalesLine.Type, SalesLine."No.", SalesLine.Quantity, SalesLine."Outstanding Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ModifyTemp337SetIfTransfer

IF condition: TempReservEntry."Source Type" = DATABASE::"Transfer Line"
- Source: AllObjects.txt:2925026
- Table field references:
  - TempReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntry."Source Subtype" = 0
- Source: AllObjects.txt:2925029
- Table field references:
  - TempReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") = True
    - Unresolved incoming values: TempReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITPurchase

IF condition: NOT PurchaseLine.ISEMPTY
- Source: AllObjects.txt:2925594
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITSales

IF condition: NOT SalesLine.ISEMPTY
- Source: AllObjects.txt:2925619
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITSalesInvoice

IF condition: NOT SalesInvoiceLine.ISEMPTY
- Source: AllObjects.txt:2925705
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesInvoiceLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITSalesShipment

IF condition: NOT SalesShipmentLine.ISEMPTY
- Source: AllObjects.txt:2925672
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesShipmentLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RetrieveAsmItemTracking
- Source: AllObjects.txt:2925683
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShipmentLine.ISEMPTY) = True
    - Unresolved incoming values: RetrieveAsmItemTracking
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)
- Source: AllObjects.txt:2925684
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShipmentLine.ISEMPTY) = True -> IF (RetrieveAsmItemTracking) = True
    - Unresolved incoming values: PostedAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedAsmLine.FINDSET
- Source: AllObjects.txt:2925686
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShipmentLine.ISEMPTY) = True -> IF (RetrieveAsmItemTracking) = True -> IF (SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True
    - Unresolved incoming values: PostedAsmLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITService

IF condition: NOT ServLine.ISEMPTY
- Source: AllObjects.txt:2925645
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITServiceInvoice

IF condition: NOT ServInvLine.ISEMPTY
- Source: AllObjects.txt:2925751
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServInvLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITServiceShipment

IF condition: NOT ServShptLine.ISEMPTY
- Source: AllObjects.txt:2925728
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServShptLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RemoveItemTrkgFromReservEntry

IF condition: WarehouseShipmentLine.FINDFIRST
- Source: AllObjects.txt:2924355
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WarehouseShipmentLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:2924365
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WarehouseShipmentLine.FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (WarehouseShipmentLine.FINDFIRST) = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Reservation Status"
- Source: AllObjects.txt:2924366
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveAppliedExpirationDate

IF condition: ItemApplnEntry.FINDFIRST
- Source: AllObjects.txt:2926377
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemApplnEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveConsumpItemTracking

IF condition: ItemJnlLine."Prod. Order Comp. Line No." <> 0
- Source: AllObjects.txt:2923333
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Prod. Order Comp. Line No. [Field 5884, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Prod. Order Comp. Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveDocumentItemTracking

CASE condition: SourceType
- Source: AllObjects.txt:2925563
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveILEFromPostedInv

IF condition: ValueEntryRelation.FIND('-')
- Source: AllObjects.txt:2925964
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry."Entry Type" IN [TempItemLedgEntry."Entry Type"::Purchase,TempItemLedgEntry."Entry Type"::Sale]
- Source: AllObjects.txt:2925971
- Table field references:
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Purchase - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Sale - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryRelation.FIND('-')) = True
    - Unresolved incoming values: TempItemLedgEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.Quantity <> 0
- Source: AllObjects.txt:2925972
- Table field references:
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryRelation.FIND('-')) = True -> IF (TempItemLedgEntry."Entry Type" IN [TempItemLedgEntry."Entry Type"::Purchase,TempItemLedgEntry."Entr…) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 2925970)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveILEFromShptRcpt

IF condition: ItemEntryRelation.FINDSET
- Source: AllObjects.txt:2925943
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveInvoiceSpecification

IF condition: TrackingSpecification.FINDSET
- Source: AllObjects.txt:2923220
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TrackingSpecification.Correction
- Source: AllObjects.txt:2923224
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Correction [Field 5817, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TrackingSpecification.Correction
  - Incoming path 2: IF (TrackingSpecification.FINDSET) = False
    - Unresolved incoming values: TrackingSpecification.Correction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceSpecification."Qty. to Invoice (Base)" <> 0
- Source: AllObjects.txt:2923234
- Table field references:
  - SourceSpecification -> Table 336 (Tracking Specification).Qty. to Invoice (Base) [Field 51, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification.FINDSET) = True -> IF (NOT TrackingSpecification.Correction) = True
    - Unresolved incoming values: SourceSpecification."Qty. to Invoice (Base)"
  - Incoming path 2: IF (TrackingSpecification.FINDSET) = False -> IF (NOT TrackingSpecification.Correction) = True
    - Unresolved incoming values: SourceSpecification."Qty. to Invoice (Base)"
  - Incoming path 3: IF (TrackingSpecification.FINDSET) = True -> IF (NOT TrackingSpecification.Correction) = False
    - Unresolved incoming values: SourceSpecification."Qty. to Invoice (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempInvoicingSpecification.FINDFIRST
- Source: AllObjects.txt:2923235
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification.FINDSET) = True -> IF (NOT TrackingSpecification.Correction) = True -> IF (SourceSpecification."Qty. to Invoice (Base)" <> 0) = True
    - Unresolved incoming values: TempInvoicingSpecification.FINDFIRST
  - Incoming path 2: IF (TrackingSpecification.FINDSET) = False -> IF (NOT TrackingSpecification.Correction) = True -> IF (SourceSpecification."Qty. to Invoice (Base)" <> 0) = True
    - Unresolved incoming values: TempInvoicingSpecification.FINDFIRST
  - Incoming path 3: IF (TrackingSpecification.FINDSET) = True -> IF (NOT TrackingSpecification.Correction) = False -> IF (SourceSpecification."Qty. to Invoice (Base)" <> 0) = True
    - Unresolved incoming values: TempInvoicingSpecification.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TotalQtyToInvoiceBase <>               SourceSpecification."Qty. to Invoice (Base)" - SourceSpecification."Qty. to Handle (Base)") AND              (TotalQtyToInvoiceBase <> 0) AND              NOT IsConsume
- Source: AllObjects.txt:2923236
- Table field references:
  - SourceSpecification.Qty. to Invoice (Base) Qty. to Handle (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification.FINDSET) = True -> IF (NOT TrackingSpecification.Correction) = True -> IF (SourceSpecification."Qty. to Invoice (Base)" <> 0) = True -> IF (TempInvoicingSpecification.FINDFIRST) = True
    - Unresolved incoming values: TotalQtyToInvoiceBase, SourceSpecification."Qty. to Invoice (Base)", SourceSpecification."Qty. to Handle (Base)", IsConsume
  - Incoming path 2: IF (TrackingSpecification.FINDSET) = False -> IF (NOT TrackingSpecification.Correction) = True -> IF (SourceSpecification."Qty. to Invoice (Base)" <> 0) = True -> IF (TempInvoicingSpecification.FINDFIRST) = True
    - Unresolved incoming values: TotalQtyToInvoiceBase, SourceSpecification."Qty. to Invoice (Base)", SourceSpecification."Qty. to Handle (Base)", IsConsume
  - Incoming path 3: IF (TrackingSpecification.FINDSET) = True -> IF (NOT TrackingSpecification.Correction) = False -> IF (SourceSpecification."Qty. to Invoice (Base)" <> 0) = True -> IF (TempInvoicingSpecification.FINDFIRST) = True
    - Unresolved incoming values: TotalQtyToInvoiceBase, SourceSpecification."Qty. to Invoice (Base)", SourceSpecification."Qty. to Handle (Base)", IsConsume
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempInvoicingSpecification.FINDFIRST
- Source: AllObjects.txt:2923246
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification.FINDSET) = True -> IF (NOT TrackingSpecification.Correction) = True -> IF (SourceSpecification."Qty. to Invoice (Base)" <> 0) = True -> IF (TempInvoicingSpecification.FINDFIRST) = True -> IF ((TotalQtyToInvoiceBase <>               SourceSpecification."Qty. to Invoice (Base)" - SourceSpecif…) = True
    - Unresolved incoming values: TempInvoicingSpecification.FINDFIRST
  - Incoming path 2: IF (TrackingSpecification.FINDSET) = False -> IF (NOT TrackingSpecification.Correction) = True -> IF (SourceSpecification."Qty. to Invoice (Base)" <> 0) = True -> IF (TempInvoicingSpecification.FINDFIRST) = True -> IF ((TotalQtyToInvoiceBase <>               SourceSpecification."Qty. to Invoice (Base)" - SourceSpecif…) = True
    - Unresolved incoming values: TempInvoicingSpecification.FINDFIRST
  - Incoming path 3: IF (TrackingSpecification.FINDSET) = True -> IF (NOT TrackingSpecification.Correction) = False -> IF (SourceSpecification."Qty. to Invoice (Base)" <> 0) = True -> IF (TempInvoicingSpecification.FINDFIRST) = True -> IF ((TotalQtyToInvoiceBase <>               SourceSpecification."Qty. to Invoice (Base)" - SourceSpecif…) = True
    - Unresolved incoming values: TempInvoicingSpecification.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveItemTracking

IF condition: ItemJnlLine.Subcontracting
- Source: AllObjects.txt:2923260
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Subcontracting [Field 5888, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine.Subcontracting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)
- Source: AllObjects.txt:2923274
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.Subcontracting) = True
    - Unresolved incoming values: ReservEntry, TempHandlingSpecification
  - Incoming path 2: IF (ItemJnlLine.Subcontracting) = False
    - Unresolved incoming values: ReservEntry, TempHandlingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.ISEMPTY
- Source: AllObjects.txt:2923276
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.Subcontracting) = True -> IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 2: IF (ItemJnlLine.Subcontracting) = False -> IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveSubcontrItemTracking

IF condition: NOT ItemJnlLine.Subcontracting
- Source: AllObjects.txt:2923288
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Subcontracting [Field 5888, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine.Subcontracting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Operation No." = ''
- Source: AllObjects.txt:2923291
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Operation No. [Field 5838, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlLine.Subcontracting) = True
    - Unresolved incoming values: ItemJnlLine."Operation No."
  - Incoming path 2: IF (NOT ItemJnlLine.Subcontracting) = False
    - Unresolved incoming values: ItemJnlLine."Operation No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ProdOrderRtngLine.GET(            ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",            ItemJnlLine."Routing Reference No.",ItemJnlLine."Routing No.",ItemJnlLine."Operation No.")
- Source: AllObjects.txt:2923296
- Table field references:
  - ProdOrderRtngLine -> Table 5409 (Prod. Order Routing Line).Status [Field 74, Option]
  - ItemJnlLine -> Table 83 (Item Journal Line).Order No. [Field 91, Code20]
  - ItemJnlLine -> Table 83 (Item Journal Line).Routing Reference No. [Field 5883, Integer]
  - ItemJnlLine -> Table 83 (Item Journal Line).Routing No. [Field 5882, Code20]
  - ItemJnlLine -> Table 83 (Item Journal Line).Operation No. [Field 5838, Code10]
- Option member: Status::Released - resolved; allowed values: Simulated, Planned, Firm Planned, Released, Finished
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlLine.Subcontracting) = True -> IF (ItemJnlLine."Operation No." = '') = True
    - Unresolved incoming values: ProdOrderRtngLine.Status, ItemJnlLine."Order No.", ItemJnlLine."Routing Reference No.", ItemJnlLine."Routing No.", ItemJnlLine."Operation No."
  - Incoming path 2: IF (NOT ItemJnlLine.Subcontracting) = False -> IF (ItemJnlLine."Operation No." = '') = True
    - Unresolved incoming values: ProdOrderRtngLine.Status, ItemJnlLine."Order No.", ItemJnlLine."Routing Reference No.", ItemJnlLine."Routing No.", ItemJnlLine."Operation No."
  - Incoming path 3: IF (NOT ItemJnlLine.Subcontracting) = True -> IF (ItemJnlLine."Operation No." = '') = False
    - Unresolved incoming values: ProdOrderRtngLine.Status, ItemJnlLine."Order No.", ItemJnlLine."Routing Reference No.", ItemJnlLine."Routing No.", ItemJnlLine."Operation No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (ProdOrderRtngLine."Next Operation No." = '')
- Source: AllObjects.txt:2923301
- Table field references:
  - ProdOrderRtngLine -> Table 5409 (Prod. Order Routing Line).Next Operation No. [Field 5, Code30]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlLine.Subcontracting) = True -> IF (ItemJnlLine."Operation No." = '') = True -> IF (NOT ProdOrderRtngLine.GET(            ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",  …) = True
    - Unresolved incoming values: ProdOrderRtngLine."Next Operation No."
  - Incoming path 2: IF (NOT ItemJnlLine.Subcontracting) = False -> IF (ItemJnlLine."Operation No." = '') = True -> IF (NOT ProdOrderRtngLine.GET(            ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",  …) = True
    - Unresolved incoming values: ProdOrderRtngLine."Next Operation No."
  - Incoming path 3: IF (NOT ItemJnlLine.Subcontracting) = True -> IF (ItemJnlLine."Operation No." = '') = False -> IF (NOT ProdOrderRtngLine.GET(            ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",  …) = True
    - Unresolved incoming values: ProdOrderRtngLine."Next Operation No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)
- Source: AllObjects.txt:2923315
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlLine.Subcontracting) = True -> IF (ItemJnlLine."Operation No." = '') = True -> IF (NOT ProdOrderRtngLine.GET(            ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",  …) = True -> IF (NOT (ProdOrderRtngLine."Next Operation No." = '')) = True
    - Unresolved incoming values: ReservEntry, TempHandlingSpecification
  - Incoming path 2: IF (NOT ItemJnlLine.Subcontracting) = False -> IF (ItemJnlLine."Operation No." = '') = True -> IF (NOT ProdOrderRtngLine.GET(            ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",  …) = True -> IF (NOT (ProdOrderRtngLine."Next Operation No." = '')) = True
    - Unresolved incoming values: ReservEntry, TempHandlingSpecification
  - Incoming path 3: IF (NOT ItemJnlLine.Subcontracting) = True -> IF (ItemJnlLine."Operation No." = '') = False -> IF (NOT ProdOrderRtngLine.GET(            ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",  …) = True -> IF (NOT (ProdOrderRtngLine."Next Operation No." = '')) = True
    - Unresolved incoming values: ReservEntry, TempHandlingSpecification
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.ISEMPTY
- Source: AllObjects.txt:2923317
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlLine.Subcontracting) = True -> IF (ItemJnlLine."Operation No." = '') = True -> IF (NOT ProdOrderRtngLine.GET(            ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",  …) = True -> IF (NOT (ProdOrderRtngLine."Next Operation No." = '')) = True -> IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 2: IF (NOT ItemJnlLine.Subcontracting) = False -> IF (ItemJnlLine."Operation No." = '') = True -> IF (NOT ProdOrderRtngLine.GET(            ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",  …) = True -> IF (NOT (ProdOrderRtngLine."Next Operation No." = '')) = True -> IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 3: IF (NOT ItemJnlLine.Subcontracting) = True -> IF (ItemJnlLine."Operation No." = '') = False -> IF (NOT ProdOrderRtngLine.GET(            ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",  …) = True -> IF (NOT (ProdOrderRtngLine."Next Operation No." = '')) = True -> IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SetGlobalParameters

IF condition: TempTrackingSpecification2.FINDSET
- Source: AllObjects.txt:2924863
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SetWhseSerialLotNo

IF condition: NoRequired
- Source: AllObjects.txt:2926625
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SplitInternalPutAwayLine

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: AllObjects.txt:2924278
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 2924277)
    - WhseLNRequired := FALSE (source line 2924277)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrackingLine.FINDSET
- Source: AllObjects.txt:2924295
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - Unresolved incoming values: WhseItemTrackingLine.FINDSET
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - Unresolved incoming values: WhseItemTrackingLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SplitPostedWhseRcptLine

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: AllObjects.txt:2924189
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 2924188)
    - WhseLNRequired := FALSE (source line 2924188)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemEntryRelation.FINDSET
- Source: AllObjects.txt:2924202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPostedWhseRcptlLine.FINDFIRST
- Source: AllObjects.txt:2924209
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.FINDFIRST
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: AllObjects.txt:2924232
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True
    - Unresolved incoming values: WhseSNRequired
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True
    - Unresolved incoming values: WhseSNRequired
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = False
    - Unresolved incoming values: WhseSNRequired
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CrossDockQty < PostedWhseRcptLine."Qty. Cross-Docked"
- Source: AllObjects.txt:2924233
- Table field references:
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. Cross-Docked [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = False -> IF (WhseSNRequired) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedWhseRcptLine."Qty. Cross-Docked" > 0
- Source: AllObjects.txt:2924242
- Table field references:
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. Cross-Docked [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False
    - Unresolved incoming values: PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False
    - Unresolved incoming values: PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = False -> IF (WhseSNRequired) = False
    - Unresolved incoming values: PostedWhseRcptLine."Qty. Cross-Docked"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPostedWhseRcptlLine.Quantity <=                  PostedWhseRcptLine."Qty. Cross-Docked" - CrossDockQty
- Source: AllObjects.txt:2924243
- Table field references:
  - TempPostedWhseRcptlLine -> Table 7319 (Posted Whse. Receipt Line).Quantity [Field 15, Decimal]
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. Cross-Docked [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.Quantity, PostedWhseRcptLine."Qty. Cross-Docked", CrossDockQty
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.Quantity, PostedWhseRcptLine."Qty. Cross-Docked", CrossDockQty
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = False -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True
    - TempPostedWhseRcptlLine.Quantity := ROUND(TempPostedWhseRcptlLine."Qty. (Base)" / TempPostedWhseRcptlLine."Qty. per Unit of Measure",0.00001) (source line 2924227)
      - Upstream TempPostedWhseRcptlLine."Qty. (Base)" has no tracked assignment on this path
      - Upstream TempPostedWhseRcptlLine."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: PostedWhseRcptLine."Qty. Cross-Docked", CrossDockQty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CrossDockQty >= PostedWhseRcptLine."Qty. Cross-Docked"
- Source: AllObjects.txt:2924255
- Table field references:
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. Cross-Docked [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True -> IF (TempPostedWhseRcptlLine.Quantity <=                  PostedWhseRcptLine."Qty. Cross-Docked" - Cross…) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True -> IF (TempPostedWhseRcptlLine.Quantity <=                  PostedWhseRcptLine."Qty. Cross-Docked" - Cross…) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = False -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True -> IF (TempPostedWhseRcptlLine.Quantity <=                  PostedWhseRcptLine."Qty. Cross-Docked" - Cross…) = True
    - Unresolved incoming values: CrossDockQty, PostedWhseRcptLine."Qty. Cross-Docked"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SplitWhseJnlLine

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: AllObjects.txt:2924085
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 2924084)
    - WhseLNRequired := FALSE (source line 2924084)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TempWhseJnlLine."Source Type"
- Source: AllObjects.txt:2924097
- Table field references:
  - TempWhseJnlLine -> Table 7311 (Warehouse Journal Line).Source Type [Field 20, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2924121
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L…
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0)
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched
    - Unresolved incoming values: FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: AllObjects.txt:2924127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS("Quantity (Base)") <> 1
- Source: AllObjects.txt:2924128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransfer
- Source: AllObjects.txt:2924131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True
    - Unresolved incoming values: ToTransfer
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "New Expiration Date" <> 0D
- Source: AllObjects.txt:2924134
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine.Quantity > 0
- Source: AllObjects.txt:2924148
- Table field references:
  - TempWhseJnlLine -> Table 7311 (Warehouse Journal Line).Quantity [Field 10, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - Incoming path 2: CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - Incoming path 3: CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True -> IF ("New Expiration Date" <> 0D) = True
    - Unresolved incoming values: TempWhseJnlLine.Quantity
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SplitFactor < 1
- Source: AllObjects.txt:2924156
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 2924155)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - Incoming path 2: CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 2924155)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 2924155)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.StrictExpirationPosting

IF condition: Item."Item Tracking Code" = ''
- Source: AllObjects.txt:2926589
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SumNewLotOnTrackingSpec

IF condition: TempTrackingSpecification.FINDSET
- Source: AllObjects.txt:2925512
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SumUpItemTracking

IF condition: SumPerLotSN
- Source: AllObjects.txt:2923356
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SumPerLotSN
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET
- Source: AllObjects.txt:2923359
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - Incoming path 2: IF (SumPerLotSN) = False
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SumPerLotSN
- Source: AllObjects.txt:2923364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: SumPerLotSN
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: SumPerLotSN
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: SumPerLotSN
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."New Serial No." <> ''
- Source: AllObjects.txt:2923367
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).New Serial No. [Field 80, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True
    - Unresolved incoming values: ReservEntry."New Serial No."
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True
    - Unresolved incoming values: ReservEntry."New Serial No."
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True
    - Unresolved incoming values: ReservEntry."New Serial No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."New Lot No." <> ''
- Source: AllObjects.txt:2923369
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).New Lot No. [Field 81, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."New Lot No."
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."New Lot No."
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."New Lot No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempHandlingSpecification.FINDFIRST
- Source: AllObjects.txt:2923372
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True
    - Unresolved incoming values: TempHandlingSpecification.FINDFIRST
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True
    - Unresolved incoming values: TempHandlingSpecification.FINDFIRST
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True
    - Unresolved incoming values: TempHandlingSpecification.FINDFIRST
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" > ReservEntry."Reservation Status"::Tracking
- Source: AllObjects.txt:2923383
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Tracking - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" > ReservEntry."Reservation Status"::Tracking
- Source: AllObjects.txt:2923398
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Tracking - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (SumPerLotSN) = False -> IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 3: IF (SumPerLotSN) = True -> IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntriesExist
- Source: AllObjects.txt:2923404
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False -> IF (ReservEntry."Reservation Status" > ReservEntry."Reservation Status"::Tracking) = True
    - Unresolved incoming values: EntriesExist
  - Incoming path 2: IF (ReservEntry.FINDSET) = True -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False -> IF (ReservEntry."Reservation Status" > ReservEntry."Reservation Status"::Tracking) = True
    - Unresolved incoming values: EntriesExist
  - Incoming path 3: IF (ReservEntry.FINDSET) = False -> IF (SumPerLotSN) = True -> IF (ReservEntry."New Serial No." <> '') = True -> IF (ReservEntry."New Lot No." <> '') = True -> IF (TempHandlingSpecification.FINDFIRST) = False -> IF (ReservEntry."Reservation Status" > ReservEntry."Reservation Status"::Tracking) = True
    - Unresolved incoming values: EntriesExist
  - 37 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SumUpItemTrackingOnlyInventoryOrATO

IF condition: ReservationEntry.FINDSET
- Source: AllObjects.txt:2923419
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservationEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SynchronizeItemTracking2

IF condition: ReservEntry2.ISEMPTY
- Source: AllObjects.txt:2924919
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry.ISEMPTY
- Source: AllObjects.txt:2924920
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True
    - Unresolved incoming values: FromReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DialogText <> ''
- Source: AllObjects.txt:2924922
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False
    - Unresolved incoming values: DialogText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(DialogText)
- Source: AllObjects.txt:2924923
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source Subtype" = 0)
- Source: AllObjects.txt:2924930
- Table field references:
  - FromReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - FromReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True
    - Unresolved incoming values: FromReservEntry."Source Type", DATABASE, FromReservEntry."Source Subtype"
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True
    - Unresolved incoming values: FromReservEntry."Source Type", DATABASE, FromReservEntry."Source Subtype"
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = False
    - Unresolved incoming values: FromReservEntry."Source Type", DATABASE, FromReservEntry."Source Subtype"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToRowID <> SecondSourceRowID
- Source: AllObjects.txt:2924938
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 2924933)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 2924933)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 2924933)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source Subtype" = 0)
- Source: AllObjects.txt:2924942
- Table field references:
  - FromReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - FromReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False
    - Unresolved incoming values: FromReservEntry."Source Type", DATABASE, FromReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)
- Source: AllObjects.txt:2924947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - Unresolved incoming values: ReservEntry2, TempTrkgSpec2
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False
    - Unresolved incoming values: ReservEntry2, TempTrkgSpec2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Quantity (Base)" > 0
- Source: AllObjects.txt:2924952
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True
    - Unresolved incoming values: ReservEntry2."Quantity (Base)"
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True
    - Unresolved incoming values: ReservEntry2."Quantity (Base)"
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False
    - Unresolved incoming values: ReservEntry2."Quantity (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec1.FINDSET
- Source: AllObjects.txt:2924963
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDSET
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDSET
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False -> IF (ReservEntry2."Quantity (Base)" > 0) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2.FINDFIRST
- Source: AllObjects.txt:2924967
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1
- Source: AllObjects.txt:2924968
- Table field references:
  - TempTrkgSpec2.Quantity (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec2."Quantity (Base)", SignFactor2, TempTrkgSpec1."Quantity (Base)", SignFactor1
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec2."Quantity (Base)", SignFactor2, TempTrkgSpec1."Quantity (Base)", SignFactor1
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec2."Quantity (Base)", SignFactor2, TempTrkgSpec1."Quantity (Base)", SignFactor1
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2.FINDFIRST
- Source: AllObjects.txt:2924988
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - Incoming path 2: IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - Incoming path 3: IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True -> IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrkgSpec3.ISEMPTY
- Source: AllObjects.txt:2924999
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec3.ISEMPTY
  - Incoming path 2: IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = True -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec3.ISEMPTY
  - Incoming path 3: IF (SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)) = False -> IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True
    - Unresolved incoming values: TempTrkgSpec3.ISEMPTY
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DialogText <> ''
- Source: AllObjects.txt:2925000
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True
    - Unresolved incoming values: DialogText
  - Incoming path 3: IF (ReservEntry2."Quantity (Base)" > 0) = True -> IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True
    - Unresolved incoming values: DialogText
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(DialogText)
- Source: AllObjects.txt:2925001
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) = True -> IF (TempTrkgSpec2.FINDFIRST) = True -> IF (NOT TempTrkgSpec3.ISEMPTY) = True -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line"
- Source: AllObjects.txt:2925006
- Table field references:
  - TempTrkgSpec3 -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE 
    - Unresolved incoming values: TempTrkgSpec3."Source Type", DATABASE
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE 
    - Unresolved incoming values: TempTrkgSpec3."Source Type", DATABASE
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE 
    - Unresolved incoming values: TempTrkgSpec3."Source Type", DATABASE
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry."Source Type" <> ReservEntry2."Source Type"
- Source: AllObjects.txt:2925010
- Table field references:
  - FromReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ReservEntry2 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE  -> IF (TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line") = False
    - Unresolved incoming values: FromReservEntry."Source Type", ReservEntry2."Source Type"
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE  -> IF (TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line") = False
    - Unresolved incoming values: FromReservEntry."Source Type", ReservEntry2."Source Type"
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = False -> CASE  -> CASE  -> IF (TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line") = False
    - Unresolved incoming values: FromReservEntry."Source Type", ReservEntry2."Source Type"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SynchronizeItemTrkgTransfer

IF condition: ToReservEntry.FINDSET
- Source: AllObjects.txt:2926437
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntry.FIND('-')
- Source: AllObjects.txt:2926445
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToReservEntry.FINDSET) = True
  - Incoming path 2: IF (ToReservEntry.FINDSET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry.FIND('-')
- Source: AllObjects.txt:2926453
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToReservEntry.FINDSET) = True -> IF (TempReservEntry.FIND('-')) = True
  - Incoming path 2: IF (ToReservEntry.FINDSET) = False -> IF (TempReservEntry.FIND('-')) = True
  - Incoming path 3: IF (ToReservEntry.FINDSET) = True -> IF (TempReservEntry.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToHandleBase <> 0
- Source: AllObjects.txt:2926473
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToReservEntry.FINDSET) = True -> IF (TempReservEntry.FIND('-')) = True -> IF (FromReservEntry.FIND('-')) = True
    - Unresolved incoming values: QtyToHandleBase
  - Incoming path 2: IF (ToReservEntry.FINDSET) = False -> IF (TempReservEntry.FIND('-')) = True -> IF (FromReservEntry.FIND('-')) = True
    - Unresolved incoming values: QtyToHandleBase
  - Incoming path 3: IF (ToReservEntry.FINDSET) = True -> IF (TempReservEntry.FIND('-')) = False -> IF (FromReservEntry.FIND('-')) = True
    - Unresolved incoming values: QtyToHandleBase
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyBase <> 0
- Source: AllObjects.txt:2926476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToReservEntry.FINDSET) = True -> IF (TempReservEntry.FIND('-')) = True -> IF (FromReservEntry.FIND('-')) = True -> IF (QtyToHandleBase <> 0) = True
    - Unresolved incoming values: QtyBase
  - Incoming path 2: IF (ToReservEntry.FINDSET) = False -> IF (TempReservEntry.FIND('-')) = True -> IF (FromReservEntry.FIND('-')) = True -> IF (QtyToHandleBase <> 0) = True
    - Unresolved incoming values: QtyBase
  - Incoming path 3: IF (ToReservEntry.FINDSET) = True -> IF (TempReservEntry.FIND('-')) = False -> IF (FromReservEntry.FIND('-')) = True -> IF (QtyToHandleBase <> 0) = True
    - Unresolved incoming values: QtyBase
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SynchronizeWhseActivItemTrkg

IF condition: FINDSET
- Source: AllObjects.txt:2926242
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferReceipt
- Source: AllObjects.txt:2926246
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - IsTransferReceipt := ("Source Type" = DATABASE::"Transfer Line") AND ("Source Subtype" = 1) (source line 2926244)
      - Upstream DATABASE has no tracked assignment on this path
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsATOPosting
- Source: AllObjects.txt:2926251
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False
    - IsATOPosting := ("Source Type" = DATABASE::"Sales Line") AND "Assemble to Order" (source line 2926245)
      - Upstream DATABASE has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor > 0
- Source: AllObjects.txt:2926267
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = True
    - Unresolved incoming values: SignFactor
  - Incoming path 2: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = True
    - Unresolved incoming values: SignFactor
  - Incoming path 3: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = False
    - Unresolved incoming values: SignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntry.ISEMPTY
- Source: AllObjects.txt:2926287
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = True -> IF (SignFactor > 0) = True
    - Unresolved incoming values: TempReservEntry.ISEMPTY
  - Incoming path 2: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = True -> IF (SignFactor > 0) = True
    - Unresolved incoming values: TempReservEntry.ISEMPTY
  - Incoming path 3: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = False -> IF (SignFactor > 0) = True
    - Unresolved incoming values: TempReservEntry.ISEMPTY
  - 4 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsTransferReceipt
- Source: AllObjects.txt:2926293
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = True -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True
    - Unresolved incoming values: IsTransferReceipt
  - Incoming path 2: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = True -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True
    - Unresolved incoming values: IsTransferReceipt
  - Incoming path 3: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = False -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True
    - Unresolved incoming values: IsTransferReceipt
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTransferReceipt
- Source: AllObjects.txt:2926298
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = True -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True
    - Unresolved incoming values: IsTransferReceipt
  - Incoming path 2: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = True -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True
    - Unresolved incoming values: IsTransferReceipt
  - Incoming path 3: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = False -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True
    - Unresolved incoming values: IsTransferReceipt
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET
- Source: AllObjects.txt:2926301
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = True -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True -> IF (IsTransferReceipt) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - Incoming path 2: IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = True -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True -> IF (IsTransferReceipt) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - Incoming path 3: IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = False -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True -> IF (IsTransferReceipt) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - 53 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpec.FINDFIRST
- Source: AllObjects.txt:2926305
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = True -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True -> IF (IsTransferReceipt) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: TempTrackingSpec.FINDFIRST
  - Incoming path 2: IF (IsATOPosting) = True -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True -> IF (IsTransferReceipt) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: TempTrackingSpec.FINDFIRST
  - Incoming path 3: IF (IsATOPosting) = False -> IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True -> IF (IsTransferReceipt) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: TempTrackingSpec.FINDFIRST
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TempTrackingSpec."Qty. to Handle (Base)") > ABS(ReservEntry."Quantity (Base)")
- Source: AllObjects.txt:2926306
- Table field references:
  - TempTrackingSpec.Qty. to Handle (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True -> IF (IsTransferReceipt) = True -> IF (ReservEntry.FINDSET) = True -> IF (TempTrackingSpec.FINDFIRST) = True
    - Unresolved incoming values: TempTrackingSpec."Qty. to Handle (Base)", ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True -> IF (IsTransferReceipt) = True -> IF (ReservEntry.FINDSET) = True -> IF (TempTrackingSpec.FINDFIRST) = True
    - Unresolved incoming values: TempTrackingSpec."Qty. to Handle (Base)", ReservEntry."Quantity (Base)"
  - Incoming path 3: IF (SignFactor > 0) = True -> IF (TempReservEntry.ISEMPTY) = True -> IF (NOT IsTransferReceipt) = True -> IF (IsTransferReceipt) = True -> IF (ReservEntry.FINDSET) = True -> IF (TempTrackingSpec.FINDFIRST) = True
    - Unresolved incoming values: TempTrackingSpec."Qty. to Handle (Base)", ReservEntry."Quantity (Base)"
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(TempTrackingSpec."Qty. to Invoice (Base)") > ABS(ReservEntry."Quantity (Base)")
- Source: AllObjects.txt:2926311
- Table field references:
  - TempTrackingSpec.Qty. to Invoice (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> CASE 
    - Unresolved incoming values: TempTrackingSpec."Qty. to Invoice (Base)", ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (FINDSET) = True -> CASE 
    - Unresolved incoming values: TempTrackingSpec."Qty. to Invoice (Base)", ReservEntry."Quantity (Base)"
  - Incoming path 3: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> CASE 
    - Unresolved incoming values: TempTrackingSpec."Qty. to Invoice (Base)", ReservEntry."Quantity (Base)"
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:2926331
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> CASE  -> IF (ABS(TempTrackingSpec."Qty. to Invoice (Base)") > ABS(ReservEntry."Quantity (Base)")) = True -> CASE 
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (FINDSET) = True -> CASE 
    - Unresolved incoming values: FINDFIRST
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsTransferReceipt
- Source: AllObjects.txt:2926337
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: IsTransferReceipt
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: IsTransferReceipt
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: IsTransferReceipt
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempTrackingSpec."Qty. to Handle (Base)" <> 0) OR (TempTrackingSpec."Qty. to Invoice (Base)" <> 0)
- Source: AllObjects.txt:2926347
- Table field references:
  - TempTrackingSpec.Qty. to Handle (Base) Qty. to Invoice (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (IsTransferReceipt) = True -> CASE 
    - Unresolved incoming values: TempTrackingSpec."Qty. to Handle (Base)", TempTrackingSpec."Qty. to Invoice (Base)"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempTrackingSpec."Qty. to Handle (Base)", TempTrackingSpec."Qty. to Invoice (Base)"
  - Incoming path 3: CASE  -> CASE  -> IF (IsTransferReceipt) = True -> CASE 
    - Unresolved incoming values: TempTrackingSpec."Qty. to Handle (Base)", TempTrackingSpec."Qty. to Invoice (Base)"
  - 109 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SynchronizeWhseItemTracking

IF condition: TempTrackingSpecification.FINDSET
- Source: AllObjects.txt:2925051
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegPickNo <> ''
- Source: AllObjects.txt:2925057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True
    - Unresolved incoming values: RegPickNo
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False
    - Unresolved incoming values: RegPickNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RegisteredWhseActLine.FINDFIRST
- Source: AllObjects.txt:2925070
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True
    - Unresolved incoming values: RegisteredWhseActLine.FINDFIRST
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True
    - Unresolved incoming values: RegisteredWhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment
- Source: AllObjects.txt:2925073
- Table field references:
  - RegisteredWhseActLine -> Table 5773 (Registered Whse. Activity Line).Whse. Document Type [Field 7306, Option]
- Option member: Whse. Document Type::Shipment - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False
    - Unresolved incoming values: RegisteredWhseActLine."Whse. Document Type"
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False
    - Unresolved incoming values: RegisteredWhseActLine."Whse. Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          RegisteredWhseActLine."Whse. Document Line No.")
- Source: AllObjects.txt:2925074
- Table field references:
  - RegisteredWhseActLine -> Table 5773 (Registered Whse. Activity Line).Whse. Document No. [Field 7307, Code20]
  - RegisteredWhseActLine -> Table 5773 (Registered Whse. Activity Line).Whse. Document Line No. [Field 7308, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True
    - Unresolved incoming values: RegisteredWhseActLine."Whse. Document No.", RegisteredWhseActLine."Whse. Document Line No."
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True
    - Unresolved incoming values: RegisteredWhseActLine."Whse. Document No.", RegisteredWhseActLine."Whse. Document Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)"
- Source: AllObjects.txt:2925078
- Table field references:
  - WhseShipmentLine.Qty. to Ship (Base) Qty. to Handle (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True
    - Unresolved incoming values: WhseShipmentLine."Qty. to Ship (Base)", TempTrackingSpecification."Qty. to Handle (Base)"
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True
    - Unresolved incoming values: WhseShipmentLine."Qty. to Ship (Base)", TempTrackingSpecification."Qty. to Handle (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET(TRUE)
- Source: AllObjects.txt:2925096
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True
  - Incoming path 3: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True -> IF (WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)") = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET(TRUE)
- Source: AllObjects.txt:2925105
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
  - Incoming path 3: IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True -> IF (WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)") = True -> IF (ReservEntry.FINDSET(TRUE)) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Deletion
- Source: AllObjects.txt:2925111
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
    - Unresolved incoming values: Deletion
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
    - Unresolved incoming values: Deletion
  - Incoming path 3: IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True -> IF (WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)") = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
    - Unresolved incoming values: Deletion
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ReservEntry."Qty. to Handle (Base)") > ABS(ReservEntry."Quantity (Base)")
- Source: AllObjects.txt:2925115
- Table field references:
  - ReservEntry.Qty. to Handle (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (NOT Deletion) = True
    - ReservEntry."Qty. to Handle (Base)" := Qty (source line 2925112)
      - Upstream Qty has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (NOT Deletion) = True
    - ReservEntry."Qty. to Handle (Base)" := Qty (source line 2925112)
      - Upstream Qty has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 3: IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True -> IF (WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)") = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (NOT Deletion) = True
    - ReservEntry."Qty. to Handle (Base)" := Qty (source line 2925112)
      - Upstream Qty has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDSET
- Source: AllObjects.txt:2925128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.TableSignFactor

IF condition: TableNo IN [                      DATABASE::"Sales Line",                      DATABASE::"Sales Shipment Line",                      DATABASE::"Sales Invoice Line",                      DATABASE::"Purch. Cr. Memo Line",                    …
- Source: AllObjects.txt:2923976
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableNo, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.TableSignFactor2

IF condition: EVALUATE(TableNo,RowID)
- Source: AllObjects.txt:2924001
- Assignment provenance: path_specific; symbolic only, not evaluated
    - RowID := COPYSTR(RowID,1,STRPOS(RowID,'"') - 1) (source line 2924000)
      - Depends on RowID assigned COPYSTR(RowID,1,STRPOS(RowID,'"') - 1) at line 2924000
    - Unresolved incoming values: TableNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.TestExpDateOnTrackingSpec

IF condition: (TempTrackingSpecification."Lot No." = '') OR (TempTrackingSpecification."Serial No." = '')
- Source: AllObjects.txt:2925522
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification."Lot No.", TempTrackingSpecification."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrackingSpecification.ISEMPTY
- Source: AllObjects.txt:2925526
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TempTrackingSpecification."Lot No." = '') OR (TempTrackingSpecification."Serial No." = '')) = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF ((TempTrackingSpecification."Lot No." = '') OR (TempTrackingSpecification."Serial No." = '')) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.TestExpDateOnTrackingSpecNew

IF condition: TempTrackingSpecification."New Lot No." = ''
- Source: AllObjects.txt:2925534
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).New Lot No. [Field 81, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification."New Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrackingSpecification.ISEMPTY
- Source: AllObjects.txt:2925538
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification."New Lot No." = '') = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF (TempTrackingSpecification."New Lot No." = '') = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.UpdateWhseItemTrkgLines

IF condition: TempWhseItemTrkgLine.FINDSET
- Source: AllObjects.txt:2924658
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FINDFIRST
- Source: AllObjects.txt:2924670
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
  - Incoming path 2: IF (TempWhseItemTrkgLine.FINDSET) = False
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.WhseActivitySignFactor

IF condition: WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Pick"
- Source: AllObjects.txt:2926353
- Table field references:
  - WhseActivityLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivityLine."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivityLine."Assemble to Order"
- Source: AllObjects.txt:2926354
- Table field references:
  - WhseActivityLine -> Table 5767 (Warehouse Activity Line).Assemble to Order [Field 900, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Pick") = True
    - Unresolved incoming values: WhseActivityLine."Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Put-away"
- Source: AllObjects.txt:2926358
- Table field references:
  - WhseActivityLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Put-away - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Pick") = True -> IF (WhseActivityLine."Assemble to Order") = True
    - Unresolved incoming values: WhseActivityLine."Activity Type"
  - Incoming path 2: IF (WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Pick") = True -> IF (WhseActivityLine."Assemble to Order") = False
    - Unresolved incoming values: WhseActivityLine."Activity Type"
  - Incoming path 3: IF (WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Pick") = False
    - Unresolved incoming values: WhseActivityLine."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.WhseExistingExpirationDate

IF condition: Location."Adjustment Bin Code" = ''
- Source: AllObjects.txt:2925406
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: AllObjects.txt:2925416
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2925419
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: AllObjects.txt:2925421
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 3: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2925424
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Expiration Date" <> 0D) AND (("Expiration Date" < ExpDate) OR (ExpDate = 0D))
- Source: AllObjects.txt:2925427
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True -> IF (FINDSET) = True
    - Unresolved incoming values: ExpDate
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True -> IF (FINDSET) = True
    - Unresolved incoming values: ExpDate
  - Incoming path 3: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True -> IF (FINDSET) = True
    - Unresolved incoming values: ExpDate
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.WhseExistingWarrantyDate

IF condition: Location."Adjustment Bin Code" = ''
- Source: AllObjects.txt:2925443
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: AllObjects.txt:2925453
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2925456
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: AllObjects.txt:2925458
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - Incoming path 3: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ISEMPTY
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2925461
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True
    - Unresolved incoming values: FINDSET
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Warranty Date" <> 0D) AND (("Warranty Date" < WarDate) OR (WarDate = 0D))
- Source: AllObjects.txt:2925464
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True -> IF (FINDSET) = True
    - Unresolved incoming values: WarDate
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = True -> IF (ISEMPTY) = True -> IF (FINDSET) = True
    - Unresolved incoming values: WarDate
  - Incoming path 3: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False -> IF (SerialNo <> '') = True -> IF (ISEMPTY) = True -> IF (FINDSET) = True
    - Unresolved incoming values: WarDate
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.WhseItemTrkgLineExists

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2926615
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: AllObjects.txt:2926617
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (SerialNo <> '') = False
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6520.SpecificTracking

IF condition: ((SerialNo <> '') AND ItemTrackingCode."SN Specific Tracking") OR          ((LotNo <> '') AND ItemTrackingCode."Lot Specific Tracking")
- Source: AllObjects.txt:2929481
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo, ItemTrackingCode."SN Specific Tracking", LotNo, ItemTrackingCode."Lot Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SignFactor

CASE condition: ReservEntry."Source Type"
- Source: AllObjects.txt:3002425
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: AllObjects.txt:3002427
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 1
- Source: AllObjects.txt:3002432
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Requisition Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: AllObjects.txt:3002437
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Subtype" = 4) AND Inbound
- Source: AllObjects.txt:3002442
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line")
    - Unresolved incoming values: ReservEntry."Source Subtype", Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [1,3,4,5]
- Source: AllObjects.txt:3002445
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line") -> IF ((ReservEntry."Source Subtype" = 4) AND Inbound) = False
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 0
- Source: AllObjects.txt:3002464
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3]
- Source: AllObjects.txt:3002469
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Service Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.UpdateOrderTracking

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: AllObjects.txt:3003745
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)
- Source: AllObjects.txt:3003761
- Table field references:
  - TempReservEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
  - TempReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: TempReservEntry."Entry No.", TempReservEntry.Positive
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: TempReservEntry."Entry No.", TempReservEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus
- Source: AllObjects.txt:3003762
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry."Entry No." <> 0
- Source: AllObjects.txt:3003766
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: SurplusEntry."Entry No."
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: SurplusEntry."Entry No."
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False
    - Unresolved incoming values: SurplusEntry."Entry No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Quantity (Base)" = 0
- Source: AllObjects.txt:3003767
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True
    - ReservEntry."Quantity (Base)" := ReservationMgt.MatchSurplus(ReservEntry,SurplusEntry,                 ReservEntry."Quantity (Base)",NOT ReservEntry.Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 3003763)
      - Upstream ReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True
    - ReservEntry."Quantity (Base)" := ReservationMgt.MatchSurplus(ReservEntry,SurplusEntry,                 ReservEntry."Quantity (Base)",NOT ReservEntry.Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 3003763)
      - Upstream ReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Entry No." <> 0) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempReservEntry.INSERT
- Source: AllObjects.txt:3003774
- Table field references:
  - TempReservEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True -> IF (ReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: TempReservEntry.INSERT
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True -> IF (ReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: TempReservEntry.INSERT
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Entry No." <> 0) = True -> IF (ReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: TempReservEntry.INSERT
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteReservEntries

IF condition: ((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Order Type" = ForReqLine."Ref. Order Type"::Transfer))
- Source: AllObjects.txt:3012034
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ForReqLine -> Table 246 (Requisition Line).Ref. Order Type [Field 99000905, Option]
- Option member: Ref. Order Type::Transfer - resolved; allowed values: [, Purchase, Prod. Order, Transfer, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Ref. Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteAll
- Source: AllObjects.txt:3012043
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False
    - Unresolved incoming values: DeleteAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR            (CalcReservEntry."Source Type" = DATABASE::"Planning Component")
- Source: AllObjects.txt:3012044
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ForReqLine -> Table 246 (Requisition Line).Planning Line Origin [Field 99000915, Option]
- Option member: Planning Line Origin:: - unverified; allowed values: [, Action Message, Planning, Order Planning]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Planning Line Origin"
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Planning Line Origin"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)
- Source: AllObjects.txt:3012049
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry4.FINDFIRST
- Source: AllObjects.txt:3012050
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: AllObjects.txt:3012053
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: AllObjects.txt:3012059
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 3: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = False
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" = DATABASE::"Planning Component"
- Source: AllObjects.txt:3012063
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True -> IF (NOT CalcReservEntry4.ISEMPTY) = False -> IF (NOT CalcReservEntry4.ISEMPTY) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetPurchLine

IF condition: NewPurchLine.Type = NewPurchLine.Type::Item
- Source: AllObjects.txt:3010381
- Table field references:
  - NewPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewPurchLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetSalesLine

IF condition: NewSalesLine.Type = NewSalesLine.Type::Item
- Source: AllObjects.txt:3010312
- Table field references:
  - NewSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewSalesLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.RegisterItemTrackingLines

IF condition: NOT CalledFromSynchWhseItemTrkg
- Source: AllObjects.txt:3311988
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledFromSynchWhseItemTrkg
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSpecification.FIND('-')
- Source: AllObjects.txt:3311990
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:3312002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCorrection
- Source: AllObjects.txt:3312003
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: IsCorrection
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: IsCorrection
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (FIND('-')) = True
    - Unresolved incoming values: IsCorrection
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::Reclass
- Source: AllObjects.txt:3312020
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = False
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = False
    - Unresolved incoming values: FormRunMode
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (FIND('-')) = False
    - Unresolved incoming values: FormRunMode
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:3312031
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateUndefinedQty
- Source: AllObjects.txt:3312040
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: UpdateUndefinedQty
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: UpdateUndefinedQty
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True
    - Unresolved incoming values: UpdateUndefinedQty
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::Transfer
- Source: AllObjects.txt:3312047
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True -> IF (UpdateUndefinedQty) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True -> IF (UpdateUndefinedQty) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (FIND('-')) = True -> IF (IsCorrection) = True -> IF (FIND('-')) = True -> IF (UpdateUndefinedQty) = True
    - Unresolved incoming values: FormRunMode
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 111.AsmToShipmentExists

IF condition: NOT PostedAssembleToOrderLink.AsmExistsForPostedShipmentLine(Rec)
- Source: AllObjects.txt:40888
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePicking

IF condition: Location.GET(LocationCode)
- Source: AllObjects.txt:1644
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePutaway

IF condition: Location.GET(LocationCode)
- Source: AllObjects.txt:1660
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: AllObjects.txt:19610
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.UpdateWithWarehouseShip

IF condition: Type = Type::Item
- Source: AllObjects.txt:18974
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: AllObjects.txt:18975
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireShipment("Location Code")
- Source: AllObjects.txt:18977
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" IN ["Document Type"::Quote,"Document Type"::Order]) AND (Quantity >= 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireReceive("Location Code")
- Source: AllObjects.txt:18982
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" IN ["Document Type"::Quote,"Document Type"::Order]) AND (Quantity < 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireReceive("Location Code")
- Source: AllObjects.txt:18987
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" = "Document Type"::"Return Order") AND (Quantity >= 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireShipment("Location Code")
- Source: AllObjects.txt:18992
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" = "Document Type"::"Return Order") AND (Quantity < 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.Signed

CASE condition: "Document Type"
- Source: AllObjects.txt:26722
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6520.GetItemTrackingCode

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2929469
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTrackingCode.GET(Item."Item Tracking Code")
- Source: AllObjects.txt:2929470
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Item Tracking Code" <> '') = True
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateRevPurchLineAmount

IF condition: (OrgQtyBase = 0) OR (PurchLine.Quantity = 0)
- Source: AllObjects.txt:2934746
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OrgQtyBase, PurchLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateRevSalesLineAmount

IF condition: (OrgQtyBase = 0) OR (SalesLine.Quantity = 0)
- Source: AllObjects.txt:2934706
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OrgQtyBase, SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000778.DerivePlanningFilter

IF condition: FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")
- Source: AllObjects.txt:2996251
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterPlanningComponent.GET(FromReservEntry.GETFILTER("Source ID"),FromReservEntry.GETFILTER("Source Batch Name"),                FilterPlanningComponent."Worksheet Line No.",FilterPlanningComponent."Line No.")
- Source: AllObjects.txt:2996255
- Table field references:
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Worksheet Line No. [Field 3, Integer]
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Line No. [Field 5, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True
    - Unresolved incoming values: FilterPlanningComponent."Worksheet Line No.", FilterPlanningComponent."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FilterPlanningComponent."Ref. Order Type"
- Source: AllObjects.txt:2996266
- Table field references:
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Ref. Order Type [Field 46, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")
- Source: AllObjects.txt:2996277
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETFILTER("Source Batch Name"),FilterReqLine."Line No.")
- Source: AllObjects.txt:2996279
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Line No. [Field 3, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True
    - Unresolved incoming values: FilterReqLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterReqLine."Action Message" > FilterReqLine."Action Message"::New
- Source: AllObjects.txt:2996283
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Action Message [Field 99000916, Option]
- Option member: Action Message::New - resolved; allowed values: [, New, Change Qty., Reschedule, Resched. & Chg. Qty., Cancel]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True -> IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETF…) = True
    - Unresolved incoming values: FilterReqLine."Action Message"
  - Incoming path 2: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True -> IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETF…) = False
    - Unresolved incoming values: FilterReqLine."Action Message"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FilterReqLine."Ref. Order Type"
- Source: AllObjects.txt:2996287
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Ref. Order Type [Field 99000905, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.GetItem

IF condition: Item."No." <> ItemNo
- Source: AllObjects.txt:3003797
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoTrack

IF condition: CalcReservEntry."Item No." = ''
- Source: AllObjects.txt:3012770
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment"
- Source: AllObjects.txt:3012774
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
  - ForSalesLine -> Table 37 (Sales Line).Drop Shipment [Field 73, Boolean]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True
    - Unresolved incoming values: Item."Order Tracking Policy", ForSalesLine."Drop Shipment"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False
    - Unresolved incoming values: Item."Order Tracking Policy", ForSalesLine."Drop Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]
- Source: AllObjects.txt:3012777
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (CalcReservEntry."Source Subtype" IN [1,5])
- Source: AllObjects.txt:3012778
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]
- Source: AllObjects.txt:3012781
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Subtype" = 0
- Source: AllObjects.txt:3012783
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack = 0
- Source: AllObjects.txt:3012790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 3012788)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 3012788)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 3012788)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack <> 0
- Source: AllObjects.txt:3012798
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 3012795)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 3012795)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 3012795)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentBindingIsSet
- Source: AllObjects.txt:3012799
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True -> IF (QtyToTrack <> 0) = True
    - Unresolved incoming values: CurrentBindingIsSet
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: AllObjects.txt:3012803
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CallCalcReservedQtyOnPick

IF condition: Positive AND          (CalcReservEntry."Location Code" <> '') AND          Location.GET(CalcReservEntry."Location Code") AND          (Location."Bin Mandatory" OR Location."Require Pick")
- Source: AllObjects.txt:3013859
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Location Code [Field 3, Code10]
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive, CalcReservEntry."Location Code", Location."Bin Mandatory", Location."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteReservEntries2

IF condition: ReservEntry.ISEMPTY
- Source: AllObjects.txt:3012092
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)
- Source: AllObjects.txt:3012106
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")
- Source: AllObjects.txt:3012107
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Source Batch Name [Field 13, Code10]
  - ReservEntry -> Table 337 (Reservation Entry).Source Ref. No. [Field 15, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking"
- Source: AllObjects.txt:3012111
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 3: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = False
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemTrackingHandling
- Source: AllObjects.txt:3012113
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))
- Source: AllObjects.txt:3012121
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match)
    - Unresolved incoming values: CurrentSerialNo, CurrentLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)
- Source: AllObjects.txt:3012123
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True
    - QtyToReleaseForLotSN := QuantityTracked2(ReservEntry) (source line 3012122)
      - Upstream ReservEntry has no tracked assignment on this path
    - Unresolved incoming values: CurrentQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyTracked * DownToQuantity < 0
- Source: AllObjects.txt:3012134
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None)
    - QtyTracked := QuantityTracked(ReservEntry) (source line 3012102)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 3012108)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 3012108
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
    - Unresolved incoming values: SignFactor
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 3012125)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 3012124
    - Unresolved incoming values: SignFactor, QtyTracked
  - Incoming path 3: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 3012125)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 3012122
    - Unresolved incoming values: SignFactor, QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyTracked) < ABS(DownToQuantity)
- Source: AllObjects.txt:3012137
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - QtyTracked := QuantityTracked(ReservEntry) (source line 3012102)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 3012108)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 3012108
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 3012125)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 3012124
    - Unresolved incoming values: QtyTracked
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 3012125)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 3012122
    - Unresolved incoming values: QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET AND (QtyToRelease <> 0)
- Source: AllObjects.txt:3012144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 3012140)
      - Depends on QtyTracked assigned QuantityTracked(ReservEntry) at line 3012102
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 3012108
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 3012140)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 3012125
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 3012140)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 3012125
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Status
- Source: AllObjects.txt:3012145
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: AllObjects.txt:3012163
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DeleteAll AND                      ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))
- Source: AllObjects.txt:3012167
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - Incoming path 3: CASE  -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = True
    - Unresolved incoming values: DeleteAll, CalcReservEntry4."Lot No.", CalcReservEntry4."Serial No."
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")
- Source: AllObjects.txt:3012187
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - Incoming path 3: CASE 
    - Unresolved incoming values: Release, CalcReservEntry4."Source Type", DATABASE
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: AllObjects.txt:3012188
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", QtyToRelease, DeleteAll
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None
- Source: AllObjects.txt:3012197
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry4."Quantity (Base)" > 0
- Source: AllObjects.txt:3012198
- Table field references:
  - CalcReservEntry4 -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = True
    - Unresolved incoming values: CalcReservEntry4."Quantity (Base)"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToRelease <> 0
- Source: AllObjects.txt:3012207
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 3012203)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 3012203)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 3012203)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: AllObjects.txt:3012210
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::Tracking & Action Msg. - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE  -> IF (QtyToRelease <> 0) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingHandling = ItemTrackingHandling::None
- Source: AllObjects.txt:3012216
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 2: CASE  -> CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - Incoming path 3: CASE  -> IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) = True -> IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) = False -> IF (Item."Order Tracking Policy" <> Item."Order Tracking Policy"::None) = False
    - Unresolved incoming values: ItemTrackingHandling
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT QuantityIsValidated
- Source: AllObjects.txt:3012220
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - Incoming path 2: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - Incoming path 3: CASE 
    - Unresolved incoming values: QuantityIsValidated
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.FINDFIRST
- Source: AllObjects.txt:3012229
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 2: CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 3: CASE 
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HandleItemTracking2
- Source: AllObjects.txt:3012235
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - Incoming path 2: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - Incoming path 3: CASE 
    - Unresolved incoming values: HandleItemTracking2
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RunThroughActionMsg
- Source: AllObjects.txt:3012238
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - Incoming path 2: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - Incoming path 3: CASE 
    - Unresolved incoming values: RunThroughActionMsg
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry.GET(ActionMessageEntry."Reservation Entry",FALSE)
- Source: AllObjects.txt:3012241
- Table field references:
  - ActionMessageEntry -> Table 99000849 (Action Message Entry).Reservation Entry [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - Incoming path 2: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - Incoming path 3: CASE 
    - Unresolved incoming values: ActionMessageEntry."Reservation Entry"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetItemSetup

IF condition: ReservEntry."Item No." <> Item."No."
- Source: AllObjects.txt:3013221
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Item No.", Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:3013223
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Item No." <> Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceAsmHeaderValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013130
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013132
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceAsmLineValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013145
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013147
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceItemJnlLineValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013066
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013068
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceItemLedgEntryValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013006
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013008
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceJobJnlLineValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013081
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013083
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceJobPlanningLineValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013209
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013211
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourcePlanningCompValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013162
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013164
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceProdOrderCompValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013115
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013117
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceProdOrderLineValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013096
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013098
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourcePurchLineValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013051
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013053
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceReqLineValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013036
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013038
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceSalesLineValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013021
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013023
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceServLineValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013192
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013194
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceTransLineValue

IF condition: SetAsCurrent
- Source: AllObjects.txt:3013177
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: AllObjects.txt:3013179
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.MatchSurplus

IF condition: QtyToTrack = 0
- Source: AllObjects.txt:3012818
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToTrack
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchForSupply
- Source: AllObjects.txt:3012829
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True
    - Unresolved incoming values: SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False
    - Unresolved incoming values: SearchForSupply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(ReservEntry,SearchForSupply,0)
- Source: AllObjects.txt:3012842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(ReservEntry,SearchForSupply,1)
- Source: AllObjects.txt:3012844
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True
    - Unresolved incoming values: ReservEntry, SearchForSupply
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SurplusEntry.FIND(Search)
- Source: AllObjects.txt:3012846
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 3012831)
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 3012831)
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '-' (source line 3012837)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)
- Source: AllObjects.txt:3012849
- Table field references:
  - SurplusEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True
    - Unresolved incoming values: SurplusEntry."Quantity (Base)", QtyToTrack
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingPolicy = TrackingPolicy::"Tracking & Action Msg."
- Source: AllObjects.txt:3012856
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = True
    - Unresolved incoming values: TrackingPolicy
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingPolicy = TrackingPolicy::"Tracking & Action Msg."
- Source: AllObjects.txt:3012862
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True -> IF (SurplusEntry.FIND(Search)) = True -> IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) = False
    - Unresolved incoming values: TrackingPolicy
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.CheckLine

IF condition: TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0
- Source: AllObjects.txt:3311081
- Table field references:
  - TrackingLine -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingLine."Quantity (Base)", SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceQuantityArray[1] < 0
- Source: AllObjects.txt:3311082
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) = True
    - Unresolved incoming values: SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.SetSource

IF condition: ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecification."Source Subtype") AND NOT (FormRunMode = FormRunMode::"Drop Shipment")
- Source: AllObjects.txt:3310752
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::"Combined Ship/Rcpt"
- Source: AllObjects.txt:3310766
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False
    - Unresolved incoming values: FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",            TrackingSpecification."Source Subtype",            TrackingSpecification."Source ID",            TrackingSpecification."Source Prod. Order …
- Source: AllObjects.txt:3310768
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source ID [Field 12, Code20]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Prod. Order Line [Field 14, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Ref. No. [Field 15, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Location Code [Field 3, Code10]
  - TrackingSpecification -> Table 336 (Tracking Specification).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentSignFactor < 0
- Source: AllObjects.txt:3310788
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 3310784)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 3310784)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 3310784)
      - Upstream ReservEntry has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> FormRunMode::Transfer) AND          (TrackingSpecification."Source Subtype" = 1)
- Source: AllObjects.txt:3310815
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.FINDSET
- Source: AllObjects.txt:3310843
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Type" = DATABASE::"Transfer Line"
- Source: AllObjects.txt:3310850
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExcludePostedEntries
- Source: AllObjects.txt:3310854
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True
    - Unresolved incoming values: ExcludePostedEntries
  - Incoming path 2: IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True
    - Unresolved incoming values: ExcludePostedEntries
  - Incoming path 3: IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True
    - Unresolved incoming values: ExcludePostedEntries
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Assembly Line") OR            (TrackingSpecification."Source Type" = DATABASE::"Assembly Header")
- Source: AllObjects.txt:3310855
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> IF (NOT ExcludePostedEntries) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 2: IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> IF (NOT ExcludePostedEntries) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 3: IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True -> IF (CurrentSignFactor < 0) = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> IF (TrackingSpecification.FINDSET) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> IF (NOT ExcludePostedEntries) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line"
- Source: AllObjects.txt:3310861
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Subtype" = 3
- Source: AllObjects.txt:3310862
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - Incoming path 2: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - Incoming path 3: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::"Drop Shipment"
- Source: AllObjects.txt:3310866
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - Incoming path 3: CASE  -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (TrackingSpecification."Source Subtype" = 0)
- Source: AllObjects.txt:3310873
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE  -> IF (FormRunMode = FormRunMode::"Drop Shipment") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 2: IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE  -> IF (FormRunMode = FormRunMode::"Drop Shipment") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 3: IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE  -> IF (FormRunMode = FormRunMode::"Drop Shipment") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.SynchronizeLinkedSources

IF condition: CurrentSourceRowID = ''
- Source: AllObjects.txt:3312053
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentSourceRowID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SecondSourceRowID = ''
- Source: AllObjects.txt:3312055
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSourceRowID = '') = True
    - Unresolved incoming values: SecondSourceRowID
  - Incoming path 2: IF (CurrentSourceRowID = '') = False
    - Unresolved incoming values: SecondSourceRowID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.UpdateUndefinedQty

IF condition: ProdOrderLineHandling
- Source: AllObjects.txt:3311106
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdOrderLineHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.WriteToDatabase

IF condition: CurrentFormIsOpen
- Source: AllObjects.txt:3311209
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentFormIsOpen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: AllObjects.txt:3311213
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineDelete.FIND('-')
- Source: AllObjects.txt:3311224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i MOD 100 = 0
- Source: AllObjects.txt:3311227
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True
    - Unresolved incoming values: i
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True
    - Unresolved incoming values: i
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")
- Source: AllObjects.txt:3311230
- Table field references:
  - TempItemTrackLineDelete -> Table 336 (Tracking Specification).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True
    - Unresolved incoming values: TempItemTrackLineDelete."Entry No."
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True
    - Unresolved incoming values: TempItemTrackLineDelete."Entry No."
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False
    - Unresolved incoming values: TempItemTrackLineDelete."Entry No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)
- Source: AllObjects.txt:3311242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
    - Unresolved incoming values: ModifyLoop, Decrease
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
    - Unresolved incoming values: ModifyLoop, Decrease
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True
    - Unresolved incoming values: ModifyLoop, Decrease
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                      (xTempItemTrackingLine."Lot No." <> TempItemTrackLineModify."Lot No.") OR                      (xTempItemTrackingLine."Appl.-from Item Ent…
- Source: AllObjects.txt:3311244
- Table field references:
  - xTempItemTrackingLine -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - xTempItemTrackingLine -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - xTempItemTrackingLine -> Table 336 (Tracking Specification).Appl.-from Item Entry [Field 5811, Integer]
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Appl.-from Item Entry [Field 5811, Integer]
  - xTempItemTrackingLine -> Table 336 (Tracking Specification).Appl.-to Item Entry [Field 38, Integer]
  - TempItemTrackLineModify -> Table 336 (Tracking Specification).Appl.-to Item Entry [Field 38, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True
    - Unresolved incoming values: xTempItemTrackingLine."Serial No.", TempItemTrackLineModify."Serial No.", xTempItemTrackingLine."Lot No.", TempItemTrackLineModify."Lot No.", xTempItemTrackingLine."Appl.-from Item Entry", TempItemTrackLineModify."Appl.-from Item Entry", xTempItemTrackingLine."Appl.-to Item Entry", TempItemTrackLineModify."Appl.-to Item Entry"
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True
    - Unresolved incoming values: xTempItemTrackingLine."Serial No.", TempItemTrackLineModify."Serial No.", xTempItemTrackingLine."Lot No.", TempItemTrackLineModify."Lot No.", xTempItemTrackingLine."Appl.-from Item Entry", TempItemTrackLineModify."Appl.-from Item Entry", xTempItemTrackingLine."Appl.-to Item Entry", TempItemTrackLineModify."Appl.-to Item Entry"
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True
    - Unresolved incoming values: xTempItemTrackingLine."Serial No.", TempItemTrackLineModify."Serial No.", xTempItemTrackingLine."Lot No.", TempItemTrackLineModify."Lot No.", xTempItemTrackingLine."Appl.-from Item Entry", TempItemTrackLineModify."Appl.-from Item Entry", xTempItemTrackingLine."Appl.-to Item Entry", TempItemTrackLineModify."Appl.-to Item Entry"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR                        (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Invoice (Base)")
- Source: AllObjects.txt:3311251
- Table field references:
  - TempItemTrackLineInsert.Quantity (Base) Qty. to Handle (Base) Quantity (Base) Qty. to Invoice (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ChangeAlreadyNonSpecificReservations(                          TempItemTrackLineModify,TempItemTrackLineModify."Quantity (Base)" - xTempItemTrackingLine."Quantity (Base)")
- Source: AllObjects.txt:3311256
- Table field references:
  - TempItemTrackLineModify.Quantity (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = False
    - Unresolved incoming values: TempItemTrackLineModify, TempItemTrackLineModify."Quantity (Base)", xTempItemTrackingLine."Quantity (Base)"
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = False
    - Unresolved incoming values: TempItemTrackLineModify, TempItemTrackLineModify."Quantity (Base)", xTempItemTrackingLine."Quantity (Base)"
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = False
    - Unresolved incoming values: TempItemTrackLineModify, TempItemTrackLineModify."Quantity (Base)", xTempItemTrackingLine."Quantity (Base)"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i MOD 100 = 0
- Source: AllObjects.txt:3311268
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
    - Unresolved incoming values: i
  - Incoming path 2: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
    - Unresolved incoming values: i
  - Incoming path 3: IF (TempItemTrackLineDelete.FIND('-')) = True -> IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True
    - Unresolved incoming values: i
  - 48 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineInsert.FIND('-')
- Source: AllObjects.txt:3311273
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True
  - Incoming path 2: IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True
  - Incoming path 3: IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i MOD 100 = 0
- Source: AllObjects.txt:3311276
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True
    - Unresolved incoming values: i
  - Incoming path 2: IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True
    - Unresolved incoming values: i
  - Incoming path 3: IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineInsert.FIND('-')) = True
    - Unresolved incoming values: i
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")
- Source: AllObjects.txt:3311278
- Table field references:
  - TempItemTrackLineInsert -> Table 336 (Tracking Specification).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Entry No."
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Entry No."
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Entry No."
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity (Base)")
- Source: AllObjects.txt:3311280
- Table field references:
  - TempItemTrackLineInsert -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert, TempItemTrackLineInsert."Quantity (Base)"
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert, TempItemTrackLineInsert."Quantity (Base)"
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert, TempItemTrackLineInsert."Quantity (Base)"
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)
- Source: AllObjects.txt:3311281
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True
    - Unresolved incoming values: TempItemTrackLineInsert, ChangeType
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True
    - Unresolved incoming values: TempItemTrackLineInsert, ChangeType
  - Incoming path 3: IF (CurrentFormIsOpen) = True -> CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True
    - Unresolved incoming values: TempItemTrackLineInsert, ChangeType
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR                  (TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Invoice (Base)")
- Source: AllObjects.txt:3311283
- Table field references:
  - TempItemTrackLineInsert.Quantity (Base) Qty. to Handle (Base) Quantity (Base) Qty. to Invoice (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True -> IF (NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 2: CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True -> IF (NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - Incoming path 3: CASE  -> IF (TempItemTrackLineModify.GET(TempItemTrackLineInsert."Entry No.")) = True -> CASE  -> IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity …) = True -> IF (NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)) = True -> CASE 
    - Unresolved incoming values: TempItemTrackLineInsert."Quantity (Base)", TempItemTrackLineInsert."Qty. to Handle (Base)", TempItemTrackLineInsert."Qty. to Invoice (Base)"
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: AllObjects.txt:3311296
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 2: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - Incoming path 3: CASE 
    - Unresolved incoming values: Item."Order Tracking Policy"
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: xTempItemTrackingLine.FIND('-')
- Source: AllObjects.txt:3311309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:3311313
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegisterChange(xTempItemTrackingLine,Rec,ChangeType::Modify,FALSE)
- Source: AllObjects.txt:3311314
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FIND('-')) = True
    - Unresolved incoming values: xTempItemTrackingLine, Rec, ChangeType
  - Incoming path 2: CASE  -> IF (FIND('-')) = True
    - Unresolved incoming values: xTempItemTrackingLine, Rec, ChangeType
  - Incoming path 3: CASE  -> IF (FIND('-')) = True
    - Unresolved incoming values: xTempItemTrackingLine, Rec, ChangeType
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: AllObjects.txt:3311330
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FIND('-')) = True -> IF (RegisterChange(xTempItemTrackingLine,Rec,ChangeType::Modify,FALSE)) = True -> CASE  -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT BlockCommit
- Source: AllObjects.txt:3311345
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: BlockCommit
  - Incoming path 2: CASE 
    - Unresolved incoming values: BlockCommit
  - Incoming path 3: CASE 
    - Unresolved incoming values: BlockCommit
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireReceive

IF condition: Location.GET(LocationCode)
- Source: AllObjects.txt:1652
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireShipment

IF condition: Location.GET(LocationCode)
- Source: AllObjects.txt:1636
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.SetDefaultQuantity

IF condition: SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank
- Source: AllObjects.txt:19470
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Default Quantity to Ship [Field 36, Option]
- Option member: Default Quantity to Ship::Blank - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Default Quantity to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)
- Source: AllObjects.txt:19471
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Return Order"
- Source: AllObjects.txt:19477
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank) = True -> IF (("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)) = True
  - Incoming path 2: IF (SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank) = True -> IF (("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.SignedXX

CASE condition: "Document Type"
- Source: AllObjects.txt:18130
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 41 | 0 |
| Table 1020 — Job Usage Link | READ | 5 | 0 |
| Table 110 — Sales Shipment Header | READ | 5 | 0 |
| Table 111 — Sales Shipment Line | READ | 19 | 0 |
| Table 112 — Sales Invoice Header | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 14 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 4 | 0 |
| Table 115 — Sales Cr.Memo Line | READ | 9 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 3 | 0 |
| Table 121 — Purch. Rcpt. Line | READ | 10 | 0 |
| Table 122 — Purch. Inv. Header | READ | 3 | 0 |
| Table 123 — Purch. Inv. Line | READ | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 3 | 0 |
| Table 125 — Purch. Cr. Memo Line | READ | 3 | 0 |
| Table 14 — Location | READ | 21 | 0 |
| Table 15 — G/L Account | READ | 10 | 1 |
| Table 156 — Resource | READ | 4 | 0 |
| Table 167 — Job | READ | 3 | 0 |
| Table 169 — Job Ledger Entry | READ | 1 | 0 |
| Table 18 — Customer | READ | 8 | 1 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 2 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 16 | 0 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 23 — Vendor | READ | 5 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 246 — Requisition Line | READ | 27 | 0 |
| Table 25 — Vendor Ledger Entry | READ | 16 | 0 |
| Table 252 — General Posting Setup | READ | 2 | 0 |
| Table 27 — Item | READ | 37 | 1 |
| Table 290 — VAT Amount Line | READ | 6 | 0 |
| Table 3 — Payment Terms | READ | 2 | 0 |
| Table 30 — Item Translation | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 7 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 2 | 0 |
| Table 313 — Inventory Setup | READ | 3 | 0 |
| Table 32 — Item Ledger Entry | READ | 256 | 1 |
| Table 325 — VAT Posting Setup | READ | 8 | 1 |
| Table 336 — Tracking Specification | READ | 54 | 1 |
| Table 337 — Reservation Entry | READ | 453 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 339 — Item Application Entry | READ | 39 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 26 | 1 |
| Table 37 — Sales Line | READ | 141 | 1 |
| Table 38 — Purchase Header | READ | 8 | 0 |
| Table 39 — Purchase Line | READ | 101 | 0 |
| Table 4 — Currency | READ | 13 | 0 |
| Table 410 — IC G/L Account | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 3 | 0 |
| Table 43 — Purch. Comment Line | READ | 7 | 0 |
| Table 44 — Sales Comment Line | READ | 14 | 0 |
| Table 50004 — Proforma Inv. Line | READ | 6 | 1 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 6 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5405 — Production Order | READ | 5 | 0 |
| Table 5406 — Prod. Order Line | READ | 25 | 0 |
| Table 5407 — Prod. Order Component | READ | 24 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 6 | 0 |
| Table 5600 — Fixed Asset | READ | 3 | 0 |
| Table 5603 — FA Setup | READ | 2 | 0 |
| Table 5606 — FA Posting Group | READ | 2 | 0 |
| Table 5612 — FA Depreciation Book | READ | 4 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 2 | 0 |
| Table 5717 — Item Cross Reference | READ | 24 | 0 |
| Table 5721 — Purchasing | READ | 2 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 38 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 2 | 1 |
| Table 5747 — Transfer Receipt Line | READ | 7 | 1 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 34 | 0 |
| Table 5769 — Warehouse Setup | READ | 7 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5790 — Shipping Agent Services | READ | 2 | 0 |
| Table 5800 — Item Charge | READ | 2 | 0 |
| Table 5802 — Value Entry | READ | 18 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | READ | 40 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 37 | 0 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 29 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5940 — Service Item | READ | 7 | 0 |
| Table 5964 — Service Contract Line | READ | 12 | 0 |
| Table 5990 — Service Shipment Header | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 9 | 0 |
| Table 5992 — Service Invoice Header | READ | 1 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 8 | 1 |
| Table 6504 — Serial No. Information | READ | 5 | 0 |
| Table 6505 — Lot No. Information | READ | 5 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 79 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6520 — Item Tracing Buffer | READ | 17 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6635 — Return Reason | READ | 2 | 0 |
| Table 6650 — Return Shipment Header | READ | 3 | 0 |
| Table 6651 — Return Shipment Line | READ | 3 | 0 |
| Table 6660 — Return Receipt Header | READ | 3 | 0 |
| Table 6661 — Return Receipt Line | READ | 8 | 0 |
| Table 7 — Standard Text | READ | 2 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 1 | 0 |
| Table 7302 — Bin Content | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 25 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 12 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 4 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 12 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 83 — Item Journal Line | READ | 11 | 0 |
| Table 90 — BOM Component | READ | 4 | 0 |
| Table 900 — Assembly Header | READ | 29 | 0 |
| Table 901 — Assembly Line | READ | 57 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 910 — Posted Assembly Header | READ | 3 | 0 |
| Table 911 — Posted Assembly Line | READ | 10 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 4 | 1 |
| Table 93 — Vendor Posting Group | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 3 | 0 |
| Table 99 — Item Vendor | READ | 2 | 0 |
| Table 99000754 — Work Center | READ | 4 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 2 | 0 |
| Table 99000829 — Planning Component | READ | 17 | 0 |
| Table 99000849 — Action Message Entry | READ | 35 | 0 |
| Table 1003 — Job Planning Line | REF | 14 | 0 |
| Table 110 — Sales Shipment Header | REF | 2 | 0 |
| Table 111 — Sales Shipment Line | REF | 5 | 0 |
| Table 112 — Sales Invoice Header | REF | 2 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | REF | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | REF | 1 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 122 — Purch. Inv. Header | REF | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 2 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 167 — Job | REF | 8 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 210 — Job Journal Line | REF | 12 | 0 |
| Table 23 — Vendor | REF | 2 | 0 |
| Table 246 — Requisition Line | REF | 24 | 0 |
| Table 32 — Item Ledger Entry | REF | 38 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 49 | 1 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 41 | 1 |
| Table 5071 — Campaign | REF | 2 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5405 — Production Order | REF | 2 | 0 |
| Table 5406 — Prod. Order Line | REF | 39 | 0 |
| Table 5407 — Prod. Order Component | REF | 44 | 0 |
| Table 5714 — Responsibility Center | REF | 10 | 0 |
| Table 5741 — Transfer Line | REF | 37 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 3 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 26 | 0 |
| Table 5990 — Service Shipment Header | REF | 2 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 2 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 5994 — Service Cr.Memo Header | REF | 1 | 0 |
| Table 6650 — Return Shipment Header | REF | 1 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6660 — Return Receipt Header | REF | 1 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | REF | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 8 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 8 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 2 | 0 |
| Table 83 — Item Journal Line | REF | 21 | 0 |
| Table 900 — Assembly Header | REF | 26 | 0 |
| Table 901 — Assembly Line | REF | 32 | 0 |
| Table 910 — Posted Assembly Header | REF | 3 | 0 |
| Table 911 — Posted Assembly Line | REF | 4 | 0 |
| Table 99000754 — Work Center | REF | 5 | 0 |
| Table 99000829 — Planning Component | REF | 19 | 0 |
| Table 1001 — Job Task | RELATION | 3 | 0 |
| Table 110 — Sales Shipment Header | RELATION | 1 | 0 |
| Table 111 — Sales Shipment Line | RELATION | 2 | 0 |
| Table 14 — Location | RELATION | 29 | 0 |
| Table 15 — G/L Account | RELATION | 5 | 0 |
| Table 156 — Resource | RELATION | 6 | 0 |
| Table 167 — Job | RELATION | 9 | 0 |
| Table 18 — Customer | RELATION | 4 | 0 |
| Table 200 — Work Type | RELATION | 2 | 0 |
| Table 2000000120 — User | RELATION | 2 | 0 |
| Table 204 — Unit of Measure | RELATION | 3 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 23 — Vendor | RELATION | 2 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 3 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 3 | 0 |
| Table 258 — Transaction Type | RELATION | 3 | 0 |
| Table 259 — Transport Method | RELATION | 3 | 0 |
| Table 27 — Item | RELATION | 49 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 3 | 0 |
| Table 284 — Area | RELATION | 3 | 0 |
| Table 285 — Transaction Specification | RELATION | 3 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 5 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 1 | 0 |
| Table 321 — Tax Group | RELATION | 5 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 3 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 3 | 0 |
| Table 337 — Reservation Entry | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 9 | 0 |
| Table 349 — Dimension Value | RELATION | 9 | 0 |
| Table 36 — Sales Header | RELATION | 5 | 0 |
| Table 37 — Sales Line | RELATION | 6 | 0 |
| Table 38 — Purchase Header | RELATION | 4 | 0 |
| Table 39 — Purchase Line | RELATION | 4 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 413 — IC Partner | RELATION | 2 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 3 | 0 |
| Table 5401 — Item Variant | RELATION | 5 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 6 | 0 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | RELATION | 1 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 4 | 0 |
| Table 5606 — FA Posting Group | RELATION | 3 | 0 |
| Table 5611 — Depreciation Book | RELATION | 6 | 0 |
| Table 5626 — Maintenance | RELATION | 1 | 0 |
| Table 5628 — Insurance | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 3 | 0 |
| Table 5721 — Purchasing | RELATION | 3 | 0 |
| Table 5722 — Item Category | RELATION | 3 | 0 |
| Table 5723 — Product Group | RELATION | 4 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 3 | 0 |
| Table 6 — Customer Price Group | RELATION | 2 | 0 |
| Table 6635 — Return Reason | RELATION | 4 | 0 |
| Table 7 — Standard Text | RELATION | 2 | 0 |
| Table 7302 — Bin Content | RELATION | 4 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 14 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 910 — Posted Assembly Header | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 3 | 0 |
| Table 99000754 — Work Center | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 336 — Tracking Specification | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 13 | 0 |
| Table 1020 — Job Usage Link | VAR | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 8 | 0 |
| Table 111 — Sales Shipment Line | VAR | 13 | 0 |
| Table 112 — Sales Invoice Header | VAR | 6 | 0 |
| Table 113 — Sales Invoice Line | VAR | 6 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 6 | 0 |
| Table 115 — Sales Cr.Memo Line | VAR | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 5 | 0 |
| Table 121 — Purch. Rcpt. Line | VAR | 7 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 5 | 0 |
| Table 123 — Purch. Inv. Line | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 5 | 0 |
| Table 125 — Purch. Cr. Memo Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 19 | 0 |
| Table 15 — G/L Account | VAR | 9 | 0 |
| Table 156 — Resource | VAR | 3 | 0 |
| Table 167 — Job | VAR | 4 | 0 |
| Table 169 — Job Ledger Entry | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 6 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 2 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 3 | 0 |
| Table 210 — Job Journal Line | VAR | 6 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 4 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 246 — Requisition Line | VAR | 13 | 0 |
| Table 25 — Vendor Ledger Entry | VAR | 2 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 2 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 2 | 0 |
| Table 252 — General Posting Setup | VAR | 2 | 0 |
| Table 27 — Item | VAR | 37 | 0 |
| Table 290 — VAT Amount Line | VAR | 6 | 0 |
| Table 3 — Payment Terms | VAR | 3 | 0 |
| Table 30 — Item Translation | VAR | 2 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 8 | 0 |
| Table 312 — Purchases & Payables Setup | VAR | 2 | 0 |
| Table 313 — Inventory Setup | VAR | 3 | 0 |
| Table 32 — Item Ledger Entry | VAR | 87 | 0 |
| Table 325 — VAT Posting Setup | VAR | 5 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 4 | 0 |
| Table 336 — Tracking Specification | VAR | 59 | 0 |
| Table 337 — Reservation Entry | VAR | 229 | 0 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 339 — Item Application Entry | VAR | 8 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 76 | 1 |
| Table 37 — Sales Line | VAR | 135 | 0 |
| Table 38 — Purchase Header | VAR | 52 | 0 |
| Table 39 — Purchase Line | VAR | 69 | 0 |
| Table 4 — Currency | VAR | 15 | 0 |
| Table 410 — IC G/L Account | VAR | 3 | 0 |
| Table 413 — IC Partner | VAR | 2 | 0 |
| Table 43 — Purch. Comment Line | VAR | 2 | 0 |
| Table 44 — Sales Comment Line | VAR | 4 | 0 |
| Table 480 — Dimension Set Entry | VAR | 2 | 1 |
| Table 50003 — Proforma Inv. Header | VAR | 7 | 1 |
| Table 50004 — Proforma Inv. Line | VAR | 4 | 1 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 2 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 4 | 0 |
| Table 5406 — Prod. Order Line | VAR | 12 | 0 |
| Table 5407 — Prod. Order Component | VAR | 11 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 3 | 0 |
| Table 5600 — Fixed Asset | VAR | 2 | 0 |
| Table 5603 — FA Setup | VAR | 2 | 0 |
| Table 5606 — FA Posting Group | VAR | 2 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 2 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 3 | 0 |
| Table 5717 — Item Cross Reference | VAR | 8 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 2 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 8 | 1 |
| Table 5741 — Transfer Line | VAR | 13 | 1 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 4 | 1 |
| Table 5747 — Transfer Receipt Line | VAR | 1 | 1 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 16 | 0 |
| Table 5769 — Warehouse Setup | VAR | 3 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5800 — Item Charge | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 6 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | VAR | 4 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 4 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 14 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5940 — Service Item | VAR | 2 | 0 |
| Table 5964 — Service Contract Line | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 3 | 0 |
| Table 5990 — Service Shipment Header | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 2 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 9 | 0 |
| Table 6504 — Serial No. Information | VAR | 4 | 0 |
| Table 6505 — Lot No. Information | VAR | 4 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 9 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6520 — Item Tracing Buffer | VAR | 34 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6635 — Return Reason | VAR | 2 | 0 |
| Table 6650 — Return Shipment Header | VAR | 5 | 0 |
| Table 6651 — Return Shipment Line | VAR | 4 | 0 |
| Table 6660 — Return Receipt Header | VAR | 6 | 0 |
| Table 6661 — Return Receipt Line | VAR | 5 | 0 |
| Table 7 — Standard Text | VAR | 2 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 3 | 0 |
| Table 7312 — Warehouse Entry | VAR | 8 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 11 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 10 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 2 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 11 | 0 |
| Table 90 — BOM Component | VAR | 2 | 0 |
| Table 900 — Assembly Header | VAR | 52 | 0 |
| Table 901 — Assembly Line | VAR | 31 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 9 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 910 — Posted Assembly Header | VAR | 13 | 0 |
| Table 911 — Posted Assembly Line | VAR | 3 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 3 | 0 |
| Table 92 — Customer Posting Group | VAR | 3 | 0 |
| Table 93 — Vendor Posting Group | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 4 | 0 |
| Table 99 — Item Vendor | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 2 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 2 | 0 |
| Table 99000799 — Order Tracking Entry | VAR | 4 | 0 |
| Table 99000829 — Planning Component | VAR | 10 | 0 |
| Table 99000849 — Action Message Entry | VAR | 7 | 0 |
| Table 1003 — Job Planning Line | WRITE | 1 | 0 |
| Table 1022 — Job Planning Line Invoice | WRITE | 1 | 0 |
| Table 290 — VAT Amount Line | WRITE | 12 | 0 |
| Table 336 — Tracking Specification | WRITE | 6 | 0 |
| Table 337 — Reservation Entry | WRITE | 87 | 1 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 36 — Sales Header | WRITE | 1 | 0 |
| Table 37 — Sales Line | WRITE | 29 | 1 |
| Table 38 — Purchase Header | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 16 | 0 |
| Table 43 — Purch. Comment Line | WRITE | 1 | 0 |
| Table 44 — Sales Comment Line | WRITE | 2 | 0 |
| Table 50003 — Proforma Inv. Header | WRITE | 2 | 1 |
| Table 50004 — Proforma Inv. Line | WRITE | 2 | 1 |
| Table 5740 — Transfer Header | WRITE | 3 | 1 |
| Table 5741 — Transfer Line | WRITE | 3 | 1 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5805 — Item Charge Assignment (Purch) | WRITE | 3 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 3 | 0 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5964 — Service Contract Line | WRITE | 1 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6520 — Item Tracing Buffer | WRITE | 8 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 8 | 0 |
| Table 901 — Assembly Line | WRITE | 6 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
| Table 910 — Posted Assembly Header | WRITE | 1 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 15 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn | MODIFIED_STANDARD | Codeunit 99000845.DeleteReservEntries | STANDARD_UNCHANGED |
| Codeunit 6500.CopyItemLedgEntryTrkgToPurchLn | MODIFIED_STANDARD | Codeunit 99000845.SetPurchLine | STANDARD_UNCHANGED |
| Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn | MODIFIED_STANDARD | Codeunit 99000831.UpdateOrderTracking | STANDARD_UNCHANGED |
| Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn | MODIFIED_STANDARD | Codeunit 99000845.DeleteReservEntries | STANDARD_UNCHANGED |
| Codeunit 6500.CopyItemLedgEntryTrkgToSalesLn | MODIFIED_STANDARD | Codeunit 99000845.SetSalesLine | STANDARD_UNCHANGED |
| Codeunit 6500.CopyItemTracking2 | MODIFIED_STANDARD | Codeunit 99000845.SetPointerFilter | STANDARD_UNCHANGED |
| Codeunit 6500.CreateWhseItemTrkgBatch | MODIFIED_STANDARD | Codeunit 5775.GetSourceType | STANDARD_UNCHANGED |
| Codeunit 6500.CreateWhseItemTrkgForResEntry | MODIFIED_STANDARD | Codeunit 5775.GetSourceType | STANDARD_UNCHANGED |
| Codeunit 6500.ExistingExpirationDate | MODIFIED_STANDARD | Codeunit 6520.SpecificTracking | STANDARD_UNCHANGED |
| Codeunit 6500.InitTrackingSpecification | MODIFIED_STANDARD | Codeunit 5775.GetSourceType | STANDARD_UNCHANGED |
| Codeunit 6500.IsResEntryReservedAgainstATO | MODIFIED_STANDARD | Table 904.AsmExistsForSalesLine | STANDARD_UNCHANGED |
| Codeunit 6500.ModifLocCode | ADDED | Table 37.UpdateWithWarehouseShip | MODIFIED_STANDARD |
| Codeunit 6500.SynchronizeItemTracking | MODIFIED_STANDARD | Codeunit 99000845.SetPointerFilter | STANDARD_UNCHANGED |
| Codeunit 6500.SynchronizeItemTracking2 | MODIFIED_STANDARD | Codeunit 99000830.SignFactor | STANDARD_UNCHANGED |
| Codeunit 6500.SynchronizeItemTracking2 | MODIFIED_STANDARD | Codeunit 99000845.GetSourceRecordValue | STANDARD_UNCHANGED |
| Codeunit 6500.SynchronizeItemTracking2 | MODIFIED_STANDARD | Codeunit 99000845.SetPointerFilter | STANDARD_UNCHANGED |
| Codeunit 6500.SynchronizeWhseActivItemTrkg | MODIFIED_STANDARD | Codeunit 99000845.SetPointerFilter | STANDARD_UNCHANGED |
| Page 6510.SetSource | MODIFIED_STANDARD | Codeunit 99000830.SignFactor | STANDARD_UNCHANGED |
| Table 111.AsmToShipmentExists | MODIFIED_STANDARD | Table 914.AsmExistsForPostedShipmentLine | STANDARD_UNCHANGED |
| Table 37.AsmToOrderExists | MODIFIED_STANDARD | Table 904.AsmExistsForSalesLine | STANDARD_UNCHANGED |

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

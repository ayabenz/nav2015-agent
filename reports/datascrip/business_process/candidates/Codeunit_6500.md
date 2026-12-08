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
  - Evidence: `Codeunit6500.txt:969` — `TempItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:970` — `TempItemLedgEntry.SETRANGE("Serial No.",TempItemLedgEntry2."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:971` — `TempItemLedgEntry.SETRANGE("Lot No.",TempItemLedgEntry2."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:972` — `TempItemLedgEntry.SETRANGE("Warranty Date",TempItemLedgEntry2."Warranty Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:973` — `TempItemLedgEntry.SETRANGE("Expiration Date",TempItemLedgEntry2."Expiration Date");`
- **record_write** — IF (TempItemLedgEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:978` — `TempItemLedgEntry.MODIFY;`
- **record_write** — IF (TempItemLedgEntry.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:980` — `TempItemLedgEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:982` — `TempItemLedgEntry.RESET;`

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
  - Evidence: `Codeunit6500.txt:1624` — `WhseItemTrkgLine.CALCFIELDS("Put-away Qty. (Base)","Pick Qty. (Base)");`
- **record_validation** — IF (NOT Registering) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1632-1633` — `WhseItemTrkgLine.VALIDATE("Quantity Handled (Base)",
          WhseActivQtyBase + WhseItemTrkgLine."Qty. Registered (Base)")`
- **record_validation** — IF (NOT Registering) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1635-1636` — `WhseItemTrkgLine.VALIDATE("Quantity Handled (Base)",
          WhseItemTrkgLine."Qty. Registered (Base)");`
- **record_validation** — IF (WhseItemTrkgLine."Quantity (Base)" >= WhseItemTrkgLine."Quantity Handled (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1639-1640` — `WhseItemTrkgLine.VALIDATE("Qty. to Handle (Base)",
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

### Codeunit 6500.CallPostedItemTrackingForm

- Depth: 0
- Call path: Codeunit 6500.CallPostedItemTrackingForm
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **object_run** — IF (NOT TempItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:571` — `PAGE.RUNMODAL(PAGE::"Posted Item Tracking Lines",TempItemLedgEntry);`
- **exit** — IF (NOT TempItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:572` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:574` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit6500.txt:600` — `ItemEntryRelation.SETCURRENTKEY("Order No.","Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:601` — `ItemEntryRelation.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:602` — `ItemEntryRelation.SETRANGE("Order No.",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:603` — `ItemEntryRelation.SETRANGE("Order Line No.",RefNo);`
- **record_lookup** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:606-607` — `REPEAT
          ItemLedgEntry.GET(ItemEntryRelation."Item Entry No.");`
- **object_run** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:611` — `PAGE.RUNMODAL(PAGE::"Posted Item Tracking Lines",TempItemLedgEntry);`
- **exit** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:612` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:614` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit6500.txt:625` — `PAGE.RUNMODAL(PAGE::"Posted Item Tracking Lines",TempItemLedgEntry);`
- **exit** — IF (NOT TempItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:626` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:628` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit6500.txt:639-640` — `ItemLedgEntry.SETCURRENTKEY("Order Type","Order No.","Order Line No.",
        "Entry Type","Prod. Order Comp. Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:642` — `ItemLedgEntry.SETRANGE("Order Type",ItemLedgEntry."Order Type"::Production);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:643` — `ItemLedgEntry.SETRANGE("Order No.",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:644` — `ItemLedgEntry.SETRANGE("Order Line No.",ProdOrderLine);`
- **record_filter** — CASE (Type) = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:649` — `ItemLedgEntry.SETRANGE("Entry Type",ItemLedgEntry."Entry Type"::Output);`
- **record_filter** — CASE (Type) = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:650` — `ItemLedgEntry.SETRANGE("Prod. Order Comp. Line No.",0);`
- **record_filter** — CASE (Type) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:654` — `ItemLedgEntry.SETRANGE("Entry Type",ItemLedgEntry."Entry Type"::Consumption);`
- **record_filter** — CASE (Type) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:655` — `ItemLedgEntry.SETRANGE("Prod. Order Comp. Line No.",RefNo);`
- **exit** — CASE (Type) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:658` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:665` — `TempItemLedgEntry.INSERT;`
- **exit** — IF (TempItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:670` — `EXIT(FALSE);`
- **object_run** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:672` — `PAGE.RUNMODAL(PAGE::"Posted Item Tracking Lines",TempItemLedgEntry);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:673` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit6500.txt:3544` — `TempItemLotInfo.DELETEALL;`
- **error** — IF (ErrorFound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3585` — `ERROR(ErrMsgTxt);`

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
  - Evidence: `Codeunit6500.txt:2176-2178` — `SourceItemTrkgLine.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2179` — `SourceItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2180` — `SourceItemTrkgLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2181` — `SourceItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2182` — `SourceItemTrkgLine.SETRANGE("Source Batch Name",'');`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2184` — `SourceItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2185` — `SourceItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2187` — `SourceItemTrkgLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2188` — `SourceItemTrkgLine.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — IF (SourceItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2191-2196` — `REPEAT
            IF (SourceItemTrkgLine."Serial No." <> '') OR
               (SourceItemTrkgLine."Lot No." <> '')
            THEN BEGIN
              TempWhseItemTrkgLine.SETCURRENTKEY(
                "Source ID","Source Type","Source Subtype","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2197` — `TempWhseItemTrkgLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2198` — `TempWhseItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2199` — `TempWhseItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2200` — `TempWhseItemTrkgLine.SETRANGE("Serial No.",SourceItemTrkgLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2201` — `TempWhseItemTrkgLine.SETRANGE("Lot No.",SourceItemTrkgLine."Lot No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2203` — `TempWhseItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2204` — `TempWhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2206` — `TempWhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2207` — `TempWhseItemTrkgLine.SETRANGE("Source Prod. Order Line",0);`
- **record_write** — IF (TempWhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2211` — `TempWhseItemTrkgLine.DELETE`
- **record_write** — IF (TempWhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2240` — `WhseItemTrackingLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2245` — `TempWhseItemTrkgLine.RESET;`
- **record_lookup** — IF (TempWhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2247-2252` — `REPEAT
            IF ((TempWhseItemTrkgLine."Serial No." <> '') OR
                (TempWhseItemTrkgLine."Lot No." <> '')) AND
               (TempWhseItemTrkgLine."Quantity Handled (Base)" = 0)
            THEN BEGIN
              WhseItemTrackingLine.GET(TempWhseItemTrkgLine."Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2253` — `WhseItemTrackingLine.DELETE;`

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
  - Evidence: `Codeunit6500.txt:1859` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN → IF (ItemTrackingCode.Code <> Item."Item Tracking Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1862` — `ItemTrackingCode.GET(Item."Item Tracking Code");`
- **error** — IF (NOT (SNRequired OR LNRequired) AND ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1867` — `ERROR(Text005,Item.FIELDCAPTION("No."),ItemNo);`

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
  - Evidence: `Codeunit6500.txt:939` — `TempItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:940` — `TempItemLedgEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:941` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:942` — `ItemEntryRelation.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:943` — `ItemEntryRelation.SETRANGE("Source Subtype",SourceSubtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:944` — `ItemEntryRelation.SETRANGE("Source ID",SourceID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:945` — `ItemEntryRelation.SETRANGE("Source Batch Name",SourceBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:946` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",SourceProdOrderLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:947` — `ItemEntryRelation.SETRANGE("Source Ref. No.",SourceRefNo);`
- **record_lookup** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:949-950` — `REPEAT
          ItemLedgEntry.GET(ItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:952` — `TempItemLedgEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:955` — `EXIT(Quantity = TotalQty);`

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
  - Evidence: `Codeunit6500.txt:3509-3516` — `WhseItemTrkgLinLocal.SETCURRENTKEY(
        "Source ID",
        "Source Type",
        "Source Subtype",
        "Source Batch Name",
        "Source Prod. Order Line",
        "Source Ref. No.",
        "Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3517` — `WhseItemTrkgLinLocal.SETRANGE("Source ID",WhseJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3518` — `WhseItemTrkgLinLocal.SETRANGE("Source Type",DATABASE::"Warehouse Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3519` — `WhseItemTrkgLinLocal.SETRANGE("Source Batch Name",WhseJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3520` — `WhseItemTrkgLinLocal.SETRANGE("Source Ref. No.",WhseJnlLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3521` — `WhseItemTrkgLinLocal.SETRANGE("Location Code",WhseJnlLine."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3522` — `WhseItemTrkgLinLocal.SETRANGE("Item No.",WhseJnlLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3523` — `WhseItemTrkgLinLocal.SETRANGE("Variant Code",WhseJnlLine."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3524` — `WhseItemTrkgLinLocal.SETRANGE("Qty. per Unit of Measure",WhseJnlLine."Qty. per Unit of Measure");`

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
  - Evidence: `Codeunit6500.txt:3215` — `TempItemLedgEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3216` — `TempItemLedgEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3224` — `TempItemLedgEntry.RESET;`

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
  - Evidence: `Codeunit6500.txt:560` — `EXIT(STRSUBSTNO('"%1";"%2";"%3";"%4";"%5";"%6"',Type,Subtype,StrArray[1],StrArray[2],ProdOrderLine,RefNo));`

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
  - Evidence: `Codeunit6500.txt:782` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:784` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:785` — `ItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:786` — `ItemEntryRelation.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:787` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:792` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Sales Shipment Line");`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:793` — `ItemEntryRelation.SETRANGE("Source ID",ToSalesInvLine."Shipment No.");`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:794` — `ItemEntryRelation.SETRANGE("Source Ref. No.",ToSalesInvLine."Shipment Line No.");`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:798` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Return Receipt Line");`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:799` — `ItemEntryRelation.SETRANGE("Source ID",ToSalesInvLine."Return Receipt No.");`
- **record_filter** — CASE (ToSalesInvLine."Document Type") = ToSalesInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:800` — `ItemEntryRelation.SETRANGE("Source Ref. No.",ToSalesInvLine."Return Receipt Line No.");`
- **record_validation** — CASE (ToSalesInvLine."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:803` — `ToSalesInvLine.FIELDERROR("Document Type",FORMAT(ToSalesInvLine."Document Type"));`
- **exit** — IF (NOT ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:807` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:809-810` — `REPEAT
        TrackingSpecification.GET(ItemEntryRelation."Item Entry No.");`
- **record_validation** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:820` — `ReservEntry.VALIDATE("Quantity (Base)",QtyBase);`
- **record_write** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:823` — `ReservEntry.INSERT;`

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
  - Evidence: `Codeunit6500.txt:837` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:839` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:840` — `ItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:841` — `ItemEntryRelation.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:842` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:847` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Purch. Rcpt. Line");`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:848` — `ItemEntryRelation.SETRANGE("Source ID",ToPurchInvLine."Receipt No.");`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:849` — `ItemEntryRelation.SETRANGE("Source Ref. No.",ToPurchInvLine."Receipt Line No.");`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:853` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Return Shipment Line");`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:854` — `ItemEntryRelation.SETRANGE("Source ID",ToPurchInvLine."Return Shipment No.");`
- **record_filter** — CASE (ToPurchInvLine."Document Type") = ToPurchInvLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:855` — `ItemEntryRelation.SETRANGE("Source Ref. No.",ToPurchInvLine."Return Shipment Line No.");`
- **record_validation** — CASE (ToPurchInvLine."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:858` — `ToPurchInvLine.FIELDERROR("Document Type",FORMAT(ToPurchInvLine."Document Type"));`
- **exit** — IF (NOT ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:862` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:864-865` — `REPEAT
        TrackingSpecification.GET(ItemEntryRelation."Item Entry No.");`
- **record_validation** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:875` — `ReservEntry.VALIDATE("Quantity (Base)",QtyBase);`
- **record_write** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:878` — `ReservEntry.INSERT;`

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
  - Evidence: `Codeunit6500.txt:892` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:894` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:895` — `ItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:896` — `ItemEntryRelation.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:897` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — CASE (ToServLine."Document Type") = ToServLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:902` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Service Shipment Line");`
- **record_filter** — CASE (ToServLine."Document Type") = ToServLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:903` — `ItemEntryRelation.SETRANGE("Source ID",ToServLine."Shipment No.");`
- **record_filter** — CASE (ToServLine."Document Type") = ToServLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:904` — `ItemEntryRelation.SETRANGE("Source Ref. No.",ToServLine."Shipment Line No.");`
- **record_validation** — CASE (ToServLine."Document Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:907` — `ToServLine.FIELDERROR("Document Type",FORMAT(ToServLine."Document Type"));`
- **exit** — IF (NOT ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:911` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:913-914` — `REPEAT
        TrackingSpecification.GET(ItemEntryRelation."Item Entry No.");`
- **record_validation** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:924` — `ReservEntry.VALIDATE("Quantity (Base)",QtyBase);`
- **record_write** — IF (QtyBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:927` — `ReservEntry.INSERT;`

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
  - Evidence: `Codeunit6500.txt:2313` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2315` — `ItemTrackingComment1.SETRANGE(Type,InfoType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2316` — `ItemTrackingComment1.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2317` — `ItemTrackingComment1.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2318` — `ItemTrackingComment1.SETRANGE("Serial/Lot No.",NewSerialLotNo);`
- **record_write** — IF (NOT ItemTrackingComment1.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2321` — `ItemTrackingComment1.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2323` — `ItemTrackingComment.SETRANGE(Type,InfoType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2324` — `ItemTrackingComment.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2325` — `ItemTrackingComment.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2326` — `ItemTrackingComment.SETRANGE("Serial/Lot No.",SerialLotNo);`
- **exit** — IF (ItemTrackingComment.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2329` — `EXIT;`
- **record_write** — IF (ItemTrackingComment.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2335` — `ItemTrackingComment1.INSERT;`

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
  - Evidence: `Codeunit6500.txt:3109` — `EXIT;`
- **record_validation** — IF (ToPurchLine."Job No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3162` — `ReservEntry.VALIDATE("Quantity (Base)","Remaining Quantity" * SignFactor)`
- **record_lookup** — IF (ToPurchLine."Job No." = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3164` — `ItemLedgEntry.GET("Entry No.");`
- **record_validation** — IF (ToPurchLine."Job No." = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3165` — `ReservEntry.VALIDATE("Quantity (Base)",ABS(ItemLedgEntry.Quantity) * SignFactor);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3194` — `ReservEntry.INSERT;`
- **record_validation** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3201-3203` — `ToPurchLine.VALIDATE(
              "Unit Cost (LCY)",
              ABS(TotalCostLCY / ItemLedgEntryQty) * ToPurchLine."Qty. per Unit of Measure");`
- **record_write** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3208` — `ToPurchLine.MODIFY;`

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
  - Evidence: `Codeunit6500.txt:3005` — `EXIT;`
- **record_validation** — IF (FillExactCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3045` — `ReservEntry.VALIDATE("Quantity (Base)","Shipped Qty. Not Returned" * SignFactor)`
- **record_validation** — IF (FillExactCostRevLink) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3047` — `ReservEntry.VALIDATE("Quantity (Base)",Quantity * SignFactor);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3075` — `ReservEntry.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3077` — `TempReservEntry.INSERT;`
- **record_validation** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3082-3084` — `ToSalesLine.VALIDATE(
              "Unit Cost (LCY)",
              ABS(TotalCostLCY / ItemLedgEntryQty) * ToSalesLine."Qty. per Unit of Measure");`
- **record_write** — IF (FillExactCostRevLink AND NOT MissingExCostRevLink) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3089` — `ToSalesLine.MODIFY;`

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
  - Evidence: `Codeunit6500.txt:740` — `ReservEntry.SETFILTER("Reservation Status",'<>%1',ReservEntry."Reservation Status"::Reservation);`
- **record_write** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:756` — `TempReservEntry.INSERT;`
- **record_filter** — IF (TempReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:763` — `ReservEntry1.RESET;`
- **record_write** — IF (TempReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:767` — `ReservEntry1.INSERT;`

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
  - Evidence: `Codeunit6500.txt:2266` — `ERROR('');`
- **record_write** — IF (NewLotNoInfo.GET(LotNoInfo."Item No.",LotNoInfo."Variant Code",NewLotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2268` — `NewLotNoInfo.MODIFY;`
- **record_write** — IF (NewLotNoInfo.GET(LotNoInfo."Item No.",LotNoInfo."Variant Code",NewLotNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2272` — `NewLotNoInfo.INSERT;`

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
  - Evidence: `Codeunit6500.txt:2290` — `ERROR('');`
- **record_write** — IF (NewSerialNoInfo.GET(SerialNoInfo."Item No.",SerialNoInfo."Variant Code",NewSerialNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2292` — `NewSerialNoInfo.MODIFY;`
- **record_write** — IF (NewSerialNoInfo.GET(SerialNoInfo."Item No.",SerialNoInfo."Variant Code",NewSerialNo)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2296` — `NewSerialNoInfo.INSERT;`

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
  - Evidence: `Codeunit6500.txt:1505-1508` — `WITH WhseWkshLine DO BEGIN
        SourceItemTrackingLine.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1509` — `SourceItemTrackingLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1510` — `SourceItemTrackingLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1511` — `SourceItemTrackingLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1512` — `SourceItemTrackingLine.SETRANGE("Source Batch Name",'');`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1516` — `SourceItemTrackingLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1517` — `SourceItemTrackingLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — CASE (SourceType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1520` — `SourceItemTrackingLine.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — CASE (SourceType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1521` — `SourceItemTrackingLine.SETRANGE("Source Prod. Order Line",0);`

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
  - Evidence: `Codeunit6500.txt:1458-1459` — `WITH WhseWkshLine DO BEGIN
        WhseItemTrackingLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1463-1464` — `WhseItemEntryRelation.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1465` — `WhseItemEntryRelation.SETRANGE("Source ID","Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1466` — `WhseItemEntryRelation.SETRANGE("Source Type",DATABASE::"Posted Whse. Receipt Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1467` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1468` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.","Whse. Document Line No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1482` — `ItemLedgEntry.GET(WhseItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1492` — `WhseItemTrackingLine.INSERT;`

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
  - Evidence: `Codeunit6500.txt:1541` — `EXIT;`
- **exit** — IF ((SourceItemTrackingLine."Serial No." = '') AND
         (SourceItemTrackingLine."Lot No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1546` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1601` — `WhseItemTrackingLine.INSERT;`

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
  - Evidence: `Codeunit6500.txt:1046` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1047` — `ItemEntryRelation.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1048` — `ItemEntryRelation.SETRANGE("Source Subtype",SourceSubtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1049` — `ItemEntryRelation.SETRANGE("Source ID",SourceID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1050` — `ItemEntryRelation.SETRANGE("Source Batch Name",SourceBatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1051` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",SourceProdOrderLine);`
- **record_filter** — IF (NOT DeleteAllDocLines) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1053` — `ItemEntryRelation.SETRANGE("Source Ref. No.",SourceRefNo);`
- **record_write** — IF (NOT ItemEntryRelation.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1055` — `ItemEntryRelation.DELETEALL;`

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
  - Evidence: `Codeunit6500.txt:109` — `TrackingSpecification.SETCURRENTKEY("Source ID");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:112` — `TrackingSpecification.DELETEALL;`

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
  - Evidence: `Codeunit6500.txt:1062` — `ValueEntryRelation.SETCURRENTKEY("Source RowId");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1063` — `ValueEntryRelation.SETRANGE("Source RowId",RowID);`
- **record_write** — IF (NOT ValueEntryRelation.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1065` — `ValueEntryRelation.DELETEALL;`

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
  - Evidence: `Codeunit6500.txt:2369` — `EXIT;`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2376` — `ItemLedgEntry.SETFILTER("Expiration Date",'<>%1',ItemLedgEntry."Expiration Date");`
- **record_filter** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2377` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **error** — IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) THEN → IF (NOT ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2379` — `ERROR(Text007,LotNo);`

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
  - Evidence: `Codeunit6500.txt:2389` — `EXIT;`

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
  - Evidence: `Codeunit6500.txt:2403` — `EXIT;`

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
  - Evidence: `Codeunit6500.txt:2881` — `TempTrackingSpecBuffer.RESET;`
- **record_write** — IF (ItemTrackingExistsInBuffer(TempTrackingSpecBuffer,Type,Subtype,ID,BatchName,ProdOrderLine,RefNo,LN,SN)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2887` — `TempTrackingSpecBuffer.MODIFY;`
- **record_write** — IF (ItemTrackingExistsInBuffer(TempTrackingSpecBuffer,Type,Subtype,ID,BatchName,ProdOrderLine,RefNo,LN,SN)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2894` — `TempTrackingSpecBuffer.INSERT;`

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
  - Evidence: `Codeunit6500.txt:2915-2916` — `ReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name",
        "Source Prod. Order Line","Reservation Status","Shipment Date","Expected Receipt Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2917` — `ReservEntry.SETRANGE("Source ID",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2918` — `ReservEntry.SETRANGE("Source Ref. No.",RefNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2919` — `ReservEntry.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2920` — `ReservEntry.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2921` — `ReservEntry.SETRANGE("Source Batch Name",BatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2922` — `ReservEntry.SETRANGE("Source Prod. Order Line",ProdOrderLine);`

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
  - Evidence: `Codeunit6500.txt:2929-2930` — `TrackingSpec.SETCURRENTKEY("Source ID","Source Type","Source Subtype","Source Batch Name",
        "Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2931` — `TrackingSpec.SETRANGE("Source ID",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2932` — `TrackingSpec.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2933` — `TrackingSpec.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2934` — `TrackingSpec.SETRANGE("Source Batch Name",BatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2935` — `TrackingSpec.SETRANGE("Source Prod. Order Line",ProdOrderLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2936` — `TrackingSpec.SETRANGE("Source Ref. No.",RefNo);`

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
  - Evidence: `Codeunit6500.txt:1072` — `ItemLedgerEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1073` — `ItemLedgerEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1074` — `ItemLedgerEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1075` — `ItemLedgerEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1076` — `ItemLedgerEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1077` — `ItemLedgerEntry.SETRANGE(Positive,TRUE);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1079` — `ItemLedgerEntry.SETRANGE("Serial No.",SerialNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1080` — `EXIT(ItemLedgerEntry.FINDFIRST);`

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
  - Evidence: `Codeunit6500.txt:124` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:126` — `ItemTrackingCode.GET(ItemTrackingCode.Code);`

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
  - Evidence: `Codeunit6500.txt:2342` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2343` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive,"Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2345` — `ItemLedgEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2346` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2347` — `ItemLedgEntry.SETRANGE("Variant Code",Variant);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2349` — `ItemLedgEntry.SETRANGE("Lot No.",LotNo)`
- **record_filter** — IF (LotNo <> '') ELSE → IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2352` — `ItemLedgEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2353` — `ItemLedgEntry.SETRANGE(Positive,TRUE);`
- **exit** — IF (NOT ItemLedgEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2356` — `EXIT(ItemLedgEntry.FINDLAST);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2358` — `ItemLedgEntry.SETRANGE(Open);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2359` — `EXIT(ItemLedgEntry.FINDLAST);`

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
  - Evidence: `Codeunit6500.txt:2489` — `EXIT(TRUE);`
- **exit** — IF (EntriesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2493` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2496` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit6500.txt:2505` — `EXIT(TRUE);`
- **exit** — IF (EntriesExist) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2509` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2512` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit6500.txt:3501` — `TempGlobalWhseItemTrkgLine.DELETEALL;`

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
  - Evidence: `Codeunit6500.txt:1402-1404` — `WITH WhseWkshLine DO BEGIN
        IF "Whse. Document Type" = "Whse. Document Type"::Receipt THEN BEGIN
          PostedWhseReceiptLine.SETRANGE("No.","Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1411-1412` — `WhseItemTrkgLine.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1414` — `WhseItemTrkgLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1416` — `WhseItemTrkgLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1417` — `WhseItemTrkgLine.SETRANGE("Source ID","Source No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1418` — `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1419` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1421` — `WhseItemTrkgLine.SETRANGE("Source ID","Whse. Document No.");`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1422` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Whse. Document Line No.");`
- **record_write** — IF (WhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1429` — `WhseItemTrkgLine.MODIFY;`
- **record_write** — IF (WhseItemTrkgLine.FINDSET) THEN → IF (SourceType IN [DATABASE::"Prod. Order Component",DATABASE::"Assembly Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1432` — `TempWhseItemTrkgLine.INSERT;`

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
  - Evidence: `Codeunit6500.txt:102` — `TrackingSpecification.INSERT;`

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
  - Evidence: `Codeunit6500.txt:1701-1702` — `WITH PostedWhseReceiptLine DO BEGIN
        WhseItemEntryRelation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1703-1704` — `WhseItemEntryRelation.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1705` — `WhseItemEntryRelation.SETRANGE("Source ID","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1706` — `WhseItemEntryRelation.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1707` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1708` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.","Line No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1710` — `WhseItemTrkgLine.SETCURRENTKEY("Source ID","Source Type","Source Subtype");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1711` — `WhseItemTrkgLine.SETRANGE("Source ID","No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1712` — `WhseItemTrkgLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1713` — `WhseItemTrkgLine.SETRANGE("Source Subtype",0);`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1714` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.","Line No.");`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1715` — `WhseItemTrkgLine.DELETEALL;`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1716` — `WhseItemTrkgLine.SETCURRENTKEY("Serial No.","Lot No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1717-1718` — `REPEAT
            WhseItemTrkgLine.SETRANGE("Serial No.",WhseItemEntryRelation."Serial No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1719` — `WhseItemTrkgLine.SETRANGE("Lot No.",WhseItemEntryRelation."Lot No.");`
- **record_lookup** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1720` — `ItemLedgEntry.GET(WhseItemEntryRelation."Item Entry No.");`
- **record_validation** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1744` — `WhseItemTrkgLine.VALIDATE("Quantity (Base)",ItemLedgEntry.Quantity);`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1745` — `WhseItemTrkgLine.INSERT;`
- **record_validation** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1747` — `WhseItemTrkgLine.VALIDATE("Quantity (Base)",WhseItemTrkgLine."Quantity (Base)" + ItemLedgEntry.Quantity);`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (NOT WhseItemTrkgLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1750` — `WhseItemTrkgLine.MODIFY;`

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
  - Evidence: `Codeunit6500.txt:1022` — `EXIT(Subtype IN [1,5]);`
- **exit** — CASE (Type) = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1024` — `EXIT(Subtype IN [1,5]);`
- **exit** — CASE (Type) = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1026` — `EXIT(Subtype IN [2,3]);`
- **exit** — CASE (Type) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1028` — `EXIT(Subtype IN [2,3]);`
- **exit** — CASE (Type) = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1030` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1032` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1034` — `EXIT(TRUE);`
- **exit** — CASE (Type) = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1036` — `EXIT(Subtype IN [1]);`
- **exit** — CASE (Type) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1038` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit6500.txt:470` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:472` — `ReservationEntry2.GET(ReservationEntry."Entry No.",NOT ReservationEntry.Positive);`
- **exit** — IF ((ReservationEntry2."Source Type" <> DATABASE::"Assembly Header") OR
         (ReservationEntry2."Source Subtype" <> AssembleToOrderLink."Assembly Document Type") OR
         (ReservationEntry2."Source ID" <> AssembleToOrderLink."Assembly Document No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:477` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:479` — `EXIT(TRUE);`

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
  - Evidence: `Codeunit6500.txt:450` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:452` — `ReservationEntry2.GET(ReservationEntry."Entry No.",NOT ReservationEntry.Positive);`
- **exit** — IF (ReservationEntry2."Source Type" = DATABASE::"Item Ledger Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:454` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:456` — `EXIT(IsResEntryReservedAgainstATO(ReservationEntry));`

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
  - Evidence: `Codeunit6500.txt:2838-2839` — `TempTrackingSpecBuffer.SETCURRENTKEY("Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2840` — `TempTrackingSpecBuffer.SETRANGE("Source ID",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2841` — `TempTrackingSpecBuffer.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2842` — `TempTrackingSpecBuffer.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2843` — `TempTrackingSpecBuffer.SETRANGE("Source Batch Name",BatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2844` — `TempTrackingSpecBuffer.SETRANGE("Source Prod. Order Line",ProdOrderLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2845` — `TempTrackingSpecBuffer.SETRANGE("Source Ref. No.",RefNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2846` — `TempTrackingSpecBuffer.SETRANGE("Serial No.",SN);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2847` — `TempTrackingSpecBuffer.SETRANGE("Lot No.",LN);`
- **record_lookup** — IF (NOT TempTrackingSpecBuffer.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2850` — `TempTrackingSpecBuffer.FINDFIRST;`
- **exit** — IF (NOT TempTrackingSpecBuffer.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2851` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2853` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit6500.txt:1798` — `EXIT(FALSE);`
- **exit** — IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1801` — `EXIT(FALSE);`
- **exit** — IF (NOT (SNRequired OR LNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1805` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1807-1808` — `WhseShipmentLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1809` — `WhseShipmentLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1810` — `WhseShipmentLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1811` — `WhseShipmentLine.SETRANGE("Source No.",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1812` — `WhseShipmentLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (NOT WhseShipmentLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1814` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1816-1817` — `WhseWkshLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1818` — `WhseWkshLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1819` — `WhseWkshLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1820` — `WhseWkshLine.SETRANGE("Source No.",ID);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1822` — `WhseWkshLine.SETRANGE("Source Line No.",ProdOrderLine);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1823` — `WhseWkshLine.SETRANGE("Source Subline No.",RefNo);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1825` — `WhseWkshLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (WhseWkshLine.FINDFIRST) THEN → IF (WhseWkshTemplate.GET(WhseWkshLine."Worksheet Template Name")) THEN → IF (WhseWkshTemplate.Type = WhseWkshTemplate.Type::Pick) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1829` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1831-1832` — `WhseActivLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1833` — `WhseActivLine.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1834` — `WhseActivLine.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1835` — `WhseActivLine.SETRANGE("Source No.",ID);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1837` — `WhseActivLine.SETRANGE("Source Line No.",ProdOrderLine);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1838` — `WhseActivLine.SETRANGE("Source Subline No.",RefNo);`
- **record_filter** — IF (Type IN [DATABASE::"Prod. Order Component",DATABASE::"Prod. Order Line"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1840` — `WhseActivLine.SETRANGE("Source Line No.",RefNo);`
- **exit** — IF (WhseActivLine.FINDFIRST) THEN → IF (WhseActivLine."Activity Type" IN [WhseActivLine."Activity Type"::Pick,
                                             WhseActivLine."Activity Type"::"Invt. Put-away",
                                             WhseActivLine."Activity Type"::"Invt. Pick"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1846` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1848` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit6500.txt:3401-3404` — `WITH SourceTrackingSpec DO BEGIN
        TrackingSpecification.SETCURRENTKEY(
          "Source ID","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3406` — `TrackingSpecification.SETRANGE("Source ID","Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3407` — `TrackingSpecification.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3408` — `TrackingSpecification.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3409` — `TrackingSpecification.SETRANGE("Source Batch Name","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3410` — `TrackingSpecification.SETRANGE("Source Prod. Order Line","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3411` — `TrackingSpecification.SETRANGE("Source Ref. No.","Source Ref. No.");`
- **record_lookup** — IF (NOT TrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3413` — `TrackingSpecification.FINDSET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3419` — `ReservEntry.SETRANGE("Source ID","Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3420` — `ReservEntry.SETRANGE("Source Ref. No.","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3421` — `ReservEntry.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3422` — `ReservEntry.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3423` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3424` — `ReservEntry.SETRANGE("Source Prod. Order Line","Source Prod. Order Line");`
- **record_lookup** — IF (NOT ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3426` — `ReservEntry.FINDSET;`
- **record_lookup** — IF ("Source Type" = DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3432` — `TransferLine.GET("Source ID","Source Ref. No.");`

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
  - Evidence: `Codeunit6500.txt:72` — `ERROR(Text003,SerialNoInfo.FIELDCAPTION("Serial No."),LookupNo);`
- **object_run** — CASE (LookupType) = LookupType::"Serial No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:73` — `PAGE.RUNMODAL(0,SerialNoInfo);`
- **error** — CASE (LookupType) = LookupType::"Lot No." → IF (NOT LotNoInfo.GET(ItemNo,Variant,LookupNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:78` — `ERROR(Text003,LotNoInfo.FIELDCAPTION("Lot No."),LookupNo);`
- **object_run** — CASE (LookupType) = LookupType::"Lot No." (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:79` — `PAGE.RUNMODAL(0,LotNoInfo);`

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
  - Evidence: `Codeunit6500.txt:3653` — `EXIT;`
- **record_filter** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3655` — `ResEntry.SETRANGE(ResEntry."Source ID",SalesLine."Document No.");`
- **record_filter** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3656` — `ResEntry.SETRANGE(ResEntry."Source Ref. No.",SalesLine."Line No.");`
- **record_filter** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3657` — `ResEntry.SETRANGE(ResEntry."Source Type",37);`
- **record_filter** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3658` — `ResEntry.SETRANGE(ResEntry."Source Subtype",5);`
- **record_write** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3659` — `ResEntry.MODIFYALL(ResEntry."Location Code",NewLoc);`
- **record_write** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3663` — `SalesLine.MODIFY(FALSE);`
- **record_write** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) THEN → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND
         ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"
         AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) ELSE → IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3669` — `SalesLine.MODIFY;`
- **error** — IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3674` — `ERROR('the document must be open')`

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
  - Evidence: `Codeunit6500.txt:2038` — `TransLine.GET(TempReservEntry."Source ID",TempReservEntry."Source Ref. No.");`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2039` — `TempReservEntry.MODIFYALL("Reservation Status",TempReservEntry."Reservation Status"::Surplus);`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2041` — `TempReservEntry.MODIFYALL("Location Code",TransLine."Transfer-from Code");`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2042` — `TempReservEntry.MODIFYALL("Expected Receipt Date",0D);`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2043` — `TempReservEntry.MODIFYALL("Shipment Date",TransLine."Shipment Date");`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2045` — `TempReservEntry.MODIFYALL("Location Code",TransLine."Transfer-to Code");`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2046` — `TempReservEntry.MODIFYALL("Expected Receipt Date",TransLine."Receipt Date");`
- **record_write** — IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") THEN → IF (TempReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2047` — `TempReservEntry.MODIFYALL("Shipment Date",0D);`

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
  - Evidence: `Codeunit6500.txt:2603` — `PurchaseLine.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2604` — `PurchaseLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT PurchaseLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2606` — `PurchaseLine.FINDSET;`
- **record_lookup** — IF (NOT PurchaseLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2607-2612` — `REPEAT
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
  - Evidence: `Codeunit6500.txt:2628` — `SalesLine.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2629` — `SalesLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT SalesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2631` — `SalesLine.FINDSET;`
- **record_lookup** — IF (NOT SalesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2632-2638` — `REPEAT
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
  - Evidence: `Codeunit6500.txt:2715` — `SalesInvoiceLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT SalesInvoiceLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2717` — `SalesInvoiceLine.FINDSET;`
- **record_lookup** — IF (NOT SalesInvoiceLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2718-2724` — `REPEAT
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
  - Evidence: `Codeunit6500.txt:2682` — `SalesShipmentLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT SalesShipmentLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2684` — `SalesShipmentLine.FINDSET;`
- **record_lookup** — IF (NOT SalesShipmentLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2685-2691` — `REPEAT
          IF (SalesShipmentLine.Type = SalesShipmentLine.Type::Item) AND
             (SalesShipmentLine."No." <> '') AND
             (SalesShipmentLine."Quantity (Base)" <> 0)
          THEN BEGIN
            IF Item.GET(SalesShipmentLine."No.") THEN
              Descr := Item.Description;`
- **record_filter** — IF (NOT SalesShipmentLine.ISEMPTY) THEN → IF (RetrieveAsmItemTracking) THEN → IF (SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2696` — `PostedAsmLine.SETRANGE("Document No.",PostedAsmHeader."No.");`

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
  - Evidence: `Codeunit6500.txt:2654` — `ServLine.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2655` — `ServLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT ServLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2657` — `ServLine.FINDSET;`
- **record_lookup** — IF (NOT ServLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2658-2664` — `REPEAT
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
  - Evidence: `Codeunit6500.txt:2761` — `ServInvLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT ServInvLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2763` — `ServInvLine.FINDSET;`
- **record_lookup** — IF (NOT ServInvLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2764-2770` — `REPEAT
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
  - Evidence: `Codeunit6500.txt:2738` — `ServShptLine.SETRANGE("Document No.",SourceID);`
- **record_lookup** — IF (NOT ServShptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2740` — `ServShptLine.FINDSET;`
- **record_lookup** — IF (NOT ServShptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2741-2747` — `REPEAT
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
  - Evidence: `Codeunit6500.txt:1761-1762` — `WITH PostedWhseReceiptLine DO BEGIN
        RegisteredWhseActivityLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1763-1765` — `RegisteredWhseActivityLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",
          "Whse. Document No.","Serial No.","Lot No.","Action Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1766` — `RegisteredWhseActivityLine.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1767` — `RegisteredWhseActivityLine.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1768` — `RegisteredWhseActivityLine.SETRANGE("Source No.","Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1769` — `RegisteredWhseActivityLine.SETRANGE("Source Line No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1770` — `RegisteredWhseActivityLine.SETRANGE("Whse. Document No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1771` — `RegisteredWhseActivityLine.SETRANGE("Serial No.",WhseItemEntryRelation."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1772` — `RegisteredWhseActivityLine.SETRANGE("Lot No.",WhseItemEntryRelation."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1773` — `RegisteredWhseActivityLine.SETRANGE("Action Type",RegisteredWhseActivityLine."Action Type"::Take);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1774` — `RegisteredWhseActivityLine.CALCSUMS("Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1777` — `EXIT(RegisteredWhseActivityLine."Qty. (Base)");`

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
  - Evidence: `Codeunit6500.txt:1364` — `WarehouseShipmentLine.SETRANGE("No.",SourceID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1365` — `WarehouseShipmentLine.SETRANGE("Line No.",SourceRefNo);`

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
  - Evidence: `Codeunit6500.txt:3380-3382` — `WITH TempItemLedgEntry DO BEGIN
        IF Positive THEN
          EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3384` — `ItemApplnEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3385` — `ItemApplnEntry.SETCURRENTKEY("Outbound Item Entry No.","Item Ledger Entry No.","Cost Application");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3386` — `ItemApplnEntry.SETRANGE("Outbound Item Entry No.","Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3387` — `ItemApplnEntry.SETRANGE("Item Ledger Entry No.","Entry No.");`
- **record_lookup** — IF (ItemApplnEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3389` — `ItemLedgEntry.GET(ItemApplnEntry."Inbound Item Entry No.");`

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
  - Evidence: `Codeunit6500.txt:339` — `ItemJnlLine.TESTFIELD("Order Type",ItemJnlLine."Order Type"::Production);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:340-342` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:343` — `ReservEntry.SETRANGE("Source ID",ItemJnlLine."Order No.");`
- **record_filter** — IF (ItemJnlLine."Prod. Order Comp. Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:345` — `ReservEntry.SETRANGE("Source Ref. No.",ItemJnlLine."Prod. Order Comp. Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:346` — `ReservEntry.SETRANGE("Source Type",DATABASE::"Prod. Order Component");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:347` — `ReservEntry.SETRANGE("Source Subtype",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:348` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:349` — `ReservEntry.SETRANGE("Source Prod. Order Line",ItemJnlLine."Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:350` — `ReservEntry.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:351` — `ReservEntry.SETRANGE("Serial No.",ItemJnlLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:352` — `ReservEntry.SETRANGE("Lot No.",ItemJnlLine."Lot No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:355` — `EXIT(SumUpItemTracking(ReservEntry,TempHandlingSpecification,TRUE,TRUE));`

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
  - Evidence: `Codeunit6500.txt:2572` — `TrackingSpecBuffer.DELETEALL;`
- **error** — CASE (SourceType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2590` — `ERROR(Text009,SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2593` — `TrackingSpecBuffer.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2594` — `EXIT(TrackingSpecBuffer.COUNT);`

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
  - Evidence: `Codeunit6500.txt:2973` — `ValueEntryRelation.SETCURRENTKEY("Source RowId");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2974` — `ValueEntryRelation.SETRANGE("Source RowId",InvoiceRowID);`
- **record_lookup** — IF (ValueEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2977-2978` — `REPEAT
          ValueEntry.GET(ValueEntryRelation."Value Entry No.");`
- **record_lookup** — IF (ValueEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2979` — `ItemLedgEntry.GET(ValueEntry."Item Ledger Entry No.");`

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
  - Evidence: `Codeunit6500.txt:2947` — `ItemEntryRelation.SETCURRENTKEY("Source ID","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2948` — `ItemEntryRelation.SETRANGE("Source Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2949` — `ItemEntryRelation.SETRANGE("Source Subtype",Subtype);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2950` — `ItemEntryRelation.SETRANGE("Source ID",ID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2951` — `ItemEntryRelation.SETRANGE("Source Batch Name",BatchName);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2952` — `ItemEntryRelation.SETRANGE("Source Prod. Order Line",ProdOrderLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2953` — `ItemEntryRelation.SETRANGE("Source Ref. No.",RefNo);`
- **record_lookup** — IF (ItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2956-2957` — `REPEAT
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
  - Evidence: `Codeunit6500.txt:217` — `TempInvoicingSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:218` — `TempInvoicingSpecification.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:222-223` — `TrackingSpecification.SETCURRENTKEY("Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:225` — `TrackingSpecification.SETRANGE("Source Type",SourceSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:226` — `TrackingSpecification.SETRANGE("Source Subtype",SourceSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:227` — `TrackingSpecification.SETRANGE("Source ID",SourceSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:228` — `TrackingSpecification.SETRANGE("Source Batch Name",SourceSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:229` — `TrackingSpecification.SETRANGE("Source Prod. Order Line",SourceSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:230` — `TrackingSpecification.SETRANGE("Source Ref. No.",SourceSpecification."Source Ref. No.");`
- **record_validation** — IF (TrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:232-233` — `REPEAT
          TrackingSpecification.TESTFIELD("Qty. to Handle (Base)",0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:234` — `TrackingSpecification.TESTFIELD("Qty. to Handle",0);`
- **record_write** — IF (NOT TrackingSpecification.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:241` — `TempInvoicingSpecification.INSERT;`
- **error** — IF (SourceSpecification."Qty. to Invoice (Base)" <> 0) THEN → IF (TempInvoicingSpecification.FINDFIRST) THEN → IF ((TotalQtyToInvoiceBase <>
              SourceSpecification."Qty. to Invoice (Base)" - SourceSpecification."Qty. to Handle (Base)") AND
             (TotalQtyToInvoiceBase <> 0) AND
             NOT IsConsume) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:252` — `ERROR(Text001,Text010);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:256` — `TempInvoicingSpecification.SETFILTER("Qty. to Invoice (Base)",'<>0');`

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
  - Evidence: `Codeunit6500.txt:272` — `EXIT(RetrieveSubcontrItemTracking(ItemJnlLine,TempHandlingSpecification));`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:274-276` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:277` — `ReservEntry.SETRANGE("Source ID",ItemJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:278` — `ReservEntry.SETRANGE("Source Ref. No.",ItemJnlLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:279` — `ReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:280` — `ReservEntry.SETRANGE("Source Subtype",ItemJnlLine."Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:281` — `ReservEntry.SETRANGE("Source Batch Name",ItemJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:282` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:283` — `ReservEntry.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_filter** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:286` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Prospect);`
- **record_write** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN → IF (NOT ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:288` — `ReservEntry.DELETEALL;`
- **exit** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:289` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:291` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit6500.txt:300` — `EXIT(FALSE);`
- **exit** — IF (ItemJnlLine."Operation No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:303` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:305` — `ItemJnlLine.TESTFIELD("Routing No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:306` — `ItemJnlLine.TESTFIELD("Order Type",ItemJnlLine."Order Type"::Production);`
- **exit** — IF (NOT ProdOrderRtngLine.GET(
           ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",
           ItemJnlLine."Routing Reference No.",ItemJnlLine."Routing No.",ItemJnlLine."Operation No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:311` — `EXIT(FALSE);`
- **exit** — IF (NOT (ProdOrderRtngLine."Next Operation No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:313` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:315-317` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:318` — `ReservEntry.SETRANGE("Source ID",ItemJnlLine."Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:319` — `ReservEntry.SETRANGE("Source Ref. No.",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:320` — `ReservEntry.SETRANGE("Source Type",DATABASE::"Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:321` — `ReservEntry.SETRANGE("Source Subtype",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:322` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:323` — `ReservEntry.SETRANGE("Source Prod. Order Line",ItemJnlLine."Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:324` — `ReservEntry.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_filter** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:327` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Prospect);`
- **record_write** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN → IF (NOT ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:329` — `ReservEntry.DELETEALL;`
- **exit** — IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:330` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:332` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit6500.txt:1877` — `TempTrackingSpecification.INSERT;`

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
  - Evidence: `Codeunit6500.txt:1286` — `TempPostedWhseRcptlLine.DELETEALL;`
- **record_write** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1291` — `TempPostedWhseRcptlLine.INSERT;`
- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1292` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1295` — `WhseItemTrackingLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1296-1298` — `WhseItemTrackingLine.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype","Source Batch Name",
        "Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1299` — `WhseItemTrackingLine.SETRANGE("Source Type",DATABASE::"Whse. Internal Put-away Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1300` — `WhseItemTrackingLine.SETRANGE("Source ID",PostedWhseRcptLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1301` — `WhseItemTrackingLine.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1302` — `WhseItemTrackingLine.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1303` — `WhseItemTrackingLine.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1304` — `WhseItemTrackingLine.SETRANGE("Source Ref. No.",PostedWhseRcptLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1305` — `WhseItemTrackingLine.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1318` — `TempPostedWhseRcptlLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1322` — `TempPostedWhseRcptlLine.INSERT;`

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
  - Evidence: `Codeunit6500.txt:1196` — `TempPostedWhseRcptlLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1197` — `TempPostedWhseRcptlLine.DELETEALL;`
- **record_write** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1202` — `TempPostedWhseRcptlLine.INSERT;`
- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1203` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1206` — `WhseItemEntryRelation.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1207-1208` — `WhseItemEntryRelation.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1209` — `WhseItemEntryRelation.SETRANGE("Source ID",PostedWhseRcptLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1210` — `WhseItemEntryRelation.SETRANGE("Source Type",DATABASE::"Posted Whse. Receipt Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1211` — `WhseItemEntryRelation.SETRANGE("Source Subtype",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1212` — `WhseItemEntryRelation.SETRANGE("Source Ref. No.",PostedWhseRcptLine."Line No.");`
- **record_lookup** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1214-1215` — `REPEAT
          ItemLedgEntry.GET(WhseItemEntryRelation."Item Entry No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1216` — `TempPostedWhseRcptlLine.SETRANGE("Serial No.",ItemLedgEntry."Serial No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1217` — `TempPostedWhseRcptlLine.SETRANGE("Lot No.",ItemLedgEntry."Lot No.");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1218` — `TempPostedWhseRcptlLine.SETRANGE("Warranty Date",ItemLedgEntry."Warranty Date");`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1219` — `TempPostedWhseRcptlLine.SETRANGE("Expiration Date",ItemLedgEntry."Expiration Date");`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (TempPostedWhseRcptlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1224` — `TempPostedWhseRcptlLine.MODIFY;`
- **record_filter** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (TempPostedWhseRcptlLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1230` — `TempPostedWhseRcptlLine.RESET;`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN → IF (TempPostedWhseRcptlLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1240` — `TempPostedWhseRcptlLine.INSERT;`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1271` — `TempPostedWhseRcptlLine.MODIFY;`
- **record_write** — IF (WhseItemEntryRelation.FINDSET) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1275` — `TempPostedWhseRcptlLine.INSERT;`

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
  - Evidence: `Codeunit6500.txt:1093` — `TempWhseJnlLine2.DELETEALL;`
- **record_write** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1098` — `TempWhseJnlLine2.INSERT;`
- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1099` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1177` — `TempWhseJnlLine2.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1181` — `TempWhseJnlLine2.INSERT;`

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
  - Evidence: `Codeunit6500.txt:3599` — `Item.GET(ItemNo);`
- **exit** — IF (Item."Item Tracking Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3601` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3602` — `ItemTrackingCode.GET(Item."Item Tracking Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3603` — `EXIT(ItemTrackingCode."Strict Expiration Posting");`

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
  - Evidence: `Codeunit6500.txt:2522` — `TempTrackingSpecification.SETRANGE("New Lot No.",TempTrackingSpecification."New Lot No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2528` — `EXIT(SumLot);`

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
  - Evidence: `Codeunit6500.txt:365` — `TempHandlingSpecification.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:366` — `TempHandlingSpecification.DELETEALL;`
- **record_filter** — IF (SumPerLotSN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:368` — `TempHandlingSpecification.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:371-374` — `REPEAT
          IF (ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '') THEN BEGIN
            IF SumPerLine THEN
              TempHandlingSpecification.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — IF (SumPerLotSN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:376` — `TempHandlingSpecification.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — IF (SumPerLotSN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:377` — `TempHandlingSpecification.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_filter** — IF (SumPerLotSN) THEN → IF (ReservEntry."New Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:379` — `TempHandlingSpecification.SETRANGE("New Serial No.",ReservEntry."New Serial No." );`
- **record_filter** — IF (SumPerLotSN) THEN → IF (ReservEntry."New Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:381` — `TempHandlingSpecification.SETRANGE("New Lot No.",ReservEntry."New Lot No.");`
- **record_write** — IF (TempHandlingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:397` — `TempHandlingSpecification.MODIFY;`
- **record_write** — IF (TempHandlingSpecification.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:417` — `TempHandlingSpecification.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:422` — `TempHandlingSpecification.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:423` — `EXIT(TempHandlingSpecification.FINDFIRST);`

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
  - Evidence: `Codeunit6500.txt:436` — `TempReservationEntry.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:440` — `EXIT(SumUpItemTracking(TempReservationEntry,TrackingSpecification,SumPerLine,SumPerLotSN));`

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
  - Evidence: `Codeunit6500.txt:1932` — `EXIT;`
- **message** — IF (ReservEntry2.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1935` — `MESSAGE(Text006);`
- **exit** — IF (ReservEntry2.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1936` — `EXIT;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1970` — `TempTrkgSpec1.RESET;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1971` — `TempTrkgSpec2.RESET;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1972` — `TempTrkgSpec1.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1973` — `TempTrkgSpec2.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1975-1976` — `REPEAT
            TempTrkgSpec2.SETRANGE("Lot No.",TempTrkgSpec1."Lot No.");`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1977` — `TempTrkgSpec2.SETRANGE("Serial No.",TempTrkgSpec1."Serial No.");`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN → IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1981-1982` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",
                  (TempTrkgSpec1."Quantity (Base)" * SignFactor1 - TempTrkgSpec2."Quantity (Base)" * SignFactor2));`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN → IF (TempTrkgSpec2."Quantity (Base)" * SignFactor2 <> TempTrkgSpec1."Quantity (Base)" * SignFactor1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1984` — `TempTrkgSpec3.INSERT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1986` — `TempTrkgSpec2.DELETE;`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1989` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",TempTrkgSpec1."Quantity (Base)" * SignFactor1);`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (TempTrkgSpec2.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1991` — `TempTrkgSpec3.INSERT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1994` — `TempTrkgSpec1.DELETE;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1997` — `TempTrkgSpec2.RESET;`
- **record_validation** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2002` — `TempTrkgSpec3.VALIDATE("Quantity (Base)",-TempTrkgSpec2."Quantity (Base)" * SignFactor2);`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2004` — `TempTrkgSpec3.INSERT;`
- **record_filter** — IF (ReservEntry2.ISEMPTY) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2008` — `TempTrkgSpec3.RESET;`
- **message** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2013` — `MESSAGE(Text006);`
- **exit** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (DialogText <> '') THEN → IF (NOT CONFIRM(DialogText)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2014` — `EXIT;`
- **record_write** — IF (ReservEntry2.ISEMPTY) ELSE → IF (NOT TempTrkgSpec3.ISEMPTY) THEN → IF (TempTrkgSpec3."Source Type" = DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2018` — `TempTrkgSpec3.MODIFYALL("Location Code",ReservEntry2."Location Code");`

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
  - Evidence: `Codeunit6500.txt:3447` — `FromReservEntry.SETRANGE("Source Subtype",0);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3451` — `TempReservEntry.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3454-3455` — `TempReservEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Item Tracking","Reservation Status","Lot No.","Serial No.");`
- **record_filter** — IF (TempReservEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3457-3458` — `REPEAT
          FromReservEntry.SETRANGE("Lot No.",TempReservEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3459` — `FromReservEntry.SETRANGE("Serial No.",TempReservEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3472` — `TempReservEntry.SETRANGE("Lot No.",TempReservEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3473` — `TempReservEntry.SETRANGE("Serial No.",TempReservEntry."Serial No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3479` — `TempReservEntry.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3481` — `TempReservEntry.SETRANGE("Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3482` — `TempReservEntry.SETRANGE("Serial No.");`
- **record_write** — IF (QtyToHandleBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3494` — `ToReservEntry.MODIFY;`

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
  - Evidence: `Codeunit6500.txt:3263` — `ATOSalesLine.GET("Source Subtype","Source No.","Source Line No.");`
- **record_write** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3294` — `TempReservEntry.INSERT;`
- **exit** — IF (TempReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3299` — `EXIT;`
- **record_filter** — IF (IsTransferReceipt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3310` — `ReservEntry.SETRANGE("Source Ref. No.");`
- **record_filter** — IF (ReservEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3313-3314` — `REPEAT
          TempTrackingSpec.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3315` — `TempTrackingSpec.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_validation** — IF (TempTrackingSpec.FINDFIRST) THEN → IF (ABS(TempTrackingSpec."Qty. to Handle (Base)") > ABS(ReservEntry."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3318` — `ReservEntry.VALIDATE("Qty. to Handle (Base)",ReservEntry."Quantity (Base)")`
- **record_validation** — IF (TempTrackingSpec.FINDFIRST) THEN → IF (ABS(TempTrackingSpec."Qty. to Handle (Base)") > ABS(ReservEntry."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3320` — `ReservEntry.VALIDATE("Qty. to Handle (Base)",TempTrackingSpec."Qty. to Handle (Base)");`
- **record_validation** — IF (TempTrackingSpec.FINDFIRST) THEN → IF (ABS(TempTrackingSpec."Qty. to Invoice (Base)") > ABS(ReservEntry."Quantity (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3323` — `ReservEntry.VALIDATE("Qty. to Invoice (Base)",ReservEntry."Quantity (Base)")`
- **record_validation** — IF (TempTrackingSpec.FINDFIRST) THEN → IF (ABS(TempTrackingSpec."Qty. to Invoice (Base)") > ABS(ReservEntry."Quantity (Base)")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3325` — `ReservEntry.VALIDATE("Qty. to Invoice (Base)",TempTrackingSpec."Qty. to Invoice (Base)");`
- **record_write** — IF (TempTrackingSpec.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3329` — `TempTrackingSpec.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3346` — `ReservEntry.MODIFY;`
- **record_validation** — IF (IsTransferReceipt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3349` — `ReservEntry.VALIDATE("Qty. to Handle (Base)",0);`
- **record_validation** — IF (IsTransferReceipt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3350` — `ReservEntry.VALIDATE("Qty. to Invoice (Base)",0);`
- **record_write** — IF (IsTransferReceipt) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3351` — `ReservEntry.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3356` — `TempTrackingSpec.RESET;`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3357` — `TempTrackingSpec.CALCSUMS("Qty. to Handle (Base)","Qty. to Invoice (Base)");`
- **error** — IF ((TempTrackingSpec."Qty. to Handle (Base)" <> 0) OR (TempTrackingSpec."Qty. to Invoice (Base)" <> 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3359` — `ERROR(Text002);`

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
  - Evidence: `Codeunit6500.txt:2069-2071` — `RegisteredWhseActLine.SETCURRENTKEY(
                  "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",
                  "Whse. Document No.","Serial No.","Lot No.","Action Type");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2072` — `RegisteredWhseActLine.SETRANGE("Activity Type",RegisteredWhseActLine."Activity Type"::Pick);`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2073` — `RegisteredWhseActLine.SETRANGE("Source No.",TempTrackingSpecification."Source ID");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2074` — `RegisteredWhseActLine.SETRANGE("Source Line No.",TempTrackingSpecification."Source Ref. No.");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2075` — `RegisteredWhseActLine.SETRANGE("Source Type",TempTrackingSpecification."Source Type");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2076` — `RegisteredWhseActLine.SETRANGE("Source Subtype",TempTrackingSpecification."Source Subtype");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2077` — `RegisteredWhseActLine.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2078` — `RegisteredWhseActLine.SETRANGE("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_filter** — IF (RegPickNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2079` — `RegisteredWhseActLine.SETFILTER("No.",'<> %1',RegPickNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2094-2096` — `ReservEntry.SETCURRENTKEY(
                "Source ID","Source Ref. No.","Source Type","Source Subtype",
                "Source Batch Name","Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2098` — `ReservEntry.SETRANGE("Source ID",TempTrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2099` — `ReservEntry.SETRANGE("Source Ref. No.",TempTrackingSpecification."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2100` — `ReservEntry.SETRANGE("Source Type",TempTrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2101` — `ReservEntry.SETRANGE("Source Subtype",TempTrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2102` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2103` — `ReservEntry.SETRANGE("Source Prod. Order Line",TempTrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2104` — `ReservEntry.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2105` — `ReservEntry.SETRANGE("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2112` — `ReservEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2132` — `ReservEntry.MODIFY;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2135` — `TempTrackingSpecification.DELETE;`
- **record_filter** — IF (TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2140-2141` — `REPEAT
          TempTrackingSpecification.SETRANGE("Source ID",TempTrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2142` — `TempTrackingSpecification.SETRANGE("Source Type",TempTrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2143` — `TempTrackingSpecification.SETRANGE("Source Subtype",TempTrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2144` — `TempTrackingSpecification.SETRANGE("Source Prod. Order Line",TempTrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2145` — `TempTrackingSpecification.SETRANGE("Source Ref. No.",TempTrackingSpecification."Source Ref. No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2147` — `TempTrackingSpecification.CALCSUMS("Qty. to Handle (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2158` — `TempTrackingSpecification.SETRANGE("Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2159` — `TempTrackingSpecification.SETRANGE("Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2160` — `TempTrackingSpecification.SETRANGE("Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2161` — `TempTrackingSpecification.SETRANGE("Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2162` — `TempTrackingSpecification.SETRANGE("Source Ref. No.");`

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
  - Evidence: `Codeunit6500.txt:1001` — `EXIT(-1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1003` — `EXIT(1);`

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
  - Evidence: `Codeunit6500.txt:1013` — `EXIT(TableSignFactor(TableNo));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1015` — `EXIT(1);`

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
  - Evidence: `Codeunit6500.txt:2534` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2535` — `TempTrackingSpecification.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2536` — `TempTrackingSpecification.SETFILTER("Expiration Date",'<>%1',TempTrackingSpecification."Expiration Date");`
- **error** — IF (NOT TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2538` — `ERROR(Text007,TempTrackingSpecification."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2539` — `TempTrackingSpecification.SETRANGE("Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2540` — `TempTrackingSpecification.SETRANGE("Expiration Date");`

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
  - Evidence: `Codeunit6500.txt:2546` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2547` — `TempTrackingSpecification.SETRANGE("New Lot No.",TempTrackingSpecification."New Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2548` — `TempTrackingSpecification.SETFILTER("New Expiration Date",'<>%1',TempTrackingSpecification."New Expiration Date");`
- **error** — IF (NOT TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2550` — `ERROR(Text007,TempTrackingSpecification."New Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2551` — `TempTrackingSpecification.SETRANGE("New Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2552` — `TempTrackingSpecification.SETRANGE("New Expiration Date");`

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
  - Evidence: `Codeunit6500.txt:1670-1671` — `REPEAT
          WhseItemTrkgLine.SETCURRENTKEY("Serial No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1672` — `WhseItemTrkgLine.SETRANGE("Serial No.",TempWhseItemTrkgLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1673` — `WhseItemTrkgLine.SETRANGE("Lot No.",TempWhseItemTrkgLine."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1674` — `WhseItemTrkgLine.SETRANGE("Source Type",TempWhseItemTrkgLine."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1675` — `WhseItemTrkgLine.SETRANGE("Source Subtype",TempWhseItemTrkgLine."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1676` — `WhseItemTrkgLine.SETRANGE("Source ID",TempWhseItemTrkgLine."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1677` — `WhseItemTrkgLine.SETRANGE("Source Batch Name",TempWhseItemTrkgLine."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1678` — `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line",TempWhseItemTrkgLine."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1679` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.",TempWhseItemTrkgLine."Source Ref. No.");`
- **record_write** — IF (WhseItemTrkgLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:1683` — `WhseItemTrkgLine.MODIFY;`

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
  - Evidence: `Codeunit6500.txt:3366` — `EXIT(1);`
- **exit** — IF (WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3367` — `EXIT(-1);`
- **exit** — IF (WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Put-away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3370` — `EXIT(1);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3372` — `ERROR(Text011,WhseActivityLine.FIELDCAPTION("Activity Type"),WhseActivityLine."Activity Type");`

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
  - Evidence: `Codeunit6500.txt:2418` — `EXIT;`
- **exit** — IF (ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2433` — `EXIT;`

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
  - Evidence: `Codeunit6500.txt:2455` — `EXIT;`
- **exit** — IF (ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:2470` — `EXIT;`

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
  - Evidence: `Codeunit6500.txt:3630` — `EXIT(NOT ISEMPTY);`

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
  - Evidence: `Codeunit6520.txt:815` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6520.txt:817` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit6620.txt:4130` — `PurchLine.VALIDATE("Direct Unit Cost",DirectUnitCost);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4131` — `PurchLine.VALIDATE("Line Discount Amount",LineDiscAmt);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4132` — `PurchLine.VALIDATE("Inv. Discount Amount",InvDiscAmt);`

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
  - Evidence: `Codeunit6620.txt:4090` — `SalesLine.VALIDATE("Unit Price",UnitPrice);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4091` — `SalesLine.VALIDATE("Line Discount Amount",LineDiscAmt);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6620.txt:4092` — `SalesLine.VALIDATE("Inv. Discount Amount",InvDiscAmt);`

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
  - Evidence: `Codeunit99000830.txt:428` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:430` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:433` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" → IF (ReservEntry."Source Subtype" = 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:435` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:438` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" → IF (ReservEntry."Source Subtype" IN [3,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:440` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:443` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:446` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" → IF ((ReservEntry."Source Subtype" = 4) AND Inbound) ELSE → IF (ReservEntry."Source Subtype" IN [1,3,4,5]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:448` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:450` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Item Ledger Entry" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:452` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:454` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:456` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:458` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:460` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:462` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:465` — `EXIT(-1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:467` — `EXIT(1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:470` — `EXIT(1)`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" → IF (ReservEntry."Source Subtype" IN [3]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:472` — `EXIT(-1);`
- **exit** — CASE (ReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:474` — `EXIT(-1);`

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
  - Evidence: `Codeunit99000831.txt:837` — `ReservEntry.DELETE;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:840` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:845` — `SurplusEntry.TESTFIELD("Entry No.",0);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:846` — `TempReservEntry.TESTFIELD("Item No.",Item."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:851` — `TempReservEntry.DELETE;`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:854` — `ReservEntry.DELETE`
- **record_validation** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:856` — `ReservEntry.VALIDATE("Quantity (Base)");`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (ReservEntry."Quantity (Base)" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:857` — `ReservEntry.MODIFY;`
- **record_write** — IF (SurplusEntry."Entry No." <> 0) THEN → IF (NOT TempReservEntry.INSERT) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:861` — `TempReservEntry.MODIFY;`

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
  - Evidence: `Codeunit99000845.txt:1870` — `CalcReservEntry4.RESET;`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1874` — `CalcReservEntry4.SETRANGE("Reservation Status",CalcReservEntry4."Reservation Status"::Reservation);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1876` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1879` — `CalcReservEntry4.SETFILTER("Reservation Status",'<>%1',CalcReservEntry4."Reservation Status"::Reservation);`
- **record_filter** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1880` — `CalcReservEntry4.SETFILTER("Item Tracking",'<>%1',CalcReservEntry4."Item Tracking"::None);`
- **record_calculation** — IF (DeleteAll) THEN → IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND
            (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR
           (CalcReservEntry."Source Type" = DATABASE::"Planning Component")) THEN → IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) THEN → IF (CalcReservEntry4.FINDFIRST) THEN → IF (NOT CalcReservEntry4.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1882` — `CalcReservEntry4.CALCSUMS("Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2790-2793` — `WITH ReservEntry DO
        CASE "Source Type" OF
          DATABASE::"Item Ledger Entry":
            EXIT(GetSourceItemLedgEntryValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2794-2795` — `DATABASE::"Sales Line":
            EXIT(GetSourceSalesLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2796-2797` — `DATABASE::"Requisition Line":
            EXIT(GetSourceReqLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2798-2799` — `DATABASE::"Purchase Line":
            EXIT(GetSourcePurchLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2800-2801` — `DATABASE::"Item Journal Line":
            EXIT(GetSourceItemJnlLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2802-2803` — `DATABASE::"Job Journal Line":
            EXIT(GetSourceJobJnlLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2804-2805` — `DATABASE::"Prod. Order Line":
            EXIT(GetSourceProdOrderLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2806-2807` — `DATABASE::"Prod. Order Component":
            EXIT(GetSourceProdOrderCompValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2808-2809` — `DATABASE::"Assembly Header":
            EXIT(GetSourceAsmHeaderValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2810-2811` — `DATABASE::"Assembly Line":
            EXIT(GetSourceAsmLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2812-2813` — `DATABASE::"Planning Component":
            EXIT(GetSourcePlanningCompValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2814-2815` — `DATABASE::"Transfer Line":
            EXIT(GetSourceTransLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2816-2817` — `DATABASE::"Service Line":
            EXIT(GetSourceServLineValue(ReservEntry,SetAsCurrent,ReturnOption));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2818-2819` — `DATABASE::"Job Planning Line":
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
  - Evidence: `Codeunit99000845.txt:2499-2502` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2503` — `ReservEntry.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2504` — `ReservEntry.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2505` — `ReservEntry.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2506` — `ReservEntry.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2507` — `ReservEntry.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2508` — `ReservEntry.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`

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
  - Evidence: `Codeunit99000845.txt:194` — `TempTrackingSpecification.DELETEALL;`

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
  - Evidence: `Codeunit99000845.txt:125` — `TempTrackingSpecification.DELETEALL;`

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
  - Evidence: `Page6510.txt:2017` — `SourceSpecification.TESTFIELD("Source Type");`
- **record_filter** — IF (NOT CalledFromSynchWhseItemTrkg) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2019` — `TempSpecification.RESET;`
- **exit** — IF (NOT TempSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2021` — `EXIT;`
- **error** — IF (UpdateUndefinedQty) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2073-2074` — `ERROR(Text014,TotalItemTrackingLine."Quantity (Base)",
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
  - Evidence: `Table111.txt:629` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table111.txt:630` — `EXIT(PostedAsmHeader.GET(PostedAssembleToOrderLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table111.txt:630` — `EXIT(PostedAsmHeader.GET(PostedAssembleToOrderLink."Assembly Document No."));`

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
  - Evidence: `Table14.txt:496` — `EXIT(Location."Require Pick");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:497` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:498` — `EXIT(WhseSetup."Require Pick");`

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
  - Evidence: `Table14.txt:512` — `EXIT(Location."Require Put-away");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:513` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:514` — `EXIT(WhseSetup."Require Put-away");`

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
  - Evidence: `Table37.txt:4902` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`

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
  - Evidence: `Table37.txt:4604` — `EXIT(SignedXX("Quantity (Base)") < 0);`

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
  - Evidence: `Table39.txt:3368` — `EXIT(Value);`
- **exit** — CASE ("Document Type") = "Document Type"::"Return Order",
        "Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table39.txt:3371` — `EXIT(-Value);`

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
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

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
  - Evidence: `Codeunit6620.txt:4100` — `EXIT;`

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
  - Evidence: `Codeunit6620.txt:4060` — `EXIT;`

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
  - Evidence: `Codeunit99000778.txt:875` — `EXIT(FALSE);`
- **exit** — IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) ELSE → IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) THEN → IF (NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),
                 FromReservEntry.GETFILTER("Source Batch Name"),FilterReqLine."Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000778.txt:899` — `EXIT(FALSE);`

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
  - Evidence: `Codeunit99000831.txt:884` — `Item.GET(ItemNo);`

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
  - Evidence: `Codeunit99000845.txt:2591` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (CalcReservEntry."Item No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2593` — `EXIT;`
- **exit** — IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2597` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]) THEN → IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2601` — `EXIT;`
- **exit** — IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) THEN → IF (CalcReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2606` — `EXIT;`
- **exit** — IF (QtyToTrack = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2614` — `EXIT;`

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
  - Evidence: `Codeunit99000845.txt:1913` — `ReservEntry.SETRANGE("Reservation Status");`
- **exit** — IF (ReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1915` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1921` — `ReservEntry.TESTFIELD("Source Type");`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1938` — `ReservEntry.SETRANGE("Serial No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::None (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1939` — `ReservEntry.SETRANGE("Lot No.",'');`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1948` — `ReservEntry.SETRANGE("Serial No.",CurrentSerialNo);`
- **record_filter** — IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") THEN → CASE (ItemTrackingHandling) = ItemTrackingHandling::Match → IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1949` — `ReservEntry.SETRANGE("Lot No.",CurrentLotNo);`
- **exit** — IF (SignFactor * QtyTracked * DownToQuantity < 0) ELSE → IF (ABS(QtyTracked) < ABS(DownToQuantity)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1960` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1964-1965` — `FOR Status := Status::Prospect DOWNTO Status::Reservation DO BEGIN
        ReservEntry.SETRANGE("Reservation Status",Status);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) THEN → CASE (Status) = Status::Prospect (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1969-1971` — `REPEAT
                IF (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll THEN BEGIN
                  ReservEntry.DELETE;`
- **record_validation** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1975` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF (ReservEntry.FINDSET AND (QtyToRelease <> 0)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1976` — `ReservEntry.MODIFY;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1981-1984` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1981-1984` — `Status::Surplus:
              REPEAT
                IF CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive) THEN // Find related entry
                  ERROR(Text007);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) THEN → IF (NOT DeleteAll AND
                     ((CalcReservEntry4."Lot No." <> '') OR (CalcReservEntry4."Serial No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1993` — `CalcReservEntry4.INSERT;`
- **record_validation** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1997` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1998` — `ReservEntry.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2004-2008` — `Status::Tracking,Status::Reservation:
              FOR Release := Release::"Non-Inventory" TO Release::Inventory DO BEGIN
                // Release non-inventory reservations in first cycle
                REPEAT
                  CalcReservEntry4.GET(ReservEntry."Entry No.",NOT ReservEntry.Positive);`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2015` — `ReservEntry.VALIDATE("Quantity (Base)",ReservEntry."Quantity (Base)" - QtyToRelease);`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2016` — `ReservEntry.MODIFY;`
- **record_validation** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE → IF (NOT QuantityIsValidated) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2043` — `CalcReservEntry4.VALIDATE("Quantity (Base)",-ReservEntry."Quantity (Base)");`
- **record_write** — IF ((Release = Release::Inventory) = (CalcReservEntry4."Source Type" = DATABASE::"Item Ledger Entry")) THEN → IF ((ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2045` — `CalcReservEntry4.MODIFY;`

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
  - Evidence: `Codeunit99000845.txt:3044` — `Item.GET(ReservEntry."Item No.");`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN → IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3046` — `ItemTrackingCode.GET(Item."Item Tracking Code")`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3051` — `MfgSetup.GET;`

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
  - Evidence: `Codeunit99000845.txt:2951` — `AssemblyHeader.GET(ReservEntry."Source Subtype",ReservEntry."Source ID");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2956` — `EXIT(AssemblyHeader."Remaining Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2958` — `EXIT(AssemblyHeader."Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2966` — `AssemblyLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2971` — `EXIT(AssemblyLine."Remaining Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2973` — `EXIT(AssemblyLine."Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2887` — `ItemJnlLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2892` — `EXIT(ItemJnlLine."Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2894` — `EXIT(ItemJnlLine."Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2827` — `ItemLedgEntry.GET(ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2832` — `EXIT(ItemLedgEntry."Remaining Quantity");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2834` — `EXIT(ItemLedgEntry.Quantity);`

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
  - Evidence: `Codeunit99000845.txt:2902` — `JobJnlLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2907` — `EXIT(JobJnlLine."Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2909` — `EXIT(JobJnlLine."Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:3028` — `JobPlanningLine.SETCURRENTKEY("Job Contract Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3029` — `JobPlanningLine.SETRANGE("Job Contract Entry No.",ReservEntry."Source Ref. No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3030` — `JobPlanningLine.FINDFIRST;`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3035` — `EXIT(JobPlanningLine."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3037` — `EXIT(JobPlanningLine."Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2981-2983` — `PlanningComponent.GET(
        ReservEntry."Source ID",ReservEntry."Source Batch Name",
        ReservEntry."Source Prod. Order Line",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2988` — `EXIT(PlanningComponent."Net Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2990` — `EXIT(PlanningComponent."Expected Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2932-2936` — `ProdOrderComp.GET(
        ReservEntry."Source Subtype",
        ReservEntry."Source ID",
        ReservEntry."Source Prod. Order Line",
        ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2941` — `EXIT(ProdOrderComp."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2943` — `EXIT(ProdOrderComp."Expected Qty. (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2917` — `ProdOrderLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Prod. Order Line");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2922` — `EXIT(ProdOrderLine."Remaining Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2924` — `EXIT(ProdOrderLine."Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2872` — `PurchLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2877` — `EXIT(PurchLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2879` — `EXIT(PurchLine."Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2857` — `ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2862` — `EXIT(ReqLine."Net Quantity (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2864` — `EXIT(ReqLine."Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2842` — `SalesLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2847` — `EXIT(SalesLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2849` — `EXIT(SalesLine."Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:3013` — `ServLine.GET(ReservEntry."Source Subtype",ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3018` — `EXIT(ServLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3020` — `EXIT(ServLine."Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2998` — `TransLine.GET(ReservEntry."Source ID",ReservEntry."Source Ref. No.");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Net Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3003` — `EXIT(TransLine."Outstanding Qty. (Base)");`
- **exit** — CASE (ReturnOption) = ReturnOption::"Gross Qty. (Base)" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3005` — `EXIT(TransLine."Quantity (Base)");`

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
  - Evidence: `Codeunit99000845.txt:2641` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2644-2646` — `SurplusEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Reservation Status",
        "Shipment Date","Expected Receipt Date","Serial No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2647` — `SurplusEntry.SETRANGE("Item No.",ReservEntry."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2648` — `SurplusEntry.SETRANGE("Variant Code",ReservEntry."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2649` — `SurplusEntry.SETRANGE("Location Code",ReservEntry."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2650` — `SurplusEntry.SETRANGE("Reservation Status",SurplusEntry."Reservation Status"::Surplus);`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2655` — `SurplusEntry.SETFILTER("Expected Receipt Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2656` — `SurplusEntry.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2661` — `SurplusEntry.SETFILTER("Shipment Date",GetAvailabilityFilter2(AvailabilityDate,SearchForSupply));`
- **record_filter** — IF (SearchForSupply) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2662` — `SurplusEntry.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2665` — `SurplusEntry.SETFILTER("Lot No.",GetFieldFilter);`
- **record_filter** — IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2667` — `SurplusEntry.SETFILTER("Serial No.",GetFieldFilter);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2677` — `SurplusEntry.DELETE;`
- **record_validation** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2681` — `SurplusEntry.VALIDATE("Quantity (Base)",SurplusEntry."Quantity (Base)" + QtyToTrack);`
- **record_write** — IF (ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2682` — `SurplusEntry.MODIFY;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2690` — `EXIT(QtyToTrack);`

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
  - Evidence: `Codeunit99000845.txt:2785` — `EXIT(GetSourceRecordValue(ReservEntry,SetAsCurrent,0));`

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
  - Evidence: `Page6510.txt:1113` — `ERROR(Text002,Text003)`
- **error** — IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) THEN → IF (SourceQuantityArray[1] < 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1115` — `ERROR(Text002,Text004);`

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
  - Evidence: `Page6510.txt:1226` — `EXIT(LastEntryNo);`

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
  - Evidence: `Page6510.txt:775` — `TempTrackingSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:776` — `TempItemTrackLineInsert.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:777` — `TempItemTrackLineModify.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:778` — `TempItemTrackLineDelete.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:780` — `TempReservEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:833-835` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:837` — `ReservEntry.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:838` — `ReservEntry.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:839` — `ReservEntry.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:840` — `ReservEntry.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:841` — `ReservEntry.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:842` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:849` — `ReservEntry.SETRANGE("Source Subtype",0);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:851` — `ReservEntry.SETRANGE("Source Subtype",1);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:852` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Ref. No.");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:853` — `ReservEntry.SETRANGE("Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:862-864` — `TrackingSpecification.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:866` — `TrackingSpecification.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:867` — `TrackingSpecification.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:868` — `TrackingSpecification.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:869` — `TrackingSpecification.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:870` — `TrackingSpecification.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:871` — `TrackingSpecification.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:876` — `TempTrackingSpecification.INSERT;`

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
  - Evidence: `Page6510.txt:2084` — `EXIT(FALSE);`
- **exit** — IF (SecondSourceRowID = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2086` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2089` — `EXIT(TRUE);`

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
  - Evidence: `Page6510.txt:1137` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1138` — `EXIT(ABS(SourceQuantityArray[1]) >= ABS(TotalItemTrackingLine."Quantity (Base)"));`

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
  - Evidence: `Page6510.txt:1253` — `NoOfLines := TempItemTrackLineInsert.COUNT + TempItemTrackLineModify.COUNT + TempItemTrackLineDelete.COUNT;`
- **record_write** — IF (CurrentFormIsOpen) THEN → IF (TempItemTrackLineDelete.FIND('-')) THEN → IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1261` — `TempItemTrackLineModify.DELETE;`
- **record_write** — IF (CurrentFormIsOpen) THEN → IF (TempItemTrackLineDelete.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1263` — `TempItemTrackLineDelete.DELETEALL;`
- **record_lookup** — IF (CurrentFormIsOpen) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1266-1271` — `FOR ModifyLoop := 1 TO 2 DO BEGIN
          IF TempItemTrackLineModify.FIND('-') THEN
            REPEAT
              IF xTempItemTrackingLine.GET(TempItemTrackLineModify."Entry No.") THEN BEGIN
                // Process decreases before increases
                Decrease := (xTempItemTrackingLine."Quantity (Base)" > TempItemTrackLineModify."Quantity (Base)");`
- **record_write** — IF (CurrentFormIsOpen) THEN → IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1292` — `TempItemTrackLineModify.DELETE;`
- **record_write** — IF (CurrentFormIsOpen) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1296` — `TempItemTrackLineModify.DELETE;`
- **error** — IF (TempItemTrackLineInsert.FIND('-')) THEN → IF (NOT ChangeAlreadyNonSpecificReservations(TempItemTrackLineInsert,TempItemTrackLineInsert."Quantity (Base)")) THEN → IF (NOT RegisterChange(TempItemTrackLineInsert,TempItemTrackLineInsert,ChangeType::Insert,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1312` — `ERROR(Text005);`
- **record_write** — IF (TempItemTrackLineInsert.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1319` — `TempItemTrackLineInsert.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1336` — `xTempItemTrackingLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1338` — `xTempItemTrackingLine.SETCURRENTKEY("Entry No.");`
- **record_write** — IF (FIND('-')) THEN → IF (RegisterChange(xTempItemTrackingLine,Rec,ChangeType::Modify,FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1348` — `xTempItemTrackingLine.MODIFY;`
- **record_write** — IF (FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1354` — `xTempItemTrackingLine.DELETE;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1364` — `xTempItemTrackingLine.INSERT;`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1366` — `ERROR(Text005);`
- **commit** — IF (NOT BlockCommit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1376` — `COMMIT;`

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
  - Evidence: `Table14.txt:504` — `EXIT(Location."Require Receive");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:505` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:506` — `EXIT(WhseSetup."Require Receive");`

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
  - Evidence: `Table14.txt:488` — `EXIT(Location."Require Shipment");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:489` — `WhseSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:490` — `EXIT(WhseSetup."Require Shipment");`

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
  - Evidence: `Table37.txt:3426` — `EXIT(-Value);`
- **exit** — CASE ("Document Type") = "Document Type"::"Return Order",
        "Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3429` — `EXIT(Value);`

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
  - Evidence: `Table914.txt:59` — `EXIT(FINDFIRST);`

---

## 4. Condition-to-data lineage

### Codeunit 6500.AddTempRecordToSet

IF condition: SignFactor <> 1
- Source: Codeunit6500.txt:962
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.FINDFIRST
- Source: Codeunit6500.txt:974
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SignFactor <> 1) = True
    - Unresolved incoming values: TempItemLedgEntry.FINDFIRST
  - Incoming path 2: IF (SignFactor <> 1) = False
    - Unresolved incoming values: TempItemLedgEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.AdjustQuantityRounding

IF condition: FloatingFactor < 1
- Source: Codeunit6500.txt:1889
- Assignment provenance: path_specific; symbolic only, not evaluated
    - FloatingFactor := QtyToBeHandledBase / NonDistrQuantityBase (source line 1887)
      - Upstream QtyToBeHandledBase has no tracked assignment on this path
      - Upstream NonDistrQuantityBase has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CalcWhseItemTrkgLine

CASE condition: WhseItemTrkgLine."Source Type"
- Source: Codeunit6500.txt:1608
- Table field references:
  - WhseItemTrkgLine -> Table 6550 (Whse. Item Tracking Line).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Put-away Qty. (Base)" > 0
- Source: Codeunit6500.txt:1626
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
- Source: Codeunit6500.txt:1628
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
- Source: Codeunit6500.txt:1631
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
- Source: Codeunit6500.txt:1638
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

### Codeunit 6500.CallPostedItemTrackingForm

IF condition: NOT TempItemLedgEntry.ISEMPTY
- Source: Codeunit6500.txt:570
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CallPostedItemTrackingForm2

CASE condition: Type
- Source: Codeunit6500.txt:586
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subtype = 0
- Source: Codeunit6500.txt:594
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Type IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: Subtype
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:604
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
- Source: Codeunit6500.txt:624
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CallPostedItemTrackingForm4

CASE condition: Type
- Source: Codeunit6500.txt:646
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDSET
- Source: Codeunit6500.txt:661
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Type IN (DATABASE::"Prod. Order Line")
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 2: CASE Type IN (DATABASE::"Prod. Order Component")
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 3: CASE Type unmatched
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.ISEMPTY
- Source: Codeunit6500.txt:669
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
- Source: Codeunit6500.txt:3543
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLotInfo.INSERT
- Source: Codeunit6500.txt:3551
- Table field references:
  - TempItemLotInfo.INSERT: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: TempItemLotInfo.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLotInfo.FIND('-')
- Source: Codeunit6500.txt:3555
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = True
  - Incoming path 2: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = False
  - Incoming path 3: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalWhseItemTrkgLine.FIND('-')
- Source: Codeunit6500.txt:3559
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = True -> IF (TempItemLotInfo.FIND('-')) = True
  - Incoming path 2: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = True -> IF (TempItemLotInfo.INSERT) = False -> IF (TempItemLotInfo.FIND('-')) = True
  - Incoming path 3: IF (TempGlobalWhseItemTrkgLine.FIND('-')) = False -> IF (TempItemLotInfo.FIND('-')) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalWhseItemTrkgLine."New Expiration Date" <> CheckExpDate
- Source: Codeunit6500.txt:3569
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
- Source: Codeunit6500.txt:3578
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
- Source: Codeunit6500.txt:3579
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
- Source: Codeunit6500.txt:3584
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
- Source: Codeunit6500.txt:2183
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceItemTrkgLine.FINDSET
- Source: Codeunit6500.txt:2190
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: SourceItemTrkgLine.FINDSET
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: SourceItemTrkgLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: Codeunit6500.txt:2202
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
- Source: Codeunit6500.txt:2210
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
- Source: Codeunit6500.txt:2224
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
- Source: Codeunit6500.txt:2236
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False -> IF (SourceItemTrkgLine.FINDSET) = True -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - Incoming path 3: IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (SourceItemTrkgLine.FINDSET) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True -> IF (TempWhseItemTrkgLine.FINDFIRST) = False -> IF ("Source Type" = DATABASE::"Prod. Order Component") = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseItemTrkgLine.FINDSET
- Source: Codeunit6500.txt:2246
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
- Source: Codeunit6500.txt:1858
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit6500.txt:1860
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.Code <> Item."Item Tracking Code"
- Source: Codeunit6500.txt:1861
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
- Source: Codeunit6500.txt:1866
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = True
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - Incoming path 3: IF (Item."No." <> ItemNo) = True -> IF (Item."Item Tracking Code" <> '') = True -> IF (ItemTrackingCode.Code <> Item."Item Tracking Code") = False
    - SNRequired := ItemTrackingCode."SN Warehouse Tracking" (source line 1863)
      - Upstream ItemTrackingCode."SN Warehouse Tracking" has no tracked assignment on this path
    - LNRequired := ItemTrackingCode."Lot Warehouse Tracking" (source line 1864)
      - Upstream ItemTrackingCode."Lot Warehouse Tracking" has no tracked assignment on this path
    - Unresolved incoming values: ShowError
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CollectItemEntryRelation

IF condition: ItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:948
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CollectItemTrkgInfWhseJnlLine

IF condition: WhseItemTrkgLinLocal.FINDSET
- Source: Codeunit6500.txt:3526
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgLinLocal.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalWhseItemTrkgLine.INSERT
- Source: Codeunit6500.txt:3530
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
- Source: Codeunit6500.txt:3218
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyHandledItemTrkgToInvLine

IF condition: FromSalesLine.Type <> FromSalesLine.Type::Item
- Source: Codeunit6500.txt:781
- Table field references:
  - FromSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromSalesLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToSalesInvLine."Document Type"
- Source: Codeunit6500.txt:789
- Table field references:
  - ToSalesInvLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:806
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
- Source: Codeunit6500.txt:812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromSalesLine.Type <> FromSalesLine.Type::Item) = True -> CASE ToSalesInvLine."Document Type" IN (ToSalesInvLine."Document Type"::Invoice) -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 811)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (FromSalesLine.Type <> FromSalesLine.Type::Item) = True -> CASE ToSalesInvLine."Document Type" IN (ToSalesInvLine."Document Type"::"Credit Memo") -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 811)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (FromSalesLine.Type <> FromSalesLine.Type::Item) = True -> CASE ToSalesInvLine."Document Type" unmatched -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 811)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyHandledItemTrkgToInvLine2

IF condition: FromPurchLine.Type <> FromPurchLine.Type::Item
- Source: Codeunit6500.txt:836
- Table field references:
  - FromPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromPurchLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToPurchInvLine."Document Type"
- Source: Codeunit6500.txt:844
- Table field references:
  - ToPurchInvLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:861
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
- Source: Codeunit6500.txt:867
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> CASE ToPurchInvLine."Document Type" IN (ToPurchInvLine."Document Type"::Invoice) -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 866)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> CASE ToPurchInvLine."Document Type" IN (ToPurchInvLine."Document Type"::"Credit Memo") -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 866)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (FromPurchLine.Type <> FromPurchLine.Type::Item) = True -> CASE ToPurchInvLine."Document Type" unmatched -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 866)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyHandledItemTrkgToServLine

IF condition: FromServLine.Type <> FromServLine.Type::Item
- Source: Codeunit6500.txt:891
- Table field references:
  - FromServLine -> Table 5902 (Service Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, Item, Resource, Cost, G/L Account]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromServLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ToServLine."Document Type"
- Source: Codeunit6500.txt:899
- Table field references:
  - ToServLine -> Table 5902 (Service Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:910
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
- Source: Codeunit6500.txt:916
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromServLine.Type <> FromServLine.Type::Item) = True -> CASE ToServLine."Document Type" IN (ToServLine."Document Type"::Invoice) -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 915)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (FromServLine.Type <> FromServLine.Type::Item) = True -> CASE ToServLine."Document Type" unmatched -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 915)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - Incoming path 3: IF (FromServLine.Type <> FromServLine.Type::Item) = False -> CASE ToServLine."Document Type" IN (ToServLine."Document Type"::Invoice) -> IF (NOT ItemEntryRelation.FINDSET) = True
    - QtyBase := TrackingSpecification."Quantity (Base)" - TrackingSpecification."Quantity Invoiced (Base)" (source line 915)
      - Upstream TrackingSpecification."Quantity (Base)" has no tracked assignment on this path
      - Upstream TrackingSpecification."Quantity Invoiced (Base)" has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopyInfoComment

IF condition: SerialLotNo = NewSerialLotNo
- Source: Codeunit6500.txt:2312
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialLotNo, NewSerialLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTrackingComment1.ISEMPTY
- Source: Codeunit6500.txt:2320
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SerialLotNo = NewSerialLotNo) = True
    - Unresolved incoming values: ItemTrackingComment1.ISEMPTY
  - Incoming path 2: IF (SerialLotNo = NewSerialLotNo) = False
    - Unresolved incoming values: ItemTrackingComment1.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingComment.ISEMPTY
- Source: Codeunit6500.txt:2328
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
- Source: Codeunit6500.txt:2331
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
- Source: Codeunit6500.txt:3106
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
  - ToPurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToPurchLine.Type, ToPurchLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6500.txt:3111
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6500.txt:3114
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True
    - FillExactCostRevLink := ToPurchLine.Signed(ToPurchLine."Quantity (Base)") < 0 (source line 3112)
      - Upstream ToPurchLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True
    - FillExactCostRevLink := ToPurchLine.Signed(ToPurchLine."Quantity (Base)") < 0 (source line 3112)
      - Upstream ToPurchLine."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF ((ToPurchLine.Type <> ToPurchLine.Type::Item) OR          (ToPurchLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False
    - Unresolved incoming values: FillExactCostRevLink
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToPurchLine."Document Type" IN [ToPurchLine."Document Type"::Invoice,ToPurchLine."Document Type"::"Credit Memo"]) AND            (ToPurchLine."Job No." <> '')
- Source: Codeunit6500.txt:3115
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
- Source: Codeunit6500.txt:3126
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
- Source: Codeunit6500.txt:3131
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
- Source: Codeunit6500.txt:3150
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
- Source: Codeunit6500.txt:3157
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
- Source: Codeunit6500.txt:3161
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
- Source: Codeunit6500.txt:3169
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE 
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3167)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE 
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3167)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: CASE  -> IF (ToPurchLine."Job No." = '') = True -> CASE 
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3167)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6500.txt:3177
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
- Source: Codeunit6500.txt:3178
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
- Source: Codeunit6500.txt:3180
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
- Source: Codeunit6500.txt:3196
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
- Source: Codeunit6500.txt:3200
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT LinkThisEntry) = True -> CASE 
    - MissingExCostRevLink := TRUE (source line 3197)
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: CASE  -> CASE 
    - MissingExCostRevLink := TRUE (source line 3197)
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 3: IF (NOT MissingExCostRevLink) = True -> CASE  -> CASE  -> CASE  -> IF (FillExactCostRevLink AND NOT LinkThisEntry) = True -> CASE 
    - MissingExCostRevLink := TRUE (source line 3197)
    - Unresolved incoming values: FillExactCostRevLink
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FromShptOrRcpt
- Source: Codeunit6500.txt:3204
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
- Source: Codeunit6500.txt:3002
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - ToSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6500.txt:3007
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True
    - Unresolved incoming values: FillExactCostRevLink
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False
    - Unresolved incoming values: FillExactCostRevLink
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLine."Document Type"::"Credit Memo"]
- Source: Codeunit6500.txt:3016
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
- Source: Codeunit6500.txt:3037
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
- Source: Codeunit6500.txt:3044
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
- Source: Codeunit6500.txt:3050
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3048)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 2: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = False -> IF (FillExactCostRevLink) = True -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3048)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - Incoming path 3: IF ((ToSalesLine.Type <> ToSalesLine.Type::Item) OR          (ToSalesLine.Quantity = 0)) = True -> IF (FillExactCostRevLink) = False -> IF (ToSalesLine."Document Type" IN              [ToSalesLine."Document Type"::"Return Order",ToSalesLin…) = True -> IF (ToSalesLine."Document Type" IN                [ToSalesLine."Document Type"::Order,ToSalesLine."Docu…) = True -> IF (FillExactCostRevLink) = True
    - ReservEntry.Positive := (ReservEntry."Quantity (Base)" > 0) (source line 3048)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FillExactCostRevLink
- Source: Codeunit6500.txt:3058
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
- Source: Codeunit6500.txt:3059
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
- Source: Codeunit6500.txt:3061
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
- Source: Codeunit6500.txt:3081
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
- Source: Codeunit6500.txt:3085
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
- Source: Codeunit6500.txt:739
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SkipReservation
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET
- Source: Codeunit6500.txt:741
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SkipReservation) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - Incoming path 2: IF (SkipReservation) = False
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SwapSign
- Source: Codeunit6500.txt:747
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SkipReservation) = True -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: SwapSign
  - Incoming path 2: IF (SkipReservation) = False -> IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: SwapSign
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntry.FINDSET
- Source: Codeunit6500.txt:762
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
- Source: Codeunit6500.txt:2264
- Table field references:
  - LotNoInfo -> Table 6505 (Lot No. Information).Item No. [Field 1, Code20]
  - LotNoInfo -> Table 6505 (Lot No. Information).Variant Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNoInfo."Item No.", LotNoInfo."Variant Code", NewLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(text008,FALSE,LotNoInfo.TABLECAPTION,LotNoInfo.FIELDCAPTION("Lot No."),NewLotNo)
- Source: Codeunit6500.txt:2265
- Table field references:
  - LotNoInfo.TABLECAPTION: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewLotNoInfo.GET(LotNoInfo."Item No.",LotNoInfo."Variant Code",NewLotNo)) = True
    - Unresolved incoming values: text008, LotNoInfo.TABLECAPTION, NewLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CopySerialNoInformation

IF condition: NewSerialNoInfo.GET(SerialNoInfo."Item No.",SerialNoInfo."Variant Code",NewSerialNo)
- Source: Codeunit6500.txt:2288
- Table field references:
  - SerialNoInfo -> Table 6504 (Serial No. Information).Item No. [Field 1, Code20]
  - SerialNoInfo -> Table 6504 (Serial No. Information).Variant Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNoInfo."Item No.", SerialNoInfo."Variant Code", NewSerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(text008,FALSE,SerialNoInfo.TABLECAPTION,SerialNoInfo.FIELDCAPTION("Serial No."),NewSerialNo)
- Source: Codeunit6500.txt:2289
- Table field references:
  - SerialNoInfo.TABLECAPTION: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewSerialNoInfo.GET(SerialNoInfo."Item No.",SerialNoInfo."Variant Code",NewSerialNo)) = True
    - Unresolved incoming values: text008, SerialNoInfo.TABLECAPTION, NewSerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CreateWhseItemTrkgBatch

CASE condition: SourceType
- Source: Codeunit6500.txt:1513
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceItemTrackingLine.FINDSET
- Source: Codeunit6500.txt:1524
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Prod. Order Component")
    - Unresolved incoming values: SourceItemTrackingLine.FINDSET
  - Incoming path 2: CASE SourceType unmatched
    - Unresolved incoming values: SourceItemTrackingLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CreateWhseItemTrkgForReceipt

IF condition: WhseItemTrackingLine.FINDLAST
- Source: Codeunit6500.txt:1460
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrackingLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:1469
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrackingLine.FINDLAST) = True
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
  - Incoming path 2: IF (WhseItemTrackingLine.FINDLAST) = False
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. (Base)" = "Qty. to Handle (Base)"
- Source: Codeunit6500.txt:1488
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrackingLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = True
  - Incoming path 2: IF (WhseItemTrackingLine.FINDLAST) = False -> IF (WhseItemEntryRelation.FINDSET) = True
  - Incoming path 3: IF (WhseItemTrackingLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.CreateWhseItemTrkgForResEntry

IF condition: NOT ((SourceItemTrackingLine."Reservation Status" <> SourceItemTrackingLine."Reservation Status"::Reservation) OR               IsResEntryReservedAgainstInventory(SourceItemTrackingLine))
- Source: Codeunit6500.txt:1538
- Table field references:
  - SourceItemTrackingLine -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceItemTrackingLine."Reservation Status", SourceItemTrackingLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SourceItemTrackingLine."Serial No." = '') AND          (SourceItemTrackingLine."Lot No." = '')
- Source: Codeunit6500.txt:1543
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
- Source: Codeunit6500.txt:1550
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
- Source: Codeunit6500.txt:1597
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
- Source: Codeunit6500.txt:501
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Char
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Count = 0
- Source: Codeunit6500.txt:505
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Char = '"') = False
    - Unresolved incoming values: Count
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Count MOD 2 = 1
- Source: Codeunit6500.txt:508
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Char = '"') = False -> IF (Count = 0) = False
    - Unresolved incoming values: Count
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoWriteSinceLastNext AND (Char = ';')
- Source: Codeunit6500.txt:512
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Char = '"') = False -> IF (Count = 0) = False -> IF (Count MOD 2 = 1) = False
    - Unresolved incoming values: NoWriteSinceLastNext, Char
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Next
- Source: Codeunit6500.txt:526
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Char = '"') = True
    - Unresolved incoming values: Next
  - Incoming path 2: IF (Char = '"') = False -> IF (Count = 0) = True
    - Unresolved incoming values: Next
  - Incoming path 3: IF (Char = '"') = False -> IF (Count = 0) = False -> IF (Count MOD 2 = 1) = True
    - Next := (Char = ';') (source line 509)
      - Upstream Char has no tracked assignment on this path
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Write
- Source: Codeunit6500.txt:531
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Char = '"') = True -> IF (Next) = True
    - Write := FALSE (source line 502)
  - Incoming path 2: IF (Char = '"') = False -> IF (Count = 0) = True -> IF (Next) = True
    - Write := NOT Next (source line 521)
      - Depends on Next assigned FALSE at line 528
  - Incoming path 3: IF (Char = '"') = False -> IF (Count = 0) = False -> IF (Count MOD 2 = 1) = True -> IF (Next) = True
    - Write := NOT Next (source line 521)
      - Depends on Next assigned FALSE at line 528
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.DeleteItemEntryRelation

IF condition: NOT DeleteAllDocLines
- Source: Codeunit6500.txt:1052
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DeleteAllDocLines
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemEntryRelation.ISEMPTY
- Source: Codeunit6500.txt:1054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DeleteAllDocLines) = True
    - Unresolved incoming values: ItemEntryRelation.ISEMPTY
  - Incoming path 2: IF (NOT DeleteAllDocLines) = False
    - Unresolved incoming values: ItemEntryRelation.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.DeleteValueEntryRelation

IF condition: NOT ValueEntryRelation.ISEMPTY
- Source: Codeunit6500.txt:1064
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueEntryRelation.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.DeleteWhseItemTrkgLines

IF condition: RelatedToLine
- Source: Codeunit6500.txt:1338
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RelatedToLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6500.txt:1345
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RelatedToLine) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (RelatedToLine) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ExistingExpirationDate

IF condition: NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)
- Source: Codeunit6500.txt:2367
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Variant, LotNo, SerialNo, ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)
- Source: Codeunit6500.txt:2375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False
    - Unresolved incoming values: TestMultiple, ItemNo, SerialNo, LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry.ISEMPTY
- Source: Codeunit6500.txt:2378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False -> IF (TestMultiple AND ItemTracingMgt.SpecificTracking(ItemNo,SerialNo,LotNo)) = True
    - Unresolved incoming values: ItemLedgEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ExistingExpirationDateAndQty

IF condition: NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)
- Source: Codeunit6500.txt:2388
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Variant, LotNo, SerialNo, ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FINDSET
- Source: Codeunit6500.txt:2392
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = True
    - Unresolved incoming values: ItemLedgEntry.FINDSET
  - Incoming path 2: IF (NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)) = False
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ExistingWarrantyDate

IF condition: NOT GetLotSNDataSet(ItemNo,Variant,LotNo,SerialNo,ItemLedgEntry)
- Source: Codeunit6500.txt:2402
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Variant, LotNo, SerialNo, ItemLedgEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.FillTrackingSpecBuffer

IF condition: TempTrackingSpecBuffer.FINDLAST
- Source: Codeunit6500.txt:2882
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecBuffer.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingExistsInBuffer(TempTrackingSpecBuffer,Type,Subtype,ID,BatchName,ProdOrderLine,RefNo,LN,SN)
- Source: Codeunit6500.txt:2885
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecBuffer.FINDLAST) = True
    - Unresolved incoming values: TempTrackingSpecBuffer, Type, Subtype, ID, BatchName, ProdOrderLine, RefNo, LN (+1 more)
  - Incoming path 2: IF (TempTrackingSpecBuffer.FINDLAST) = False
    - Unresolved incoming values: TempTrackingSpecBuffer, Type, Subtype, ID, BatchName, ProdOrderLine, RefNo, LN (+1 more)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.FillTrackingSpecBufferFromILE

IF condition: TempItemLedgEntry.FINDSET
- Source: Codeunit6500.txt:2902
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.FindInInventory

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:1078
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.FindReservEntries

IF condition: ReservEntry.FINDSET
- Source: Codeunit6500.txt:2785
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.FindTrackingEntries

IF condition: TrackingSpec.FINDSET
- Source: Codeunit6500.txt:2801
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpec.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.GetItemTrackingSettings

IF condition: ItemTrackingCode.Code = ''
- Source: Codeunit6500.txt:122
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemTrackingCode.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking"
- Source: Codeunit6500.txt:134
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
  - Incoming path 2: IF (ItemTrackingCode.Code = '') = False
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: EntryType
- Source: Codeunit6500.txt:137
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:139
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::Purchase)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:144
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::Sale)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:149
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::"Positive Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:154
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::"Negative Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:161
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::Consumption,EntryType::Output)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:166
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType IN (EntryType::"Assembly Consumption",EntryType::"Assembly Output")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."Lot Specific Tracking"
- Source: Codeunit6500.txt:172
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
- Source: Codeunit6500.txt:175
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:177
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::Purchase)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:182
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::Sale)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:187
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::"Positive Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:192
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::"Negative Adjmt.")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:199
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::Consumption,EntryType::Output)
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Inbound
- Source: Codeunit6500.txt:204
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.Code = '') = False -> IF (ItemTrackingCode."SN Specific Tracking") = False -> CASE EntryType unmatched -> IF (ItemTrackingCode."Lot Specific Tracking") = False -> CASE EntryType IN (EntryType::"Assembly Consumption",EntryType::"Assembly Output")
    - Unresolved incoming values: Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.GetLotSNDataSet

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2348
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:2351
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemLedgEntry.ISEMPTY
- Source: Codeunit6500.txt:2355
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
- Source: Codeunit6500.txt:2488
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EntriesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntriesExist
- Source: Codeunit6500.txt:2492
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EntriesExist) = True
    - Unresolved incoming values: EntriesExist
  - Incoming path 2: IF (EntriesExist) = False
    - Unresolved incoming values: EntriesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.GetWhseWarrantyDate

IF condition: EntriesExist
- Source: Codeunit6500.txt:2504
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EntriesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntriesExist
- Source: Codeunit6500.txt:2508
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (EntriesExist) = True
    - Unresolved incoming values: EntriesExist
  - Incoming path 2: IF (EntriesExist) = False
    - Unresolved incoming values: EntriesExist
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.InitTrackingSpecification

IF condition: PostedWhseReceiptLine.FINDSET
- Source: Codeunit6500.txt:1405
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedWhseReceiptLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: Codeunit6500.txt:1415
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseReceiptLine.FINDSET) = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (PostedWhseReceiptLine.FINDSET) = False
    - SourceType := WhseManagement.GetSourceType(WhseWkshLine) (source line 1401)
      - Upstream WhseWkshLine has no tracked assignment on this path
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FINDSET
- Source: Codeunit6500.txt:1426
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
- Source: Codeunit6500.txt:1430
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
- Source: Codeunit6500.txt:1435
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
- Source: Codeunit6500.txt:1438
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.InsertTrackingSpecification

IF condition: TrackingSpecification2.FINDLAST
- Source: Codeunit6500.txt:98
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification2.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.InsertWhseItemTrkgLines

IF condition: WhseItemTrkgLine.FINDLAST
- Source: Codeunit6500.txt:1696
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:1709
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLine.FINDLAST) = True
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
  - Incoming path 2: IF (WhseItemTrkgLine.FINDLAST) = False
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseItemTrkgLine.FINDFIRST
- Source: Codeunit6500.txt:1723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLine.FINDLAST) = True -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
  - Incoming path 2: IF (WhseItemTrkgLine.FINDLAST) = False -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.IsOrderNetworkEntity

CASE condition: Type
- Source: Codeunit6500.txt:1020
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.IsResEntryReservedAgainstATO

IF condition: (ReservationEntry."Source Type" <> DATABASE::"Sales Line") OR          (ReservationEntry."Source Subtype" <> SalesLine."Document Type"::Order) OR          (NOT SalesLine.GET(ReservationEntry."Source Subtype",ReservationEntry."Source ID",Re…
- Source: Codeunit6500.txt:465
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
- Source: Codeunit6500.txt:473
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
- Source: Codeunit6500.txt:447
- Table field references:
  - ReservationEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
  - ReservationEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservationEntry."Reservation Status", ReservationEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservationEntry2."Source Type" = DATABASE::"Item Ledger Entry"
- Source: Codeunit6500.txt:453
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
- Source: Codeunit6500.txt:2849
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecBuffer.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ItemTrackingOption

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2557
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:2560
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2561
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ItemTrkgIsManagedByWhse

IF condition: NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",                        DATABASE::"Transfer Line",                        DATABASE::"Assembly Header",                        DATABASE::"Assembly Line",…
- Source: Codeunit6500.txt:1790
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))
- Source: Codeunit6500.txt:1800
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True
    - Unresolved incoming values: LocationCode
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SNRequired OR LNRequired)
- Source: Codeunit6500.txt:1804
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True
    - SNRequired := FALSE (source line 1803)
    - LNRequired := FALSE (source line 1803)
  - Incoming path 2: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = False -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = True
    - SNRequired := FALSE (source line 1803)
    - LNRequired := FALSE (source line 1803)
  - Incoming path 3: IF (NOT (Type IN [DATABASE::"Sales Line",                        DATABASE::"Purchase Line",            …) = True -> IF (NOT (Location.RequirePicking(LocationCode) OR Location.RequirePutaway(LocationCode))) = False
    - SNRequired := FALSE (source line 1803)
    - LNRequired := FALSE (source line 1803)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShipmentLine.ISEMPTY
- Source: Codeunit6500.txt:1813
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
- Source: Codeunit6500.txt:1821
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
- Source: Codeunit6500.txt:1826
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
- Source: Codeunit6500.txt:1827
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
- Source: Codeunit6500.txt:1828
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
- Source: Codeunit6500.txt:1836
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
- Source: Codeunit6500.txt:1841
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
- Source: Codeunit6500.txt:1842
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
- Source: Codeunit6500.txt:3412
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.ISEMPTY
- Source: Codeunit6500.txt:3425
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 2: IF (NOT TrackingSpecification.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Source Type" = DATABASE::"Transfer Line"
- Source: Codeunit6500.txt:3431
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
- Source: Codeunit6500.txt:68
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SerialNoInfo.GET(ItemNo,Variant,LookupNo)
- Source: Codeunit6500.txt:71
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupType IN (LookupType::"Serial No.")
    - Unresolved incoming values: ItemNo, Variant, LookupNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT LotNoInfo.GET(ItemNo,Variant,LookupNo)
- Source: Codeunit6500.txt:77
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE LookupType IN (LookupType::"Lot No.")
    - Unresolved incoming values: ItemNo, Variant, LookupNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.ModifLocCode

IF condition: SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHeader.Status::Open)
- Source: Codeunit6500.txt:3648
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - SalesLine -> Table 37 (Sales Line).Document No. [Field 3, Code20]
  - SalesHeader -> Table 36 (Sales Header).Status [Field 120, Option]
- Option member: Status::Open - resolved; allowed values: Open, Released, Pending Approval, Pending Prepaymen
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Document Type", SalesLine."Document No.", SalesHeader.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND          ItemTrackingCode.GET(Item."Item Tracking Code") AND ItemTrackingCode."Lot Specific Tracking"          AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")
- Source: Codeunit6500.txt:3650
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
- Source: Codeunit6500.txt:3653
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
  - SalesLine -> Table 37 (Sales Line).Owner [Field 50008, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.") AND (SalesHeader.Status=SalesHe…) = True -> IF ((SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND          ItemTrackingCode.G…) = True
    - Unresolved incoming values: SalesLine."Location Code", NewLoc, SalesLine.Owner, NewOwner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SalesLine.Type=SalesLine.Type::Item) AND Item.GET(SalesLine."No.") AND (SalesLine.Quantity=SalesLine."Outstanding Quantity")
- Source: Codeunit6500.txt:3665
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
- Source: Codeunit6500.txt:2037
- Table field references:
  - TempReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntry."Source Subtype" = 0
- Source: Codeunit6500.txt:2040
- Table field references:
  - TempReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempReservEntry."Source Type" = DATABASE::"Transfer Line") = True
    - Unresolved incoming values: TempReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITPurchase

IF condition: NOT PurchaseLine.ISEMPTY
- Source: Codeunit6500.txt:2605
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchaseLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITSales

IF condition: NOT SalesLine.ISEMPTY
- Source: Codeunit6500.txt:2630
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITSalesInvoice

IF condition: NOT SalesInvoiceLine.ISEMPTY
- Source: Codeunit6500.txt:2716
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesInvoiceLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITSalesShipment

IF condition: NOT SalesShipmentLine.ISEMPTY
- Source: Codeunit6500.txt:2683
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesShipmentLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RetrieveAsmItemTracking
- Source: Codeunit6500.txt:2694
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShipmentLine.ISEMPTY) = True
    - Unresolved incoming values: RetrieveAsmItemTracking
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)
- Source: Codeunit6500.txt:2695
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShipmentLine.ISEMPTY) = True -> IF (RetrieveAsmItemTracking) = True
    - Unresolved incoming values: PostedAsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedAsmLine.FINDSET
- Source: Codeunit6500.txt:2697
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SalesShipmentLine.ISEMPTY) = True -> IF (RetrieveAsmItemTracking) = True -> IF (SalesShipmentLine.AsmToShipmentExists(PostedAsmHeader)) = True
    - Unresolved incoming values: PostedAsmLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITService

IF condition: NOT ServLine.ISEMPTY
- Source: Codeunit6500.txt:2656
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITServiceInvoice

IF condition: NOT ServInvLine.ISEMPTY
- Source: Codeunit6500.txt:2762
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServInvLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RDITServiceShipment

IF condition: NOT ServShptLine.ISEMPTY
- Source: Codeunit6500.txt:2739
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServShptLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RemoveItemTrkgFromReservEntry

IF condition: WarehouseShipmentLine.FINDFIRST
- Source: Codeunit6500.txt:1366
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WarehouseShipmentLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: Codeunit6500.txt:1376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WarehouseShipmentLine.FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (WarehouseShipmentLine.FINDFIRST) = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Reservation Status"
- Source: Codeunit6500.txt:1377
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveAppliedExpirationDate

IF condition: ItemApplnEntry.FINDFIRST
- Source: Codeunit6500.txt:3388
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemApplnEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveConsumpItemTracking

IF condition: ItemJnlLine."Prod. Order Comp. Line No." <> 0
- Source: Codeunit6500.txt:344
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Prod. Order Comp. Line No. [Field 5884, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine."Prod. Order Comp. Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveDocumentItemTracking

CASE condition: SourceType
- Source: Codeunit6500.txt:2574
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveILEFromPostedInv

IF condition: ValueEntryRelation.FIND('-')
- Source: Codeunit6500.txt:2975
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry."Entry Type" IN [TempItemLedgEntry."Entry Type"::Purchase,TempItemLedgEntry."Entry Type"::Sale]
- Source: Codeunit6500.txt:2982
- Table field references:
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Purchase - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Sale - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryRelation.FIND('-')) = True
    - Unresolved incoming values: TempItemLedgEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemLedgEntry.Quantity <> 0
- Source: Codeunit6500.txt:2983
- Table field references:
  - TempItemLedgEntry -> Table 32 (Item Ledger Entry).Quantity [Field 12, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ValueEntryRelation.FIND('-')) = True -> IF (TempItemLedgEntry."Entry Type" IN [TempItemLedgEntry."Entry Type"::Purchase,TempItemLedgEntry."Entr…) = True
    - TempItemLedgEntry.Quantity := ValueEntry."Invoiced Quantity" (source line 2981)
      - Upstream ValueEntry."Invoiced Quantity" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveILEFromShptRcpt

IF condition: ItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:2954
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveInvoiceSpecification

IF condition: TrackingSpecification.FINDSET
- Source: Codeunit6500.txt:231
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TrackingSpecification.Correction
- Source: Codeunit6500.txt:235
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Correction [Field 5817, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification.FINDSET) = True
    - Unresolved incoming values: TrackingSpecification.Correction
  - Incoming path 2: IF (TrackingSpecification.FINDSET) = False
    - Unresolved incoming values: TrackingSpecification.Correction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceSpecification."Qty. to Invoice (Base)" <> 0
- Source: Codeunit6500.txt:245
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
- Source: Codeunit6500.txt:246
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
- Source: Codeunit6500.txt:247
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
- Source: Codeunit6500.txt:257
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
- Source: Codeunit6500.txt:271
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Subcontracting [Field 5888, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine.Subcontracting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)
- Source: Codeunit6500.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.Subcontracting) = True
    - Unresolved incoming values: ReservEntry, TempHandlingSpecification
  - Incoming path 2: IF (ItemJnlLine.Subcontracting) = False
    - Unresolved incoming values: ReservEntry, TempHandlingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.ISEMPTY
- Source: Codeunit6500.txt:287
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJnlLine.Subcontracting) = True -> IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
  - Incoming path 2: IF (ItemJnlLine.Subcontracting) = False -> IF (SumUpItemTracking(ReservEntry,TempHandlingSpecification,FALSE,TRUE)) = True
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.RetrieveSubcontrItemTracking

IF condition: NOT ItemJnlLine.Subcontracting
- Source: Codeunit6500.txt:299
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Subcontracting [Field 5888, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine.Subcontracting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Operation No." = ''
- Source: Codeunit6500.txt:302
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Operation No. [Field 5838, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlLine.Subcontracting) = True
    - Unresolved incoming values: ItemJnlLine."Operation No."
  - Incoming path 2: IF (NOT ItemJnlLine.Subcontracting) = False
    - Unresolved incoming values: ItemJnlLine."Operation No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ProdOrderRtngLine.GET(            ProdOrderRtngLine.Status::Released,ItemJnlLine."Order No.",            ItemJnlLine."Routing Reference No.",ItemJnlLine."Routing No.",ItemJnlLine."Operation No.")
- Source: Codeunit6500.txt:307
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
- Source: Codeunit6500.txt:312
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
- Source: Codeunit6500.txt:326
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
- Source: Codeunit6500.txt:328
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
- Source: Codeunit6500.txt:1874
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification2.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SetWhseSerialLotNo

IF condition: NoRequired
- Source: Codeunit6500.txt:3636
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SplitInternalPutAwayLine

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: Codeunit6500.txt:1289
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 1288)
    - WhseLNRequired := FALSE (source line 1288)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrackingLine.FINDSET
- Source: Codeunit6500.txt:1306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - Unresolved incoming values: WhseItemTrackingLine.FINDSET
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - Unresolved incoming values: WhseItemTrackingLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SplitPostedWhseRcptLine

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: Codeunit6500.txt:1200
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 1199)
    - WhseLNRequired := FALSE (source line 1199)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemEntryRelation.FINDSET
- Source: Codeunit6500.txt:1213
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - Unresolved incoming values: WhseItemEntryRelation.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempPostedWhseRcptlLine.FINDFIRST
- Source: Codeunit6500.txt:1220
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.FINDFIRST
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: Codeunit6500.txt:1243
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
- Source: Codeunit6500.txt:1244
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
- Source: Codeunit6500.txt:1253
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
- Source: Codeunit6500.txt:1254
- Table field references:
  - TempPostedWhseRcptlLine -> Table 7319 (Posted Whse. Receipt Line).Quantity [Field 15, Decimal]
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. Cross-Docked [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.Quantity, PostedWhseRcptLine."Qty. Cross-Docked", CrossDockQty
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = True -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True
    - Unresolved incoming values: TempPostedWhseRcptlLine.Quantity, PostedWhseRcptLine."Qty. Cross-Docked", CrossDockQty
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseItemEntryRelation.FINDSET) = True -> IF (TempPostedWhseRcptlLine.FINDFIRST) = False -> IF (WhseSNRequired) = False -> IF (PostedWhseRcptLine."Qty. Cross-Docked" > 0) = True
    - TempPostedWhseRcptlLine.Quantity := ROUND(TempPostedWhseRcptlLine."Qty. (Base)" / TempPostedWhseRcptlLine."Qty. per Unit of Measure",0.00001) (source line 1238)
      - Upstream TempPostedWhseRcptlLine."Qty. (Base)" has no tracked assignment on this path
      - Upstream TempPostedWhseRcptlLine."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: PostedWhseRcptLine."Qty. Cross-Docked", CrossDockQty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CrossDockQty >= PostedWhseRcptLine."Qty. Cross-Docked"
- Source: Codeunit6500.txt:1266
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
- Source: Codeunit6500.txt:1096
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 1095)
    - WhseLNRequired := FALSE (source line 1095)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TempWhseJnlLine."Source Type"
- Source: Codeunit6500.txt:1108
- Table field references:
  - TempWhseJnlLine -> Table 7311 (Warehouse Journal Line).Source Type [Field 20, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit6500.txt:1132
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
- Source: Codeunit6500.txt:1138
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS("Quantity (Base)") <> 1
- Source: Codeunit6500.txt:1139
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransfer
- Source: Codeunit6500.txt:1142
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
- Source: Codeunit6500.txt:1145
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (DATABASE::"Item Journal Line",           DATABASE::"Job Journal L… -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" IN (0) -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE TempWhseJnlLine."Source Type" unmatched -> IF (FINDSET) = True -> IF ("Serial No." <> '') = True -> IF (ABS("Quantity (Base)") <> 1) = True -> IF (ToTransfer) = True
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine.Quantity > 0
- Source: Codeunit6500.txt:1159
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
- Source: Codeunit6500.txt:1167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 1166)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - Incoming path 2: CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 1166)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> CASE 
    - SplitFactor := "Quantity (Base)" / NonDistrQtyBase (source line 1166)
      - Upstream NonDistrQtyBase has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.StrictExpirationPosting

IF condition: Item."Item Tracking Code" = ''
- Source: Codeunit6500.txt:3600
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SumNewLotOnTrackingSpec

IF condition: TempTrackingSpecification.FINDSET
- Source: Codeunit6500.txt:2523
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SumUpItemTracking

IF condition: SumPerLotSN
- Source: Codeunit6500.txt:367
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SumPerLotSN
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET
- Source: Codeunit6500.txt:370
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SumPerLotSN) = True
    - Unresolved incoming values: ReservEntry.FINDSET
  - Incoming path 2: IF (SumPerLotSN) = False
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SumPerLotSN
- Source: Codeunit6500.txt:375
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
- Source: Codeunit6500.txt:378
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
- Source: Codeunit6500.txt:380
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
- Source: Codeunit6500.txt:383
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
- Source: Codeunit6500.txt:394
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
- Source: Codeunit6500.txt:409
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
- Source: Codeunit6500.txt:415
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
- Source: Codeunit6500.txt:430
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservationEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.SynchronizeItemTracking2

IF condition: ReservEntry2.ISEMPTY
- Source: Codeunit6500.txt:1930
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry2.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry.ISEMPTY
- Source: Codeunit6500.txt:1931
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True
    - Unresolved incoming values: FromReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DialogText <> ''
- Source: Codeunit6500.txt:1933
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False
    - Unresolved incoming values: DialogText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(DialogText)
- Source: Codeunit6500.txt:1934
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False -> IF (DialogText <> '') = True
    - Unresolved incoming values: DialogText
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source Subtype" = 0)
- Source: Codeunit6500.txt:1941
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
- Source: Codeunit6500.txt:1949
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 1944)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = False -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = True -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 1944)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - Incoming path 3: IF (ReservEntry2.ISEMPTY) = True -> IF (FromReservEntry.ISEMPTY) = True -> IF (DialogText <> '') = True -> IF (NOT CONFIRM(DialogText)) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - SecondSourceRowID := ItemTrackingMgt.ComposeRowID(FromReservEntry."Source Type",               1,FromReservEntry."Source ID",               FromReservEntry."Source Batch Name",FromReservEntry."Source Prod. Order Line",               FromReservEntry."Source Ref… (source line 1944)
      - Upstream FromReservEntry."Source Type" has no tracked assignment on this path
      - Upstream FromReservEntry."Source ID" has no tracked assignment on this path
    - Unresolved incoming values: ToRowID
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source Subtype" = 0)
- Source: Codeunit6500.txt:1953
- Table field references:
  - FromReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - FromReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False
    - Unresolved incoming values: FromReservEntry."Source Type", DATABASE, FromReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SumUpItemTracking(ReservEntry2,TempTrkgSpec2,FALSE,TRUE)
- Source: Codeunit6500.txt:1958
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = True
    - Unresolved incoming values: ReservEntry2, TempTrkgSpec2
  - Incoming path 2: IF (ReservEntry2.ISEMPTY) = False -> IF ((FromReservEntry."Source Type" = DATABASE::"Transfer Line") AND            (FromReservEntry."Source…) = False
    - Unresolved incoming values: ReservEntry2, TempTrkgSpec2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2."Quantity (Base)" > 0
- Source: Codeunit6500.txt:1963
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
- Source: Codeunit6500.txt:1974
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
- Source: Codeunit6500.txt:1978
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
- Source: Codeunit6500.txt:1979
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
- Source: Codeunit6500.txt:1999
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
- Source: Codeunit6500.txt:2010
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
- Source: Codeunit6500.txt:2011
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
- Source: Codeunit6500.txt:2012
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
- Source: Codeunit6500.txt:2017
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
- Source: Codeunit6500.txt:2021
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
- Source: Codeunit6500.txt:3448
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntry.FIND('-')
- Source: Codeunit6500.txt:3456
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToReservEntry.FINDSET) = True
  - Incoming path 2: IF (ToReservEntry.FINDSET) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry.FIND('-')
- Source: Codeunit6500.txt:3464
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToReservEntry.FINDSET) = True -> IF (TempReservEntry.FIND('-')) = True
  - Incoming path 2: IF (ToReservEntry.FINDSET) = False -> IF (TempReservEntry.FIND('-')) = True
  - Incoming path 3: IF (ToReservEntry.FINDSET) = True -> IF (TempReservEntry.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToHandleBase <> 0
- Source: Codeunit6500.txt:3484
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
- Source: Codeunit6500.txt:3487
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
- Source: Codeunit6500.txt:3253
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferReceipt
- Source: Codeunit6500.txt:3257
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - IsTransferReceipt := ("Source Type" = DATABASE::"Transfer Line") AND ("Source Subtype" = 1) (source line 3255)
      - Upstream DATABASE has no tracked assignment on this path
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsATOPosting
- Source: Codeunit6500.txt:3262
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False
    - IsATOPosting := ("Source Type" = DATABASE::"Sales Line") AND "Assemble to Order" (source line 3256)
      - Upstream DATABASE has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor > 0
- Source: Codeunit6500.txt:3278
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = True
    - Unresolved incoming values: SignFactor
  - Incoming path 2: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = True
    - Unresolved incoming values: SignFactor
  - Incoming path 3: IF (FINDSET) = True -> IF (("Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) OR IsTransferRe…) = False -> IF (IsATOPosting) = False
    - Unresolved incoming values: SignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntry.ISEMPTY
- Source: Codeunit6500.txt:3298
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
- Source: Codeunit6500.txt:3304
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
- Source: Codeunit6500.txt:3309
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
- Source: Codeunit6500.txt:3312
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
- Source: Codeunit6500.txt:3316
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
- Source: Codeunit6500.txt:3317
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
- Source: Codeunit6500.txt:3322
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
- Source: Codeunit6500.txt:3342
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
- Source: Codeunit6500.txt:3348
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
- Source: Codeunit6500.txt:3358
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
- Source: Codeunit6500.txt:2062
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegPickNo <> ''
- Source: Codeunit6500.txt:2068
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True
    - Unresolved incoming values: RegPickNo
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False
    - Unresolved incoming values: RegPickNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT RegisteredWhseActLine.FINDFIRST
- Source: Codeunit6500.txt:2081
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True
    - Unresolved incoming values: RegisteredWhseActLine.FINDFIRST
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True
    - Unresolved incoming values: RegisteredWhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment
- Source: Codeunit6500.txt:2084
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
- Source: Codeunit6500.txt:2085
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
- Source: Codeunit6500.txt:2089
- Table field references:
  - WhseShipmentLine.Qty. to Ship (Base) Qty. to Handle (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True
    - Unresolved incoming values: WhseShipmentLine."Qty. to Ship (Base)", TempTrackingSpecification."Qty. to Handle (Base)"
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True
    - Unresolved incoming values: WhseShipmentLine."Qty. to Ship (Base)", TempTrackingSpecification."Qty. to Handle (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET(TRUE)
- Source: Codeunit6500.txt:2107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True
  - Incoming path 3: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True -> IF (WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)") = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET(TRUE)
- Source: Codeunit6500.txt:2116
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True
  - Incoming path 3: IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = False -> IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True -> IF (WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)") = True -> IF (ReservEntry.FINDSET(TRUE)) = True
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Deletion
- Source: Codeunit6500.txt:2122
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
- Source: Codeunit6500.txt:2126
- Table field references:
  - ReservEntry.Qty. to Handle (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDSET) = True -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (NOT Deletion) = True
    - ReservEntry."Qty. to Handle (Base)" := Qty (source line 2123)
      - Upstream Qty has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 2: IF (TempTrackingSpecification.FINDSET) = False -> IF (RegPickNo <> '') = True -> IF (NOT RegisteredWhseActLine.FINDFIRST) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (NOT Deletion) = True
    - ReservEntry."Qty. to Handle (Base)" := Qty (source line 2123)
      - Upstream Qty has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - Incoming path 3: IF (RegisteredWhseActLine."Whse. Document Type" = RegisteredWhseActLine."Whse. Document Type"::Shipment) = True -> IF (WhseShipmentLine.GET(RegisteredWhseActLine."Whse. Document No.",                          Registere…) = True -> IF (WhseShipmentLine."Qty. to Ship (Base)" <> TempTrackingSpecification."Qty. to Handle (Base)") = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (ReservEntry.FINDSET(TRUE)) = True -> IF (NOT Deletion) = True
    - ReservEntry."Qty. to Handle (Base)" := Qty (source line 2123)
      - Upstream Qty has no tracked assignment on this path
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDSET
- Source: Codeunit6500.txt:2139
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
- Source: Codeunit6500.txt:987
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableNo, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.TableSignFactor2

IF condition: EVALUATE(TableNo,RowID)
- Source: Codeunit6500.txt:1012
- Assignment provenance: path_specific; symbolic only, not evaluated
    - RowID := COPYSTR(RowID,1,STRPOS(RowID,'"') - 1) (source line 1011)
      - Depends on RowID assigned COPYSTR(RowID,1,STRPOS(RowID,'"') - 1) at line 1011
    - Unresolved incoming values: TableNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.TestExpDateOnTrackingSpec

IF condition: (TempTrackingSpecification."Lot No." = '') OR (TempTrackingSpecification."Serial No." = '')
- Source: Codeunit6500.txt:2533
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification."Lot No.", TempTrackingSpecification."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrackingSpecification.ISEMPTY
- Source: Codeunit6500.txt:2537
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TempTrackingSpecification."Lot No." = '') OR (TempTrackingSpecification."Serial No." = '')) = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF ((TempTrackingSpecification."Lot No." = '') OR (TempTrackingSpecification."Serial No." = '')) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.TestExpDateOnTrackingSpecNew

IF condition: TempTrackingSpecification."New Lot No." = ''
- Source: Codeunit6500.txt:2545
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).New Lot No. [Field 81, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification."New Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrackingSpecification.ISEMPTY
- Source: Codeunit6500.txt:2549
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification."New Lot No." = '') = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF (TempTrackingSpecification."New Lot No." = '') = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.UpdateWhseItemTrkgLines

IF condition: TempWhseItemTrkgLine.FINDSET
- Source: Codeunit6500.txt:1669
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempWhseItemTrkgLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FINDFIRST
- Source: Codeunit6500.txt:1681
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
  - Incoming path 2: IF (TempWhseItemTrkgLine.FINDSET) = False
    - Unresolved incoming values: WhseItemTrkgLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.WhseActivitySignFactor

IF condition: WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Pick"
- Source: Codeunit6500.txt:3364
- Table field references:
  - WhseActivityLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivityLine."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivityLine."Assemble to Order"
- Source: Codeunit6500.txt:3365
- Table field references:
  - WhseActivityLine -> Table 5767 (Warehouse Activity Line).Assemble to Order [Field 900, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Pick") = True
    - Unresolved incoming values: WhseActivityLine."Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivityLine."Activity Type" = WhseActivityLine."Activity Type"::"Invt. Put-away"
- Source: Codeunit6500.txt:3369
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
- Source: Codeunit6500.txt:2417
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2427
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:2430
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: Codeunit6500.txt:2432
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
- Source: Codeunit6500.txt:2435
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
- Source: Codeunit6500.txt:2438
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
- Source: Codeunit6500.txt:2454
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:2464
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: Codeunit6500.txt:2467
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Adjustment Bin Code" = '') = True -> IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (Location."Adjustment Bin Code" = '') = False -> IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ISEMPTY
- Source: Codeunit6500.txt:2469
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
- Source: Codeunit6500.txt:2472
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
- Source: Codeunit6500.txt:2475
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
- Source: Codeunit6500.txt:3626
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: Codeunit6500.txt:3628
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (SerialNo <> '') = False
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6520.SpecificTracking

IF condition: ((SerialNo <> '') AND ItemTrackingCode."SN Specific Tracking") OR          ((LotNo <> '') AND ItemTrackingCode."Lot Specific Tracking")
- Source: Codeunit6520.txt:812
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo, ItemTrackingCode."SN Specific Tracking", LotNo, ItemTrackingCode."Lot Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SignFactor

CASE condition: ReservEntry."Source Type"
- Source: Codeunit99000830.txt:425
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: Codeunit99000830.txt:427
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 1
- Source: Codeunit99000830.txt:432
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Requisition Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3,5]
- Source: Codeunit99000830.txt:437
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Subtype" = 4) AND Inbound
- Source: Codeunit99000830.txt:442
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line")
    - Unresolved incoming values: ReservEntry."Source Subtype", Inbound
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [1,3,4,5]
- Source: Codeunit99000830.txt:445
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Item Journal Line") -> IF ((ReservEntry."Source Subtype" = 4) AND Inbound) = False
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 0
- Source: Codeunit99000830.txt:464
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" IN [3]
- Source: Codeunit99000830.txt:469
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE ReservEntry."Source Type" IN (DATABASE::"Service Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.UpdateOrderTracking

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: Codeunit99000831.txt:831
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)
- Source: Codeunit99000831.txt:847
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
- Source: Codeunit99000831.txt:848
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
- Source: Codeunit99000831.txt:852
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
- Source: Codeunit99000831.txt:853
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True
    - ReservEntry."Quantity (Base)" := ReservationMgt.MatchSurplus(ReservEntry,SurplusEntry,                 ReservEntry."Quantity (Base)",NOT ReservEntry.Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 849)
      - Upstream ReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = True -> IF (SurplusEntry."Entry No." <> 0) = True
    - ReservEntry."Quantity (Base)" := ReservationMgt.MatchSurplus(ReservEntry,SurplusEntry,                 ReservEntry."Quantity (Base)",NOT ReservEntry.Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 849)
      - Upstream ReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (ReservEntry.GET(TempReservEntry."Entry No.",TempReservEntry.Positive)) = True -> IF (ReservEntry."Reservation Status" = ReservEntry."Reservation Status"::Surplus) = False -> IF (SurplusEntry."Entry No." <> 0) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempReservEntry.INSERT
- Source: Codeunit99000831.txt:860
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
- Source: Codeunit99000845.txt:1856
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ForReqLine -> Table 246 (Requisition Line).Ref. Order Type [Field 99000905, Option]
- Option member: Ref. Order Type::Transfer - resolved; allowed values: [, Purchase, Prod. Order, Transfer, Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE, ForReqLine."Ref. Order Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DeleteAll
- Source: Codeunit99000845.txt:1865
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True
    - Unresolved incoming values: DeleteAll
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False
    - Unresolved incoming values: DeleteAll
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planning Line Origin" <> ForReqLine."Planning Line Origin"::" ")) OR            (CalcReservEntry."Source Type" = DATABASE::"Planning Component")
- Source: Codeunit99000845.txt:1866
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
- Source: Codeunit99000845.txt:1871
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True
    - Unresolved incoming values: CalcReservEntry2, CalcReservEntry4
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry4.FINDFIRST
- Source: Codeunit99000845.txt:1872
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True
    - Unresolved incoming values: CalcReservEntry4.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: Codeunit99000845.txt:1875
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = True -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
  - Incoming path 2: IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND           (ForReqLine."Ref. Ord…) = False -> IF (DeleteAll) = True -> IF (((CalcReservEntry."Source Type" = DATABASE::"Requisition Line") AND             (ForReqLine."Planni…) = True -> IF (TrackingMgt.DerivePlanningFilter(CalcReservEntry2,CalcReservEntry4)) = True -> IF (CalcReservEntry4.FINDFIRST) = True
    - Unresolved incoming values: CalcReservEntry4.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalcReservEntry4.ISEMPTY
- Source: Codeunit99000845.txt:1881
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
- Source: Codeunit99000845.txt:1885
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
- Source: Codeunit99000845.txt:203
- Table field references:
  - NewPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewPurchLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetSalesLine

IF condition: NewSalesLine.Type = NewSalesLine.Type::Item
- Source: Codeunit99000845.txt:134
- Table field references:
  - NewSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewSalesLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.RegisterItemTrackingLines

IF condition: NOT CalledFromSynchWhseItemTrkg
- Source: Page6510.txt:2018
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalledFromSynchWhseItemTrkg
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempSpecification.FIND('-')
- Source: Page6510.txt:2020
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Page6510.txt:2032
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsCorrection
- Source: Page6510.txt:2033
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
- Source: Page6510.txt:2050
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
- Source: Page6510.txt:2061
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - Incoming path 2: IF (NOT CalledFromSynchWhseItemTrkg) = False -> IF (NOT TempSpecification.FIND('-')) = True -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - Incoming path 3: IF (NOT CalledFromSynchWhseItemTrkg) = True -> IF (NOT TempSpecification.FIND('-')) = False -> IF (FIND('-')) = True -> IF (IsCorrection) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UpdateUndefinedQty
- Source: Page6510.txt:2070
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
- Source: Page6510.txt:2077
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
- Source: Table111.txt:628
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePicking

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:495
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequirePutaway

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:511
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: Table37.txt:4901
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.UpdateWithWarehouseShip

IF condition: Type = Type::Item
- Source: Table37.txt:4265
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Table37.txt:4266
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireShipment("Location Code")
- Source: Table37.txt:4268
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" IN ["Document Type"::Quote,"Document Type"::Order]) AND (Quantity >= 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireReceive("Location Code")
- Source: Table37.txt:4273
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" IN ["Document Type"::Quote,"Document Type"::Order]) AND (Quantity < 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireReceive("Location Code")
- Source: Table37.txt:4278
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" = "Document Type"::"Return Order") AND (Quantity >= 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.RequireShipment("Location Code")
- Source: Table37.txt:4283
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Type = Type::Item) = True -> CASE TRUE IN (("Document Type" = "Document Type"::"Return Order") AND (Quantity < 0))
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 39.Signed

CASE condition: "Document Type"
- Source: Table39.txt:3363
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6520.GetItemTrackingCode

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit6520.txt:800
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTrackingCode.GET(Item."Item Tracking Code")
- Source: Codeunit6520.txt:801
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Item Tracking Code" <> '') = True
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateRevPurchLineAmount

IF condition: (OrgQtyBase = 0) OR (PurchLine.Quantity = 0)
- Source: Codeunit6620.txt:4099
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OrgQtyBase, PurchLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6620.UpdateRevSalesLineAmount

IF condition: (OrgQtyBase = 0) OR (SalesLine.Quantity = 0)
- Source: Codeunit6620.txt:4059
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OrgQtyBase, SalesLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000778.DerivePlanningFilter

IF condition: FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")
- Source: Codeunit99000778.txt:868
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterPlanningComponent.GET(FromReservEntry.GETFILTER("Source ID"),FromReservEntry.GETFILTER("Source Batch Name"),                FilterPlanningComponent."Worksheet Line No.",FilterPlanningComponent."Line No.")
- Source: Codeunit99000778.txt:872
- Table field references:
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Worksheet Line No. [Field 3, Integer]
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Line No. [Field 5, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True
    - Unresolved incoming values: FilterPlanningComponent."Worksheet Line No.", FilterPlanningComponent."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FilterPlanningComponent."Ref. Order Type"
- Source: Codeunit99000778.txt:883
- Table field references:
  - FilterPlanningComponent -> Table 99000829 (Planning Component).Ref. Order Type [Field 46, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")
- Source: Codeunit99000778.txt:894
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterReqLine.GET(FromReservEntry.GETFILTER("Source ID"),                  FromReservEntry.GETFILTER("Source Batch Name"),FilterReqLine."Line No.")
- Source: Codeunit99000778.txt:896
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Line No. [Field 3, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = False -> IF (FromReservEntry.GETFILTER("Source Type") = GETFILTER("Source Type")) = True
    - Unresolved incoming values: FilterReqLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FilterReqLine."Action Message" > FilterReqLine."Action Message"::New
- Source: Codeunit99000778.txt:900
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
- Source: Codeunit99000778.txt:904
- Table field references:
  - FilterReqLine -> Table 246 (Requisition Line).Ref. Order Type [Field 99000905, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit99000831.txt:883
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoTrack

IF condition: CalcReservEntry."Item No." = ''
- Source: Codeunit99000845.txt:2592
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment"
- Source: Codeunit99000845.txt:2596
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
- Source: Codeunit99000845.txt:2599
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
- Source: Codeunit99000845.txt:2600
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
- Source: Codeunit99000845.txt:2603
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
- Source: Codeunit99000845.txt:2605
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
- Source: Codeunit99000845.txt:2612
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 2: IF (CalcReservEntry."Item No." = '') = False -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - Incoming path 3: IF (CalcReservEntry."Item No." = '') = True -> IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True
    - QtyToTrack := CreateReservEntry.SignFactor(CalcReservEntry) * TotalQty - QuantityTracked(CalcReservEntry) (source line 2610)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream TotalQty has no tracked assignment on this path
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToTrack <> 0
- Source: Codeunit99000845.txt:2620
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: IF ((Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) OR ForSalesLine."Drop Shipment") = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (NOT (CalcReservEntry."Source Subtype" IN [1,5])) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Subtype" = 0) = True -> IF (QtyToTrack = 0) = True
    - QtyToTrack := MatchSurplus(CalcReservEntry,SurplusEntry,QtyToTrack,Positive,AvailabilityDate,Item."Order Tracking Policy") (source line 2617)
      - Upstream CalcReservEntry has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentBindingIsSet
- Source: Codeunit99000845.txt:2621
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
- Source: Codeunit99000845.txt:2625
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
- Source: Codeunit99000845.txt:3681
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Location Code [Field 3, Code10]
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive, CalcReservEntry."Location Code", Location."Bin Mandatory", Location."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.DeleteReservEntries2

IF condition: ReservEntry.ISEMPTY
- Source: Codeunit99000845.txt:1914
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)
- Source: Codeunit99000845.txt:1928
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
  - Incoming path 2: IF (ReservEntry.ISEMPTY) = False
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE, DownToQuantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")
- Source: Codeunit99000845.txt:1929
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
- Source: Codeunit99000845.txt:1933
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
- Source: Codeunit99000845.txt:1935
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))
- Source: Codeunit99000845.txt:1943
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match)
    - Unresolved incoming values: CurrentSerialNo, CurrentLotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)
- Source: Codeunit99000845.txt:1945
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = False -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = False -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True
    - QtyToReleaseForLotSN := QuantityTracked2(ReservEntry) (source line 1944)
      - Upstream ReservEntry has no tracked assignment on this path
    - Unresolved incoming values: CurrentQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * QtyTracked * DownToQuantity < 0
- Source: Codeunit99000845.txt:1956
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None)
    - QtyTracked := QuantityTracked(ReservEntry) (source line 1924)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 1930)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
    - Unresolved incoming values: SignFactor
  - Incoming path 2: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 1946
    - Unresolved incoming values: SignFactor, QtyTracked
  - Incoming path 3: IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 1944
    - Unresolved incoming values: SignFactor, QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyTracked) < ABS(DownToQuantity)
- Source: Codeunit99000845.txt:1959
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - QtyTracked := QuantityTracked(ReservEntry) (source line 1924)
      - Upstream ReservEntry has no tracked assignment on this path
    - DownToQuantity := DownToQuantity - ReqLine."Original Quantity" (source line 1930)
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
      - Upstream ReqLine."Original Quantity" has no tracked assignment on this path
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned CurrentQty at line 1946
    - Unresolved incoming values: QtyTracked
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = False
    - DownToQuantity := (QtyTracked - QtyToReleaseForLotSN) * SignFactor (source line 1947)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on QtyToReleaseForLotSN assigned QuantityTracked2(ReservEntry) at line 1944
    - Unresolved incoming values: QtyTracked
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDSET AND (QtyToRelease <> 0)
- Source: Codeunit99000845.txt:1966
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.ISEMPTY) = True -> IF ((ReservEntry."Source Type" = DATABASE::"Requisition Line") AND (DownToQuantity <> 0)) = True -> IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::None) -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Depends on QtyTracked assigned QuantityTracked(ReservEntry) at line 1924
      - Depends on DownToQuantity assigned DownToQuantity - ReqLine."Original Quantity" at line 1930
  - Incoming path 2: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = True -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 1947
  - Incoming path 3: IF (ReqLine.GET(ReservEntry."Source ID",ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) = True -> IF (ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking") = True -> CASE ItemTrackingHandling IN (ItemTrackingHandling::Match) -> IF (NOT ((CurrentSerialNo = '') AND (CurrentLotNo = ''))) = True -> IF (ABS(QtyToReleaseForLotSN) > ABS(CurrentQty)) = False -> IF (SignFactor * QtyTracked * DownToQuantity < 0) = True
    - QtyToRelease := QtyTracked - (DownToQuantity * SignFactor) (source line 1962)
      - Upstream QtyTracked has no tracked assignment on this path
      - Depends on DownToQuantity assigned (QtyTracked - QtyToReleaseForLotSN) * SignFactor at line 1947
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Status
- Source: Codeunit99000845.txt:1967
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ABS(ReservEntry."Quantity (Base)") <= ABS(QtyToRelease)) OR DeleteAll
- Source: Codeunit99000845.txt:1985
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
- Source: Codeunit99000845.txt:1989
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
- Source: Codeunit99000845.txt:2009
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
- Source: Codeunit99000845.txt:2010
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
- Source: Codeunit99000845.txt:2019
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
- Source: Codeunit99000845.txt:2020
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
- Source: Codeunit99000845.txt:2029
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 2: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - Incoming path 3: CASE 
    - QtyToRelease := -MatchSurplus(CalcReservEntry4,SurplusEntry,-QtyToRelease,                             CalcReservEntry4."Quantity (Base)" < 0,AvailabilityDate,Item."Order Tracking Policy") (source line 2025)
      - Upstream CalcReservEntry4 has no tracked assignment on this path
      - Upstream SurplusEntry has no tracked assignment on this path
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::"Tracking & Action Msg."
- Source: Codeunit99000845.txt:2032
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
- Source: Codeunit99000845.txt:2038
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
- Source: Codeunit99000845.txt:2042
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
- Source: Codeunit99000845.txt:2051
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
- Source: Codeunit99000845.txt:2057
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
- Source: Codeunit99000845.txt:2060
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
- Source: Codeunit99000845.txt:2063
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
- Source: Codeunit99000845.txt:3043
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Item No.", Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit99000845.txt:3045
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Item No." <> Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceAsmHeaderValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2952
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2954
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceAsmLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2967
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2969
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceItemJnlLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2888
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2890
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceItemLedgEntryValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2828
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2830
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceJobJnlLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2903
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2905
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceJobPlanningLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:3031
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:3033
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourcePlanningCompValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2984
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2986
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceProdOrderCompValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2937
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2939
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceProdOrderLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2918
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2920
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourcePurchLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2873
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2875
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceReqLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2858
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2860
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceSalesLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2843
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:2845
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceServLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:3014
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:3016
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetSourceTransLineValue

IF condition: SetAsCurrent
- Source: Codeunit99000845.txt:2999
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetAsCurrent
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReturnOption
- Source: Codeunit99000845.txt:3001
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.MatchSurplus

IF condition: QtyToTrack = 0
- Source: Codeunit99000845.txt:2640
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToTrack
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SearchForSupply
- Source: Codeunit99000845.txt:2651
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True
    - Unresolved incoming values: SearchForSupply
  - Incoming path 2: IF (QtyToTrack = 0) = False
    - Unresolved incoming values: SearchForSupply
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(ReservEntry,SearchForSupply,0)
- Source: Codeunit99000845.txt:2664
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
- Source: Codeunit99000845.txt:2666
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
- Source: Codeunit99000845.txt:2668
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 2653)
  - Incoming path 2: IF (QtyToTrack = 0) = False -> IF (SearchForSupply) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '+' (source line 2653)
  - Incoming path 3: IF (QtyToTrack = 0) = True -> IF (SearchForSupply) = False -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,0)) = True -> IF (FieldFilterNeeded2(ReservEntry,SearchForSupply,1)) = True
    - Search := '-' (source line 2659)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SurplusEntry."Quantity (Base)") <= ABS(QtyToTrack)
- Source: Codeunit99000845.txt:2671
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
- Source: Codeunit99000845.txt:2678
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
- Source: Codeunit99000845.txt:2684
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
- Source: Page6510.txt:1111
- Table field references:
  - TrackingLine -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingLine."Quantity (Base)", SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceQuantityArray[1] < 0
- Source: Page6510.txt:1112
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingLine."Quantity (Base)" * SourceQuantityArray[1] < 0) = True
    - Unresolved incoming values: SourceQuantityArray
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.SetSource

IF condition: ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecification."Source Subtype") AND NOT (FormRunMode = FormRunMode::"Drop Shipment")
- Source: Page6510.txt:782
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::"Combined Ship/Rcpt"
- Source: Page6510.txt:796
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False
    - Unresolved incoming values: FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",            TrackingSpecification."Source Subtype",            TrackingSpecification."Source ID",            TrackingSpecification."Source Prod. Order …
- Source: Page6510.txt:798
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
- Source: Page6510.txt:818
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 814)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 814)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = False -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",           …) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 814)
      - Upstream ReservEntry has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> FormRunMode::Transfer) AND          (TrackingSpecification."Source Subtype" = 1)
- Source: Page6510.txt:845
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
- Source: Page6510.txt:873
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
- Source: Page6510.txt:880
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
- Source: Page6510.txt:884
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
- Source: Page6510.txt:885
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
- Source: Page6510.txt:891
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
- Source: Page6510.txt:892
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
- Source: Page6510.txt:896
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
- Source: Page6510.txt:903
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
- Source: Page6510.txt:2083
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentSourceRowID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SecondSourceRowID = ''
- Source: Page6510.txt:2085
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentSourceRowID = '') = True
    - Unresolved incoming values: SecondSourceRowID
  - Incoming path 2: IF (CurrentSourceRowID = '') = False
    - Unresolved incoming values: SecondSourceRowID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.UpdateUndefinedQty

IF condition: ProdOrderLineHandling
- Source: Page6510.txt:1136
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdOrderLineHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.WriteToDatabase

IF condition: CurrentFormIsOpen
- Source: Page6510.txt:1239
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrentFormIsOpen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Order Tracking Policy" = Item."Order Tracking Policy"::None
- Source: Page6510.txt:1243
- Table field references:
  - Item -> Table 27 (Item).Order Tracking Policy [Field 99000773, Option]
- Option member: Order Tracking Policy::None - resolved; allowed values: None, Tracking Only, Tracking & Action Msg.
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True
    - Unresolved incoming values: Item."Order Tracking Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineDelete.FIND('-')
- Source: Page6510.txt:1254
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i MOD 100 = 0
- Source: Page6510.txt:1257
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> IF (TempItemTrackLineDelete.FIND('-')) = True
    - Unresolved incoming values: i
  - Incoming path 2: IF (CurrentFormIsOpen) = True -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = False -> IF (TempItemTrackLineDelete.FIND('-')) = True
    - Unresolved incoming values: i
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")
- Source: Page6510.txt:1260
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
- Source: Page6510.txt:1272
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
- Source: Page6510.txt:1274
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
- Source: Page6510.txt:1281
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
- Source: Page6510.txt:1286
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
- Source: Page6510.txt:1298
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
- Source: Page6510.txt:1303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True
  - Incoming path 2: IF (i MOD 100 = 0) = True -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True
  - Incoming path 3: IF (i MOD 100 = 0) = False -> IF (TempItemTrackLineModify.GET(TempItemTrackLineDelete."Entry No.")) = True -> IF (((ModifyLoop = 1) AND Decrease) OR ((ModifyLoop = 2) AND NOT Decrease)) = True -> IF ((xTempItemTrackingLine."Serial No." <> TempItemTrackLineModify."Serial No.") OR                    …) = True -> IF ((TempItemTrackLineInsert."Quantity (Base)" <> TempItemTrackLineInsert."Qty. to Handle (Base)") OR  …) = True -> IF (i MOD 100 = 0) = True
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: i MOD 100 = 0
- Source: Page6510.txt:1306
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
- Source: Page6510.txt:1308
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
- Source: Page6510.txt:1310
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
- Source: Page6510.txt:1311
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
- Source: Page6510.txt:1313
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
- Source: Page6510.txt:1326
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
- Source: Page6510.txt:1339
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE  -> IF (Item."Order Tracking Policy" = Item."Order Tracking Policy"::None) = True -> CASE 
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Page6510.txt:1343
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegisterChange(xTempItemTrackingLine,Rec,ChangeType::Modify,FALSE)
- Source: Page6510.txt:1344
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
- Source: Page6510.txt:1360
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (FIND('-')) = True -> IF (RegisterChange(xTempItemTrackingLine,Rec,ChangeType::Modify,FALSE)) = True -> CASE  -> CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 99 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT BlockCommit
- Source: Page6510.txt:1375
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
- Source: Table14.txt:503
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.RequireShipment

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:487
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.SetDefaultQuantity

IF condition: SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank
- Source: Table37.txt:4761
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Default Quantity to Ship [Field 36, Option]
- Option member: Default Quantity to Ship::Blank - resolved; allowed values: Remainder, Blank
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesSetup."Default Quantity to Ship"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)
- Source: Table37.txt:4762
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Return Order"
- Source: Table37.txt:4768
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank) = True -> IF (("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)) = True
  - Incoming path 2: IF (SalesSetup."Default Quantity to Ship" = SalesSetup."Default Quantity to Ship"::Blank) = True -> IF (("Document Type" = "Document Type"::Order) OR ("Document Type" = "Document Type"::Quote)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.SignedXX

CASE condition: "Document Type"
- Source: Table37.txt:3421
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

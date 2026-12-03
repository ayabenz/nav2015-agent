# NAV Business Process: Codeunit 7307

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 7307`
- Maximum call depth: `2`
- Procedures discovered: `115`
- CALL edges: `157`
- Procedures with condition analysis: `115`
- Table metadata loaded: `139`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 115 |
| Call edges | 157 |
| Tables referenced | 177 |
| Unresolved call targets | 1 |
| Table usage READ | 2315 |
| Table usage REF | 277 |
| Table usage RELATION | 346 |
| Table usage SOURCE | 2 |
| Table usage VAR | 1077 |
| Table usage WRITE | 228 |
| Source effect commit | 3 |
| Source effect error | 21 |
| Source effect exit | 101 |
| Source effect message | 3 |
| Source effect record_calculation | 15 |
| Source effect record_filter | 290 |
| Source effect record_lookup | 60 |
| Source effect record_validation | 35 |
| Source effect record_write | 60 |

## 3. Procedure call paths

### Codeunit 7307.CalcBreakBulkQtyToPlace

- Depth: 0
- Call path: Codeunit 7307.CalcBreakBulkQtyToPlace
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 14 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949994-2949997` — `WITH TempBinContentBuffer DO BEGIN
        BreakBulkWhseActivLine.SETCURRENTKEY(
          "Item No.","Bin Code","Location Code","Action Type","Variant Code",
          "Unit of Measure Code","Breakbulk No.","Activity Type","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949998` — `BreakBulkWhseActivLine.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949999` — `BreakBulkWhseActivLine.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950000` — `BreakBulkWhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950001` — `BreakBulkWhseActivLine.SETRANGE("Action Type",BreakBulkWhseActivLine."Action Type"::Place);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950002` — `BreakBulkWhseActivLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950003` — `BreakBulkWhseActivLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950004` — `BreakBulkWhseActivLine.SETFILTER("Breakbulk No.",'<>0');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950005` — `BreakBulkWhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950006` — `BreakBulkWhseActivLine.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950007` — `BreakBulkWhseActivLine.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950008` — `BreakBulkWhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950014` — `EXIT(QtyBase);`

---

### Codeunit 7307.CalcQtyAvailToInsertBase

- Depth: 0
- Call path: Codeunit 7307.CalcQtyAvailToInsertBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 1 |

**Source-level effects by branch**

- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950389` — `WhseItemTrkgLine.CALCSUMS(WhseItemTrkgLine."Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950390` — `EXIT(SourceLineQtyBase(WhseActivLine) - WhseItemTrkgLine."Quantity (Base)");`

---

### Codeunit 7307.CalcQtyAvailToRegisterBase

- Depth: 0
- Call path: Codeunit 7307.CalcQtyAvailToRegisterBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950283` — `WhseItemTrkgLine.SETRANGE("Serial No.",WhseActivLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950284` — `WhseItemTrkgLine.SETRANGE("Lot No.",WhseActivLine."Lot No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950290` — `EXIT(WhseItemTrkgLine2."Quantity (Base)" - WhseItemTrkgLine2."Qty. Registered (Base)");`

---

### Codeunit 7307.CalcQtyPickedNotShipped

- Depth: 0
- Call path: Codeunit 7307.CalcQtyPickedNotShipped
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 11 |
| Table 5773 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950663-2950664` — `WITH WhseActivLine DO BEGIN
        ReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950665` — `ReservEntry.SETCURRENTKEY("Item No.","Variant Code","Location Code","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950666` — `ReservEntry.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950667` — `ReservEntry.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950668` — `ReservEntry.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950669` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Surplus);`
- **record_filter** — IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950672` — `ReservEntry.SETRANGE("Serial No.","Serial No.")`
- **record_filter** — IF (SNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950674` — `ReservEntry.SETFILTER("Serial No.",'%1|%2',"Serial No.",'');`
- **record_filter** — IF (LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950677` — `ReservEntry.SETRANGE("Lot No.","Lot No.")`
- **record_filter** — IF (LNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950679` — `ReservEntry.SETFILTER("Lot No.",'%1|%2',"Lot No.",'');`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950694` — `RegWhseActivLine.SETRANGE("Activity Type","Activity Type");`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950695` — `RegWhseActivLine.SETRANGE("No.","No.");`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950696` — `RegWhseActivLine.SETRANGE("Line No.","Line No.");`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950697` — `RegWhseActivLine.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950698` — `RegWhseActivLine.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — IF (SNRequired OR LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950699` — `RegWhseActivLine.SETRANGE("Bin Code","Bin Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950709` — `EXIT(QtyBasePicked);`

---

### Codeunit 7307.CalcTotalAvailQtyToPick

- Depth: 0
- Call path: Codeunit 7307.CalcTotalAvailQtyToPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 31

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 9 |
| Table 32 | READ | 10 |
| Table 7312 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950549` — `Item.SETRANGE("Location Filter","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950550` — `Item.SETRANGE("Variant Filter","Variant Code");`
- **record_filter** — IF ("Lot No." <> '') THEN → IF (LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950553` — `Item.SETRANGE("Lot No. Filter","Lot No.")`
- **record_filter** — IF ("Lot No." <> '') THEN → IF (LNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950555` — `Item.SETFILTER("Lot No. Filter",'%1|%2',"Lot No.",'')`
- **record_filter** — IF ("Lot No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950557` — `Item.SETRANGE("Lot No. Filter");`
- **record_filter** — IF ("Serial No." <> '') THEN → IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950560` — `Item.SETRANGE("Serial No. Filter","Serial No.")`
- **record_filter** — IF ("Serial No." <> '') THEN → IF (SNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950562` — `Item.SETFILTER("Serial No. Filter",'%1|%2',"Serial No.",'');`
- **record_filter** — IF ("Serial No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950564` — `Item.SETRANGE("Serial No. Filter");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950565` — `Item.CALCFIELDS("Reserved Qty. on Inventory");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950570` — `WhseEntry.SETCURRENTKEY("Item No.","Location Code","Variant Code","Bin Type Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950571` — `WhseEntry.SETRANGE("Item No.","Item No.");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950572` — `WhseEntry.SETRANGE("Location Code","Location Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950573` — `WhseEntry.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN → IF ("Lot No." <> '') THEN → IF (LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950576` — `WhseEntry.SETRANGE("Lot No.","Lot No.")`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN → IF ("Lot No." <> '') THEN → IF (LNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950578` — `WhseEntry.SETFILTER("Lot No.",'%1|%2',"Lot No.",'');`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN → IF ("Serial No." <> '') THEN → IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950581` — `WhseEntry.SETRANGE("Serial No.","Serial No.")`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN → IF ("Serial No." <> '') THEN → IF (SNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950583` — `WhseEntry.SETFILTER("Serial No.",'%1|%2',"Serial No.",'');`
- **record_calculation** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950584` — `WhseEntry.CALCSUMS("Qty. (Base)");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950587` — `WhseEntry.SETFILTER("Bin Type Code",'<>%1',CreatePick.GetBinTypeFilter(0));`
- **record_calculation** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950588` — `WhseEntry.CALCSUMS("Qty. (Base)");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950620-2950621` — `ItemLedgEntry.SETCURRENTKEY(
            "Item No.",Open,"Variant Code",Positive,"Location Code","Posting Date","Expiration Date","Lot No.","Serial No.");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950622` — `ItemLedgEntry.SETRANGE("Item No.","Item No.");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950623` — `ItemLedgEntry.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950624` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950625` — `ItemLedgEntry.SETRANGE("Location Code","Location Code");`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE → IF (SNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950628` — `ItemLedgEntry.SETRANGE("Serial No.","Serial No.")`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE → IF (SNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950630` — `ItemLedgEntry.SETFILTER("Serial No.",'%1|%2',"Serial No.",'');`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE → IF (LNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950633` — `ItemLedgEntry.SETRANGE("Lot No.","Lot No.")`
- **record_filter** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE → IF (LNRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950635` — `ItemLedgEntry.SETFILTER("Lot No.",'%1|%2',"Lot No.",'');`
- **record_calculation** — IF (Location."Directed Put-away and Pick" OR
           ("Activity Type" = "Activity Type"::"Invt. Movement")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950637` — `ItemLedgEntry.CALCSUMS("Remaining Quantity");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950653` — `EXIT(TotalAvailQtyBase);`

---

### Codeunit 7307.CheckBin

- Depth: 0
- Call path: Codeunit 7307.CheckBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949936` — `Bin.GET("Location Code","Bin Code");`

---

### Codeunit 7307.CheckBinContent

- Depth: 0
- Call path: Codeunit 7307.CheckBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949960-2949964` — `REPEAT
            IF "Qty. to Handle (Base)" < 0 THEN BEGIN
              BinContent.GET(
                "Location Code","Bin Code",
                "Item No.","Variant Code","Unit of Measure Code");`
- **record_filter** — IF (WhseLNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949967` — `BinContent.SETRANGE("Lot No. Filter","Lot No.");`
- **record_filter** — IF (WhseSNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949969` — `BinContent.SETRANGE("Serial No. Filter","Serial No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949983` — `Bin.GET("Location Code","Bin Code");`

---

### Codeunit 7307.CheckItemTrackingInfoBlocked

- Depth: 0
- Call path: Codeunit 7307.CheckItemTrackingInfoBlocked
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6504 | READ | 1 |
| Table 6505 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((SerialNo = '') AND (LotNo = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950787` — `EXIT;`
- **record_validation** — IF (SerialNo <> '') THEN → IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950791` — `SerialNoInfo.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (LotNo <> '') THEN → IF (LotNoInfo.GET(ItemNo,VariantCode,LotNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950795` — `LotNoInfo.TESTFIELD(Blocked,FALSE);`

---

### Codeunit 7307.CheckLines

- Depth: 0
- Call path: Codeunit 7307.CheckLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 18 | READ | 1 |
| Table 5767 | READ | 2 |
| Table 7330 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950818-2950819` — `WITH WhseActivHeader DO BEGIN
        TempBinContentBuffer.DELETEALL;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950826` — `WhseActivLine.TESTFIELD("Item No.");`
- **record_validation** — IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND
               (WhseActivLine."Destination Type" = WhseActivLine."Destination Type"::Customer)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950830` — `WhseActivLine.TESTFIELD("Destination No.");`
- **record_lookup** — IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND
               (WhseActivLine."Destination Type" = WhseActivLine."Destination Type"::Customer)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950831` — `Cust.GET(WhseActivLine."Destination No.");`
- **record_validation** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950835` — `WhseActivLine.TESTFIELD("Unit of Measure Code");`
- **record_validation** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950836` — `WhseActivLine.TESTFIELD("Bin Code");`
- **commit** — IF ("Registering No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950859` — `COMMIT;`

---

### Codeunit 7307.CheckWhseItemTrkgLine

- Depth: 0
- Call path: Codeunit 7307.CheckWhseItemTrkgLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 32

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (NOT
         ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR
          (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement"))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950049` — `EXIT;`
- **record_write** — IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950055` — `TempWhseActivLine.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950058` — `TempWhseActivLine.SETCURRENTKEY("Item No.");`
- **record_filter** — IF (TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950060-2950061` — `REPEAT
          TempWhseActivLine.SETRANGE("Item No.",TempWhseActivLine."Item No.");`
- **record_validation** — IF (WhseSNRequired OR WhseLNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950064-2950066` — `REPEAT
              IF WhseSNRequired THEN BEGIN
                TempWhseActivLine.TESTFIELD("Serial No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950067` — `TempWhseActivLine.TESTFIELD("Qty. (Base)",1);`
- **record_validation** — IF (WhseLNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950070` — `TempWhseActivLine.TESTFIELD("Lot No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950073` — `TempWhseActivLine.FIND('+');`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950074` — `TempWhseActivLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950076` — `TempWhseActivLine.SETRANGE("Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950079` — `TempWhseActivLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950080-2950081` — `TempWhseActivLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950082` — `TempWhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950087` — `TempWhseActivLine.SETRANGE("Source Type",TempWhseActivLine."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950088` — `TempWhseActivLine.SETRANGE("Source Subtype",TempWhseActivLine."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950089` — `TempWhseActivLine.SETRANGE("Source No.",TempWhseActivLine."Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950090` — `TempWhseActivLine.SETRANGE("Source Line No.",TempWhseActivLine."Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950091` — `TempWhseActivLine.SETRANGE("Source Subline No.",TempWhseActivLine."Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950092-2950094` — `REPEAT
            // Per Lot/SN
            TempWhseActivLine.SETRANGE("Item No.",TempWhseActivLine."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950096` — `TempWhseActivLine.SETRANGE("Serial No.",TempWhseActivLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950097` — `TempWhseActivLine.SETRANGE("Lot No.",TempWhseActivLine."Lot No.");`
- **error** — IF (QtyAvailToInsertBase < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950107` — `ERROR(Text004);`
- **error** — IF (TempWhseActivLine."Serial No." <> '') THEN → IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950111` — `ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Serial No."),TempWhseActivLine."Serial No.");`
- **error** — IF (TempWhseActivLine."Lot No." <> '') THEN → IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950114` — `ERROR(Text005,TempWhseActivLine.FIELDCAPTION("Lot No."),TempWhseActivLine."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950117` — `TempWhseActivLine.SETRANGE("Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950118` — `TempWhseActivLine.SETRANGE("Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950119` — `TempWhseActivLine.SETRANGE("Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950122` — `TempWhseActivLine.SETRANGE("Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950123` — `TempWhseActivLine.SETRANGE("Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950124` — `TempWhseActivLine.SETRANGE("Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950125` — `TempWhseActivLine.SETRANGE("Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950126` — `TempWhseActivLine.SETRANGE("Source Subline No.");`

---

### Codeunit 7307.Code

- Depth: 0
- Call path: Codeunit 7307.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 23

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |
| Table 5767 | READ | 18 |
| Table 5767 | WRITE | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949281-2949282` — `WITH WhseActivHeader DO BEGIN
        WhseActivLine.SETRANGE("Activity Type",WhseActivLine."Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949283` — `WhseActivLine.SETRANGE("No.",WhseActivLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949284` — `WhseActivLine.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **error** — IF (NOT WhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949286` — `ERROR(Text003);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949300` — `SourceCodeSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949315-2949316` — `WhseActivLine.SETCURRENTKEY(
          "Activity Type","No.","Whse. Document Type","Whse. Document No.");`
- **record_write** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949322` — `WhseActivLine.DELETE`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949326` — `WhseActivLine.VALIDATE("Qty. Outstanding",QtyDiff);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949329` — `WhseActivLine.VALIDATE("Qty. to Handle",QtyDiff);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE → IF (HideDialog) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949333` — `WhseActivLine.VALIDATE("Qty. to Handle",0);`
- **record_validation** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949334-2949335` — `WhseActivLine.VALIDATE(
                "Qty. Handled",WhseActivLine.Quantity - WhseActivLine."Qty. Outstanding");`
- **record_write** — IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949336` — `WhseActivLine.MODIFY;`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949359` — `WhseActivLine.RESET;`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949360-2949361` — `WhseActivLine.SETCURRENTKEY(
            "Activity Type","No.","Whse. Document Type","Whse. Document No.");`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949362` — `WhseActivLine.SETRANGE("Activity Type",Type);`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949363` — `WhseActivLine.SETRANGE("No.","No.");`
- **record_write** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949371` — `OldWhseActivLine.DELETE;`
- **record_write** — IF (LineCount = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949377` — `OldWhseActivLine.DELETE;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949379` — `WhseActivLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949380` — `WhseActivLine.SETRANGE("Activity Type",Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949381` — `WhseActivLine.SETRANGE("No.","No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949382` — `WhseActivLine.SETFILTER("Qty. Outstanding",'<>%1',0);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949394` — `COMMIT;`

---

### Codeunit 7307.CreateRegActivHeader

- Depth: 0
- Call path: Codeunit 7307.CreateRegActivHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | READ | 5 |
| Table 5770 | WRITE | 1 |
| Table 5772 | WRITE | 1 |
| Table 7344 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949507` — `RegisteredInvtMovementHdr.INSERT;`
- **record_write** — IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949546` — `RegisteredWhseActivHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949553` — `WhseCommentLine.SETRANGE("Table Name",TableNameFrom);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949554` — `WhseCommentLine.SETRANGE(Type,WhseActivHeader.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949555` — `WhseCommentLine.SETRANGE("No.",WhseActivHeader."No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949565` — `WhseCommentLine2.INSERT;`

---

### Codeunit 7307.CreateRegActivLine

- Depth: 0
- Call path: Codeunit 7307.CreateRegActivLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5773 | WRITE | 1 |
| Table 7345 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949575` — `RegisteredInvtMovementLine.VALIDATE(Quantity,WhseActivLine."Qty. to Handle");`
- **record_write** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949576` — `RegisteredInvtMovementLine.INSERT;`
- **record_write** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949584` — `RegisteredWhseActivLine.INSERT;`

---

### Codeunit 7307.DeleteBinContent

- Depth: 0
- Call path: Codeunit 7307.DeleteBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 2 |
| Table 7302 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950021-2950027` — `WITH WhseActivLine DO
        IF FromBinContent.GET(
             "Location Code","Bin Code","Item No.","Variant Code","Unit of Measure Code")
        THEN
          IF NOT FromBinContent.Fixed THEN BEGIN
            FromBinContent.CALCFIELDS(
              "Quantity (Base)","Positive Adjmt. Qty. (Base)","Put-away Quantity (Base)");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950021-2950027` — `WITH WhseActivLine DO
        IF FromBinContent.GET(
             "Location Code","Bin Code","Item No.","Variant Code","Unit of Measure Code")
        THEN
          IF NOT FromBinContent.Fixed THEN BEGIN
            FromBinContent.CALCFIELDS(
              "Quantity (Base)","Positive Adjmt. Qty. (Base)","Put-away Quantity (Base)");`
- **record_write** — IF ((FromBinContent."Quantity (Base)" = 0) AND
               (FromBinContent."Positive Adjmt. Qty. (Base)" = 0) AND
               (FromBinContent."Put-away Quantity (Base)" - "Qty. Outstanding (Base)" <= 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950032` — `FromBinContent.DELETE;`

---

### Codeunit 7307.EnsureAuthorizationOfSourceDoc

- Depth: 0
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950729-2950732` — `REPEAT
            IF SalesHeader.GET(SalesHeader."Document Type"::Order,"Source No.") THEN
              IF DOPaymentMgt.IsValidPaymentMethod(SalesHeader."Payment Method Code") AND DOPaymentMgt.IsAuthorizationRequired THEN
                DOPaymentMgt.AuthorizeSalesDoc(SalesHeader,0,TRUE);`

---

### Codeunit 7307.GetItem

- Depth: 0
- Call path: Codeunit 7307.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ItemNo <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950715` — `Item.GET(ItemNo);`

---

### Codeunit 7307.GetItemUnitOfMeasure2

- Depth: 0
- Call path: Codeunit 7307.GetItemUnitOfMeasure2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

---

### Codeunit 7307.GetNextTempEntryNo

- Depth: 0
- Call path: Codeunit 7307.GetNextTempEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950893` — `TempTrackingSpecification.RESET;`
- **exit** — IF (TempTrackingSpecification.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950895` — `EXIT(TempTrackingSpecification."Entry No." + 1);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950897` — `EXIT(1);`

---

### Codeunit 7307.InitTempTrackingSpecification

- Depth: 0
- Call path: Codeunit 7307.InitTempTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **record_filter** — IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950260` — `TempTrackingSpecification.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950261` — `TempTrackingSpecification.SETRANGE("Serial No.",WhseActivLine2."Serial No.");`
- **record_filter** — IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950262` — `TempTrackingSpecification.SETRANGE("Lot No.",WhseActivLine2."Lot No.");`
- **record_write** — IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) THEN → IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950265` — `TempTrackingSpecification.MODIFY;`

---

### Codeunit 7307.InsertRegWhseItemTrkgLine

- Depth: 0
- Call path: Codeunit 7307.InsertRegWhseItemTrkgLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 1 |
| Table 6550 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950398` — `WhseItemTrkgLine2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950423` — `WhseItemTrkgLine2.INSERT;`

---

### Codeunit 7307.LocationGet

- Depth: 0
- Call path: Codeunit 7307.LocationGet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode = '') ELSE → IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949875` — `Location.GET(LocationCode);`

---

### Codeunit 7307.PickFinished

- Depth: 0
- Call path: Codeunit 7307.PickFinished
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | READ | 3 |
| Table 5767 | READ | 6 |
| Table 7320 | READ | 2 |
| Table 5767 | WRITE | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950908` — `lRec_WhseActHeader.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950909` — `lRec_WhseActHeader.SETRANGE(Type,par_WhseActLine."Activity Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950910` — `lRec_WhseActHeader.SETRANGE("No.",par_WhseActLine."No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950940` — `lRec_WhseActLine.RESET;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950941` — `lRec_WhseActLine.SETRANGE("Activity Type", Type);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950942` — `lRec_WhseActLine.SETRANGE("No.", "No.");`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950943` — `lRec_WhseActLine.SETRANGE("Action Type", lRec_WhseActLine."Action Type"::Take);`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950944` — `lRec_WhseActLine.SETRANGE(Processed, FALSE);`
- **record_write** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950947` — `lRec_WhseActLine.MODIFY;`
- **record_filter** — IF (lRec_WhseActHeader.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950950` — `lRec_WhseShipmHeader.SETRANGE(lRec_WhseShipmHeader."No.","Shipment/Receipt No.");`
- **record_write** — IF (lRec_WhseActHeader.FINDFIRST) THEN → IF (lRec_WhseShipmHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950958` — `lRec_WhseShipmHeader.MODIFY;`

---

### Codeunit 7307.PickFinishedFromRegisteredPick

- Depth: 0
- Call path: Codeunit 7307.PickFinishedFromRegisteredPick
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5773 | READ | 6 |
| Table 7320 | READ | 2 |
| Table 5773 | WRITE | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950984-2950985` — `WITH par_RegisteredPick DO BEGIN
          lRec_RegWhseActLine.RESET;`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950986` — `lRec_RegWhseActLine.SETRANGE("Activity Type", Type);`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950987` — `lRec_RegWhseActLine.SETRANGE("No.", "No.");`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950988` — `lRec_RegWhseActLine.SETRANGE("Action Type", lRec_RegWhseActLine."Action Type"::Take);`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950989` — `lRec_RegWhseActLine.SETRANGE(Processed, FALSE);`
- **record_write** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950992` — `lRec_RegWhseActLine.MODIFY;`
- **record_filter** — IF (NOT par_RegisteredPick.Finished) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950995` — `lRec_WhseShipmHeader.SETRANGE(lRec_WhseShipmHeader."No.","Shipment/Receipt No.");`
- **record_write** — IF (NOT par_RegisteredPick.Finished) THEN → IF (lRec_WhseShipmHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951000` — `lRec_WhseShipmHeader.MODIFY;`

---

### Codeunit 7307.RegisterWhseItemTrkgLine

- Depth: 0
- Call path: Codeunit 7307.RegisterWhseItemTrkgLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 2 |
| Table 7321 | READ | 1 |
| Table 901 | READ | 2 |
| Table 5407 | REF | 2 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950144` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950148` — `TempTrackingSpecification.RESET;`
- **record_lookup** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN → CASE (WhseDocType2) = WhseActivLine2."Whse. Document Type"::Shipment (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950172` — `WhseShptLine.GET(WhseActivLine2."Whse. Document No.",WhseActivLine2."Whse. Document Line No.");`
- **record_lookup** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN → CASE (WhseDocType2) = WhseActivLine2."Whse. Document Type"::Production (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950177-2950178` — `ProdOrderComp.GET(WhseActivLine2."Source Subtype",WhseActivLine2."Source No.",
                  WhseActivLine2."Source Line No.",WhseActivLine2."Source Subline No.");`
- **record_lookup** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN → CASE (WhseDocType2) = WhseActivLine2."Whse. Document Type"::Assembly (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950183-2950184` — `AssemblyLine.GET(WhseActivLine2."Source Subtype",WhseActivLine2."Source No.",
                  WhseActivLine2."Source Line No.");`
- **record_lookup** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN → IF (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine2."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950193-2950194` — `ProdOrderComp.GET(WhseActivLine2."Source Subtype",WhseActivLine2."Source No.",
                    WhseActivLine2."Source Line No.",WhseActivLine2."Source Subline No.");`
- **record_lookup** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN → IF (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine2."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950199-2950200` — `AssemblyLine.GET(WhseActivLine2."Source Subtype",WhseActivLine2."Source No.",
                    WhseActivLine2."Source Line No.");`
- **record_write** — IF (QtyToRegisterBase > 0) THEN → IF ((WhseActivLine2."Whse. Document Type" IN
            [WhseActivLine2."Whse. Document Type"::Shipment,
             WhseActivLine2."Whse. Document Type"::Production,
             WhseActivLine2."Whse. Document Type"::Assembly]) OR
           ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") AND
            (WhseActivLine2."Source Type" > 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950231` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 7307.RegisterWhseJnlLine

- Depth: 0
- Call path: Codeunit 7307.RegisterWhseJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7307.SetAssigned

- Depth: 0
- Call path: Codeunit 7307.SetAssigned
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951073` — `par_WhseActHeader.MODIFY;`

---

### Codeunit 7307.setFromHH

- Depth: 0
- Call path: Codeunit 7307.setFromHH
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7307.SetPointer

- Depth: 0
- Call path: Codeunit 7307.SetPointer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | REF | 2 |
| Table 7319 | REF | 1 |
| Table 7321 | REF | 1 |
| Table 7326 | REF | 1 |
| Table 7332 | REF | 1 |
| Table 7334 | REF | 1 |
| Table 901 | REF | 1 |

---

### Codeunit 7307.SetPointerFilter

- Depth: 0
- Call path: Codeunit 7307.SetPointerFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950511-2950513` — `WhseItemTrkgLine.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype","Source Batch Name",
        "Source Prod. Order Line","Source Ref. No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950515` — `WhseItemTrkgLine.SETRANGE("Source Type",WhseItemTrkgLine2."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950516` — `WhseItemTrkgLine.SETRANGE("Source Subtype",WhseItemTrkgLine2."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950517` — `WhseItemTrkgLine.SETRANGE("Source ID",WhseItemTrkgLine2."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950518` — `WhseItemTrkgLine.SETRANGE("Source Batch Name",WhseItemTrkgLine2."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950519` — `WhseItemTrkgLine.SETRANGE("Source Prod. Order Line",WhseItemTrkgLine2."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950520` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.",WhseItemTrkgLine2."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950521` — `WhseItemTrkgLine.SETRANGE("Location Code",WhseItemTrkgLine2."Location Code");`

---

### Codeunit 7307.ShowHideDialog

- Depth: 0
- Call path: Codeunit 7307.ShowHideDialog
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7307.SourceLineQtyBase

- Depth: 0
- Call path: Codeunit 7307.SourceLineQtyBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 2 |
| Table 5767 | READ | 8 |
| Table 7319 | READ | 1 |
| Table 7321 | READ | 1 |
| Table 7326 | READ | 1 |
| Table 7332 | READ | 1 |
| Table 7334 | READ | 1 |
| Table 901 | READ | 2 |

**Source-level effects by branch**

- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::Receipt → IF (WhsePostedRcptLine.GET(
               WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950317` — `EXIT(WhsePostedRcptLine."Qty. (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::Shipment → IF (WhseShipmentLine.GET(
               WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950322` — `EXIT(WhseShipmentLine."Qty. (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::"Internal Put-away" → IF (WhseIntPutAwayLine.GET(
               WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950327` — `EXIT(WhseIntPutAwayLine."Qty. (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::"Internal Pick" → IF (WhseIntPickLine.GET(
               WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950332` — `EXIT(WhseIntPickLine."Qty. (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::Production → IF (ProdOrderComponent.GET(
               WhseActivLine."Source Subtype",WhseActivLine."Source No.",
               WhseActivLine."Source Line No.",WhseActivLine."Source Subline No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950338` — `EXIT(ProdOrderComponent."Expected Qty. (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::Assembly → IF (AssemblyLine.GET(
               WhseActivLine."Source Subtype",WhseActivLine."Source No.",
               WhseActivLine."Source Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950344` — `EXIT(AssemblyLine."Quantity (Base)");`
- **exit** — CASE (WhseDocType2) = WhseActivLine."Whse. Document Type"::"Movement Worksheet" → IF (WhseMovementWksh.GET(
               WhseActivLine."Whse. Document No.",WhseActivLine."Source No.",
               WhseActivLine."Location Code",WhseActivLine."Source Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950350` — `EXIT(WhseMovementWksh."Qty. (Base)");`
- **exit** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::"Prod. Consumption" → IF (ProdOrderComponent.GET(
                 WhseActivLine."Source Subtype",WhseActivLine."Source No.",
                 WhseActivLine."Source Line No.",WhseActivLine."Source Subline No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950360` — `EXIT(ProdOrderComponent."Expected Qty. (Base)");`
- **exit** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::"Assembly Consumption" → IF (AssemblyLine.GET(
                 WhseActivLine."Source Subtype",WhseActivLine."Source No.",
                 WhseActivLine."Source Line No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950366` — `EXIT(AssemblyLine."Quantity (Base)");`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950369` — `WhseActivLine2.SETCURRENTKEY("No.","Line No.","Activity Type");`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950370` — `WhseActivLine2.SETRANGE("Activity Type",WhseActivLine."Activity Type");`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950371` — `WhseActivLine2.SETRANGE("No.",WhseActivLine."No.");`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950372` — `WhseActivLine2.SETFILTER("Action Type",'<%1',WhseActivLine2."Action Type"::Place);`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950373` — `WhseActivLine2.SETFILTER("Qty. to Handle (Base)",'<>0');`
- **record_filter** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950374` — `WhseActivLine2.SETRANGE("Breakbulk No.",0);`
- **exit** — IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") THEN → CASE (WhseActivLine."Source Document") = WhseActivLine."Source Document"::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950379` — `EXIT(QtyBase);`

---

### Codeunit 7307.UndoPickFinished

- Depth: 0
- Call path: Codeunit 7307.UndoPickFinished
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5773 | READ | 6 |
| Table 7320 | READ | 2 |
| Table 5773 | WRITE | 1 |
| Table 7320 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951022-2951023` — `WITH par_RegisteredPick DO BEGIN
        lRec_RegWhseActLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951024` — `lRec_RegWhseActLine.SETRANGE("Activity Type", Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951025` — `lRec_RegWhseActLine.SETRANGE("No.", "No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951026` — `lRec_RegWhseActLine.SETRANGE("Action Type", lRec_RegWhseActLine."Action Type"::Take);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951027` — `lRec_RegWhseActLine.SETRANGE(Processed, FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951030` — `lRec_RegWhseActLine.MODIFY;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951033` — `lRec_WhseShipmHeader.SETRANGE(lRec_WhseShipmHeader."No.","Shipment/Receipt No.");`
- **record_write** — IF (lRec_WhseShipmHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2951038` — `lRec_WhseShipmHeader.MODIFY;`

---

### Codeunit 7307.UpdateAssemblyLine

- Depth: 0
- Call path: Codeunit 7307.UpdateAssemblyLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 1 |
| Table 901 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949858` — `AssemblyLine.GET(SourceSubType,SourceNo,SourceLineNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949866` — `AssemblyLine.MODIFY;`

---

### Codeunit 7307.UpdatePostedWhseRcptLine

- Depth: 0
- Call path: Codeunit 7307.UpdatePostedWhseRcptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7318 | READ | 1 |
| Table 7319 | READ | 1 |
| Table 7319 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949775` — `PostedWhseRcptHeader.GET(WhseDocNo);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949777` — `PostedWhseRcptLine.GET(WhseDocNo,WhseDocLineNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949789` — `PostedWhseRcptLine.MODIFY;`

---

### Codeunit 7307.UpdateProdCompLine

- Depth: 0
- Call path: Codeunit 7307.UpdateProdCompLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 1 |
| Table 5407 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949843` — `ProdCompLine.GET(SourceSubType,SourceNo,SourceLineNo,SourceSubLineNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949853` — `ProdCompLine.MODIFY;`

---

### Codeunit 7307.UpdateSourceDocForInvtMovement

- Depth: 0
- Call path: Codeunit 7307.UpdateSourceDocForInvtMovement
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF ((WhseActivityLine."Action Type" = WhseActivityLine."Action Type"::Take) OR
         (WhseActivityLine."Source Document" = WhseActivityLine."Source Document"::" ")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950869` — `EXIT;`

---

### Codeunit 7307.UpdateTempBinContentBuffer

- Depth: 0
- Call path: Codeunit 7307.UpdateTempBinContentBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7330 | READ | 1 |
| Table 7330 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (NOT TempBinContentBuffer.GET("Location Code","Bin Code","Item No.","Variant Code",UOMCode,"Lot No.","Serial No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949909` — `TempBinContentBuffer.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949921` — `TempBinContentBuffer.MODIFY;`

---

### Codeunit 7307.UpdateTempTracking

- Depth: 0
- Call path: Codeunit 7307.UpdateTempTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950757` — `TempTrackingSpecification.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950758` — `TempTrackingSpecification.SETRANGE("Lot No.","Lot No.");`
- **record_write** — IF (TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950773` — `TempTrackingSpecification.INSERT;`
- **record_filter** — IF (TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950775` — `TempTrackingSpecification.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2950778` — `EXIT(Inserted);`

---

### Codeunit 7307.UpdateWhseDocHeader

- Depth: 0
- Call path: Codeunit 7307.UpdateWhseDocHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 31

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5405 | READ | 2 |
| Table 7318 | READ | 1 |
| Table 7319 | READ | 2 |
| Table 7320 | READ | 1 |
| Table 7324 | READ | 2 |
| Table 7325 | READ | 4 |
| Table 7331 | READ | 1 |
| Table 7332 | READ | 2 |
| Table 7333 | READ | 1 |
| Table 7334 | READ | 2 |
| Table 900 | READ | 1 |
| Table 5407 | REF | 1 |
| Table 7319 | REF | 1 |
| Table 901 | REF | 1 |
| Table 7318 | WRITE | 1 |
| Table 7320 | WRITE | 1 |
| Table 7324 | WRITE | 1 |
| Table 7325 | WRITE | 2 |
| Table 7331 | WRITE | 3 |
| Table 7333 | WRITE | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949654-2949658` — `WITH WhseActivLine DO
        CASE "Whse. Document Type" OF
          "Whse. Document Type"::Shipment:
            IF "Action Type" <> "Action Type"::Take THEN BEGIN
              WhseShptHeader.GET("Whse. Document No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949659-2949660` — `WhseShptHeader.VALIDATE(
                "Document Status",WhseShptHeader.GetDocumentStatus(0));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949661` — `WhseShptHeader.MODIFY;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949663-2949665` — `"Whse. Document Type"::Receipt:
            IF "Action Type" <> "Action Type"::Place THEN BEGIN
              PostedWhseRcptHeader.GET("Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949666` — `PostedWhseRcptLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949667` — `PostedWhseRcptLine.SETRANGE("No.",PostedWhseRcptHeader."No.");`
- **record_write** — IF (PostedWhseRcptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949670` — `PostedWhseRcptHeader.MODIFY;`
- **record_filter** — IF (PostedWhseRcptHeader."Document Status" =
                 PostedWhseRcptHeader."Document Status"::"Completely Put Away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949675` — `WhsePutAwayRqst.SETRANGE("Document Type",WhsePutAwayRqst."Document Type"::Receipt);`
- **record_filter** — IF (PostedWhseRcptHeader."Document Status" =
                 PostedWhseRcptHeader."Document Status"::"Completely Put Away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949676` — `WhsePutAwayRqst.SETRANGE("Document No.",PostedWhseRcptHeader."No.");`
- **record_write** — IF (PostedWhseRcptHeader."Document Status" =
                 PostedWhseRcptHeader."Document Status"::"Completely Put Away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949677` — `WhsePutAwayRqst.DELETEALL;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949682-2949684` — `"Whse. Document Type"::"Internal Pick":
            IF "Action Type" <> "Action Type"::Take THEN BEGIN
              WhseInternalPickHeader.GET("Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949685` — `WhseInternalPickLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949686` — `WhseInternalPickLine.SETRANGE("No.","Whse. Document No.");`
- **record_write** — IF (WhseInternalPickLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949690` — `WhseInternalPickHeader.MODIFY;`
- **record_write** — IF (WhseInternalPickLine.FINDFIRST) THEN → IF (WhseInternalPickHeader."Document Status" =
                   WhseInternalPickHeader."Document Status"::"Completely Picked") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949695` — `WhseInternalPickHeader.DELETE;`
- **record_write** — IF (WhseInternalPickLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949699` — `WhseInternalPickHeader.DELETE;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949702-2949704` — `"Whse. Document Type"::"Internal Put-away":
            IF "Action Type" <> "Action Type"::Take THEN BEGIN
              WhseInternalPutAwayHeader.GET("Whse. Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949705` — `WhseInternalPutAwayLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949706` — `WhseInternalPutAwayLine.SETRANGE("No.","Whse. Document No.");`
- **record_write** — IF (WhseInternalPutAwayLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949710` — `WhseInternalPutAwayHeader.MODIFY;`
- **record_write** — IF (WhseInternalPutAwayLine.FINDFIRST) THEN → IF (WhseInternalPutAwayHeader."Document Status" =
                   WhseInternalPutAwayHeader."Document Status"::"Completely Put Away") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949715` — `WhseInternalPutAwayHeader.DELETE;`
- **record_write** — IF (WhseInternalPutAwayLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949719` — `WhseInternalPutAwayHeader.DELETE;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949722-2949724` — `"Whse. Document Type"::Production:
            IF "Action Type" <> "Action Type"::Take THEN BEGIN
              ProdOrder.GET("Source Subtype","Source No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949725` — `ProdOrder.CALCFIELDS("Completely Picked");`
- **record_filter** — IF (ProdOrder."Completely Picked") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949727` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Production);`
- **record_filter** — IF (ProdOrder."Completely Picked") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949728` — `WhsePickRqst.SETRANGE("Document No.",ProdOrder."No.");`
- **record_write** — IF (ProdOrder."Completely Picked") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949729` — `WhsePickRqst.MODIFYALL("Completely Picked",TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949734-2949736` — `"Whse. Document Type"::Assembly:
            IF "Action Type" <> "Action Type"::Take THEN BEGIN
              AssemblyHeader.GET("Source Subtype","Source No.");`
- **record_filter** — IF (AssemblyHeader.CompletelyPicked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949738` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::Assembly);`
- **record_filter** — IF (AssemblyHeader.CompletelyPicked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949739` — `WhsePickRqst.SETRANGE("Document No.",AssemblyHeader."No.");`
- **record_write** — IF (AssemblyHeader.CompletelyPicked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949740` — `WhsePickRqst.MODIFYALL("Completely Picked",TRUE);`

---

### Codeunit 7307.UpdateWhseIntPickLine

- Depth: 0
- Call path: Codeunit 7307.UpdateWhseIntPickLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7334 | READ | 1 |
| Table 7334 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949794` — `WhseInternalPickLine.GET(WhseDocNo,WhseDocLineNo);`
- **record_write** — IF (WhseInternalPickLine."Qty. (Base)" =
         WhseInternalPickLine."Qty. Picked (Base)" + QtyToHandleBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949798` — `WhseInternalPickLine.DELETE`
- **record_validation** — IF (WhseInternalPickLine."Qty. (Base)" =
         WhseInternalPickLine."Qty. Picked (Base)" + QtyToHandleBase) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949809-2949810` — `WhseInternalPickLine.VALIDATE(
          "Qty. Outstanding",WhseInternalPickLine."Qty. Outstanding" - QtyToHandle);`
- **record_write** — IF (WhseInternalPickLine."Qty. (Base)" =
         WhseInternalPickLine."Qty. Picked (Base)" + QtyToHandleBase) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949812` — `WhseInternalPickLine.MODIFY;`

---

### Codeunit 7307.UpdateWhseIntPutAwayLine

- Depth: 0
- Call path: Codeunit 7307.UpdateWhseIntPutAwayLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7332 | READ | 1 |
| Table 7332 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949818` — `WhseInternalPutAwayLine.GET(WhseDocNo,WhseDocLineNo);`
- **record_write** — IF (WhseInternalPutAwayLine."Qty. (Base)" =
         WhseInternalPutAwayLine."Qty. Put Away (Base)" + QtyToHandleBase) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949822` — `WhseInternalPutAwayLine.DELETE`
- **record_validation** — IF (WhseInternalPutAwayLine."Qty. (Base)" =
         WhseInternalPutAwayLine."Qty. Put Away (Base)" + QtyToHandleBase) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949834-2949835` — `WhseInternalPutAwayLine.VALIDATE(
          "Qty. Outstanding",WhseInternalPutAwayLine."Qty. Outstanding" - QtyToHandle);`
- **record_write** — IF (WhseInternalPutAwayLine."Qty. (Base)" =
         WhseInternalPutAwayLine."Qty. Put Away (Base)" + QtyToHandleBase) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949837` — `WhseInternalPutAwayLine.MODIFY;`

---

### Codeunit 7307.UpdateWhseShptLine

- Depth: 0
- Call path: Codeunit 7307.UpdateWhseShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 1 |
| Table 7321 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949750` — `WhseShptLine.GET(WhseDocNo,WhseDocLineNo);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949766` — `WhseShptLine.VALIDATE("Qty. to Ship",WhseShptLine."Qty. Picked" - WhseShptLine."Qty. Shipped");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949769` — `WhseShptLine.MODIFY;`

---

### Codeunit 7307.UpdateWhseSourceDocLine

- Depth: 0
- Call path: Codeunit 7307.UpdateWhseSourceDocLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2949592-2949594` — `WITH WhseActivLine DO BEGIN
        IF "Original Breakbulk" THEN
          EXIT;`

---

### Codeunit 7307.UpdateWindow

- Depth: 0
- Call path: Codeunit 7307.UpdateWindow
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo

- Depth: 1
- Call path: Codeunit 7307.CheckLines → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797038` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 1
- Call path: Codeunit 7307.CheckBinContent → Codeunit 5402.GetQtyPerUnitOfMeasure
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
  - Evidence: `AllObjects.txt:2865845` — `Item.TESTFIELD("No.");`
- **exit** — IF (UnitOfMeasureCode IN [Item."Base Unit of Measure",'']) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865847` — `EXIT(1);`
- **record_lookup** — IF ((Item."No." <> ItemUnitOfMeasure."Item No.") OR
         (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865851` — `ItemUnitOfMeasure.GET(Item."No.",UnitOfMeasureCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865852` — `ItemUnitOfMeasure.TESTFIELD("Qty. per Unit of Measure");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2865853` — `EXIT(ItemUnitOfMeasure."Qty. per Unit of Measure");`

---

### Codeunit 6500.CalcWhseItemTrkgLine

- Depth: 1
- Call path: Codeunit 7307.InitTempTrackingSpecification → Codeunit 6500.CalcWhseItemTrkgLine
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

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 1
- Call path: Codeunit 7307.CheckBinContent → Codeunit 6500.CheckWhseItemTrkgSetup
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

### Codeunit 6500.DeleteWhseItemTrkgLines

- Depth: 1
- Call path: Codeunit 7307.UpdateWhseDocHeader → Codeunit 6500.DeleteWhseItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | REF | 1 |

---

### Codeunit 6500.SetPick

- Depth: 1
- Call path: Codeunit 7307.Code → Codeunit 6500.SetPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SetPointerFilter

- Depth: 1
- Call path: Codeunit 7307.UpdateTempTracking → Codeunit 6500.SetPointerFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SetRegistering

- Depth: 1
- Call path: Codeunit 7307.InitTempTrackingSpecification → Codeunit 6500.SetRegistering
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.SynchronizeWhseItemTracking

- Depth: 1
- Call path: Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking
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

### Codeunit 7302.GetBaseUOM

- Depth: 1
- Call path: Codeunit 7307.RegisterWhseJnlLine → Codeunit 7302.GetBaseUOM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947471` — `EXIT(Item."Base Unit of Measure");`

---

### Codeunit 7312.CalcQtyOnOutboundBins

- Depth: 1
- Call path: Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7312.CalcQtyOnOutboundBins
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.GetBinTypeFilter

- Depth: 1
- Call path: Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7312.GetBinTypeFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2954304` — `EXIT(Filter);`

---

### Codeunit 7314.CalcLineReservedQtyOnInvt

- Depth: 1
- Call path: Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7314.CalcLineReservedQtyOnInvt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 20 |
| Table 32 | REF | 1 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956005-2956007` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956008` — `ReservEntry.SETRANGE("Source ID",SourceNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956010` — `ReservEntry.SETRANGE("Source Ref. No.",SourceSubLineNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956011` — `ReservEntry.SETRANGE("Source Prod. Order Line",SourceLineNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956013` — `ReservEntry.SETRANGE("Source Ref. No.",SourceLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956014` — `ReservEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956015` — `ReservEntry.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956016` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_filter** — IF (ReservEntry."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956018` — `ReservEntry.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — IF (ReservEntry."Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956020` — `ReservEntry.SETRANGE("Lot No.",LotNo);`
- **record_filter** — IF (ReservEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956022-2956023` — `REPEAT
          ReservEntry2.SETRANGE("Entry No.",ReservEntry."Entry No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956024` — `ReservEntry2.SETRANGE(Positive,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956025` — `ReservEntry2.SETRANGE("Source Type",DATABASE::"Item Ledger Entry");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956026-2956027` — `ReservEntry2.SETRANGE(
            "Reservation Status",ReservEntry2."Reservation Status"::Reservation);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956029` — `ReservEntry2.SETRANGE("Serial No.",SerialNo);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956031` — `ReservEntry2.SETRANGE("Lot No.",LotNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956044` — `EXIT(ReservQtyonInvt);`

---

### Codeunit 7314.CalcQtyOnDedicatedBins

- Depth: 1
- Call path: Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7314.CalcQtyOnDedicatedBins
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7312 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956271-2956272` — `WhseEntry.SETCURRENTKEY("Item No.","Bin Code","Location Code","Variant Code",
        "Unit of Measure Code","Lot No.","Serial No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956273` — `WhseEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956274` — `WhseEntry.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956275` — `WhseEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956276` — `WhseEntry.SETRANGE(Dedicated,TRUE);`
- **record_filter** — IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956278` — `WhseEntry.SETRANGE("Lot No.",LotNo);`
- **record_filter** — IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956280` — `WhseEntry.SETRANGE("Serial No.",SerialNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956281` — `WhseEntry.CALCSUMS(WhseEntry."Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956282` — `EXIT(WhseEntry."Qty. (Base)");`

---

### Codeunit 7314.CalcReservQtyOnPicksShips

- Depth: 1
- Call path: Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7314.CalcReservQtyOnPicksShips
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956055-2956056` — `ReservEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956057` — `ReservEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956058` — `ReservEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956059` — `ReservEntry.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956060` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956061` — `ReservEntry.SETRANGE(Positive,FALSE);`
- **record_write** — IF (ReservEntry.FINDSET) THEN → IF (TempReservEntryBuffer.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956067` — `TempReservEntryBuffer.MODIFY`
- **record_write** — IF (ReservEntry.FINDSET) THEN → IF (TempReservEntryBuffer.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956069` — `TempReservEntryBuffer.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956081` — `EXIT(ResPickShipQty);`

---

### Codeunit 825.AuthorizeSalesDoc

- Depth: 1
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 21 | READ | 2 |
| Table 829 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825758` — `EXIT;`
- **error** — IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(
           SalesHeader."Document Type",
           SalesHeader."No.",
           DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825767` — `ERROR(Text008,DOPaymentTransLogEntry."Transaction Type",SalesHeader."Document Type",SalesHeader."No.");`
- **record_lookup** — IF (AuthorizationRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825774` — `CustLedgEntry.GET(CustLedgerEntryNo);`
- **record_calculation** — IF (AuthorizationRequired) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825775` — `CustLedgEntry.CALCFIELDS(Amount);`
- **error** — IF (AmountToCapture = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825780` — `ERROR(Text001);`
- **exit** — IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(
           SalesHeader."Document Type",
           SalesHeader."No.",
           DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825801` — `EXIT(DOPaymentTransLogEntryNo);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2825821` — `EXIT(DOPaymentTransLogEntryNo);`

---

### Codeunit 825.IsAuthorizationRequired

- Depth: 1
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.IsAuthorizationRequired
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 826 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (DOPaymentSetup.GET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826162` — `EXIT(DOPaymentSetup."Authorization Required");`

---

### Codeunit 825.IsValidPaymentMethod

- Depth: 1
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.IsValidPaymentMethod
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 289 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PaymentMethod.GET(PaymentMethodCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826170` — `EXIT(PaymentMethod."Payment Processor" = PaymentMethod."Payment Processor"::"Dynamics Online");`

---

### Table 18.CheckBlockedCustOnDocs

- Depth: 1
- Call path: Codeunit 7307.CheckLines → Table 18.CheckBlockedCustOnDocs
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5766.InsertToLog

- Depth: 1
- Call path: Codeunit 7307.UndoPickFinished → Table 5766.InsertToLog
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 50023 | READ | 2 |
| Table 50023 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — IF (STRLEN(lVar_ReasonCode) > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153075` — `lRec_Log.RESET;`
- **record_filter** — IF (STRLEN(lVar_ReasonCode) > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153076` — `lRec_Log.SETRANGE(Table_Type,par_TableType);`
- **record_write** — IF (STRLEN(lVar_ReasonCode) > 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153086` — `lRec_Log.INSERT;`
- **error** — IF (STRLEN(lVar_ReasonCode) > 1) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153088` — `ERROR('Isi Reason Code dengan benar.');`

---

### Table 5767.AutofillQtyToHandle

- Depth: 1
- Call path: Codeunit 7307.Code → Table 5767.AutofillQtyToHandle
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **message** — IF (NotEnough) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153767` — `MESSAGE(Text008);`

---

### Table 5767.CheckBinInSourceDoc

- Depth: 1
- Call path: Codeunit 7307.CheckLines → Table 5767.CheckBinInSourceDoc
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 1 |
| Table 901 | READ | 1 |
| Table 5407 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT (("Activity Type" = "Activity Type"::"Invt. Movement") AND
              ("Action Type" = "Action Type"::Place) AND
              ("Source Type" <> 0))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153956` — `EXIT;`
- **record_lookup** — CASE ("Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153961-153963` — `ProdOrderComponentLine.GET(
              "Source Subtype","Source No.",
              "Source Line No.","Source Subline No.");`
- **record_lookup** — CASE ("Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153968-153970` — `AssemblyLine.GET(
              "Source Subtype","Source No.",
              "Source Line No.");`

---

### Table 5767.CheckWhseDocLine

- Depth: 1
- Call path: Codeunit 7307.CheckLines → Table 5767.CheckWhseDocLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 1 |
| Table 7319 | READ | 1 |
| Table 7321 | READ | 1 |
| Table 7332 | READ | 1 |
| Table 7334 | READ | 1 |
| Table 901 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ("Bin Code" <> '') THEN → IF ("Breakbulk No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153892` — `EXIT;`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::Pick) AND
           ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseDocType2) = "Whse. Document Type"::Shipment (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153903` — `WhseShptLine.GET("Whse. Document No.","Whse. Document Line No.");`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::Pick) AND
           ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseDocType2) = "Whse. Document Type"::"Internal Pick" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153908` — `WhseInternalPickLine.GET("Whse. Document No.","Whse. Document Line No.");`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::Pick) AND
           ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseDocType2) = "Whse. Document Type"::Production → IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153915` — `ProdOrderCompLine.GET("Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::Pick) AND
           ("Action Type" = "Action Type"::Place)) THEN → CASE (WhseDocType2) = "Whse. Document Type"::Assembly → IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153923` — `AssemblyLine.GET("Source Subtype","Source No.","Source Line No.");`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::"Put-away") AND
           ("Action Type" = "Action Type"::Take)) THEN → CASE ("Whse. Document Type") = "Whse. Document Type"::Receipt (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153935` — `PostedWhseRcptLine.GET("Whse. Document No.","Whse. Document Line No.");`
- **record_lookup** — IF ("Bin Code" <> '') THEN → IF (("Activity Type" = "Activity Type"::"Put-away") AND
           ("Action Type" = "Action Type"::Take)) THEN → CASE ("Whse. Document Type") = "Whse. Document Type"::"Internal Put-away" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:153940` — `WhseInternalPutAwayLine.GET("Whse. Document No.","Whse. Document Line No.");`

---

### Table 7302.CheckDecreaseBinContent

- Depth: 1
- Call path: Codeunit 7307.CheckBinContent → Table 7302.CheckDecreaseBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 10 |

**Source-level effects by branch**

- **exit** — IF ("Bin Code" = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191309` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191311-191314` — `WhseActivLine.SETCURRENTKEY(
        "Item No.","Bin Code","Location Code","Action Type",
        "Variant Code","Unit of Measure Code","Breakbulk No.",
        "Activity Type","Lot No.","Serial No.","Original Breakbulk");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191315` — `WhseActivLine.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191316` — `WhseActivLine.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191317` — `WhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191318` — `WhseActivLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191319` — `WhseActivLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191322` — `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Take);`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191323` — `WhseActivLine.SETRANGE("Original Breakbulk",TRUE);`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191324` — `WhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_calculation** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191325` — `WhseActivLine.CALCSUMS("Qty. (Base)");`

---

### Table 7318.GetHeaderStatus

- Depth: 1
- Call path: Codeunit 7307.UpdateWhseDocHeader → Table 7318.GetHeaderStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7319 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:194716` — `PostedWhseRcptLine2.SETRANGE("No.","No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:194737` — `EXIT(OrderStatus);`

---

### Table 7319.GetLineStatus

- Depth: 1
- Call path: Codeunit 7307.UpdatePostedWhseRcptLine → Table 7319.GetLineStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195028` — `EXIT(Status);`

---

### Table 7320.GetDocumentStatus

- Depth: 1
- Call path: Codeunit 7307.UpdateWhseDocHeader → Table 7320.GetDocumentStatus
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 15 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195516` — `WhseShptLine.SETRANGE("No.","No.");`
- **record_filter** — IF (LineNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195518` — `WhseShptLine.SETFILTER("Line No.",'<>%1',LineNo);`
- **exit** — IF (NOT WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195520` — `EXIT(WhseShptLine.Status::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195522` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Partially Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195524` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195526` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Partially Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195528` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195530` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Completely Picked");`
- **record_filter** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195532` — `WhseShptLine.SETFILTER(Status,'<%1',WhseShptLine.Status::"Completely Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195534` — `EXIT(WhseShptLine.Status::"Partially Picked");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195536` — `EXIT(WhseShptLine.Status);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195539` — `WhseShptLine.SETRANGE(Status,WhseShptLine.Status::"Completely Shipped");`
- **record_filter** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195541` — `WhseShptLine.SETFILTER(Status,'<%1',WhseShptLine.Status::"Completely Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN → IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195543` — `EXIT(WhseShptLine.Status::"Partially Shipped");`
- **exit** — IF (WhseShptLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195545` — `EXIT(WhseShptLine.Status);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:195548` — `EXIT(WhseShptLine.Status);`

---

### Table 7321.CalcStatusShptLine

- Depth: 1
- Call path: Codeunit 7307.UpdateWhseShptLine → Table 7321.CalcStatusShptLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:196356` — `EXIT(Status::"Completely Shipped");`
- **exit** — IF ("Qty. Shipped" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:196358` — `EXIT(Status::"Partially Shipped");`
- **exit** — IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:196360` — `EXIT(Status::"Completely Picked");`
- **exit** — IF ("Qty. Picked" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:196362` — `EXIT(Status::"Partially Picked");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:196363` — `EXIT(Status::" ");`

---

### Table 7331.DeleteRelatedLines

- Depth: 1
- Call path: Codeunit 7307.UpdateWhseDocHeader → Table 7331.DeleteRelatedLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | READ | 3 |
| Table 7324 | READ | 2 |
| Table 7332 | READ | 1 |
| Table 7332 | REF | 1 |
| Table 5770 | WRITE | 1 |
| Table 7324 | WRITE | 1 |
| Table 7332 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198968` — `WhseInternalPutAwayLine.SETRANGE("No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198969` — `WhseInternalPutAwayLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198971` — `WhsePutAwayRqst.SETRANGE("Document Type",WhsePutAwayRqst."Document Type"::"Internal Put-away");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198972` — `WhsePutAwayRqst.SETRANGE("Document No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198973` — `WhsePutAwayRqst.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198975` — `WhseCommentLine.SETRANGE("Table Name",WhseCommentLine."Table Name"::"Internal Put-away");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198976` — `WhseCommentLine.SETRANGE(Type,WhseCommentLine.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198977` — `WhseCommentLine.SETRANGE("No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198978` — `WhseCommentLine.DELETEALL;`

---

### Table 7331.GetDocumentStatus

- Depth: 1
- Call path: Codeunit 7307.UpdateWhseDocHeader → Table 7331.GetDocumentStatus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7332 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198886` — `WhseInternalPutAwayLine.SETRANGE("No.","No.");`
- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198891` — `EXIT(Status::" ");`
- **exit** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198895` — `EXIT(Status);`
- **exit** — IF (FINDFIRST) THEN → IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198901` — `EXIT(Status::"Partially Put Away");`
- **exit** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198903` — `EXIT(Status);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198906` — `EXIT(Status);`

---

### Table 7332.CalcStatusPutAwayLine

- Depth: 1
- Call path: Codeunit 7307.UpdateWhseIntPutAwayLine → Table 7332.CalcStatusPutAwayLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ((Quantity <> 0) AND (Quantity = "Qty. Put Away")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:199340` — `EXIT(Status::"Completely Put Away");`
- **exit** — IF ("Qty. Put Away" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:199342` — `EXIT(Status::"Partially Put Away");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:199343` — `EXIT(Status::" ");`

---

### Table 7333.DeleteRelatedLines

- Depth: 1
- Call path: Codeunit 7307.UpdateWhseDocHeader → Table 7333.DeleteRelatedLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5770 | READ | 3 |
| Table 7325 | READ | 2 |
| Table 7334 | READ | 1 |
| Table 7334 | REF | 1 |
| Table 5770 | WRITE | 1 |
| Table 7325 | WRITE | 1 |
| Table 7334 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200048` — `WhseInternalPickLine.SETRANGE("No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200049` — `WhseInternalPickLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200051` — `WhsePickRqst.SETRANGE("Document Type",WhsePickRqst."Document Type"::"Internal Pick");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200052` — `WhsePickRqst.SETRANGE("Document No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200053` — `WhsePickRqst.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200055` — `WhseCommentLine.SETRANGE("Table Name",WhseCommentLine."Table Name"::"Internal Pick");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200056` — `WhseCommentLine.SETRANGE(Type,WhseCommentLine.Type::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200057` — `WhseCommentLine.SETRANGE("No.","No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200058` — `WhseCommentLine.DELETEALL;`

---

### Table 7333.GetDocumentStatus

- Depth: 1
- Call path: Codeunit 7307.UpdateWhseDocHeader → Table 7333.GetDocumentStatus
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7334 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:199954` — `WhseInternalPickLine.SETRANGE("No.","No.");`
- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:199959` — `EXIT(Status::" ");`
- **exit** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:199963` — `EXIT(Status);`
- **exit** — IF (FINDFIRST) THEN → IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:199969` — `EXIT(Status::"Partially Picked");`
- **exit** — IF (FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:199971` — `EXIT(Status);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:199974` — `EXIT(Status);`

---

### Table 7334.CalcStatusPickLine

- Depth: 1
- Call path: Codeunit 7307.UpdateWhseIntPickLine → Table 7334.CalcStatusPickLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ((Quantity <> 0) AND (Quantity = "Qty. Picked")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200410` — `EXIT(Status::"Completely Picked");`
- **exit** — IF ("Qty. Picked" > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200412` — `EXIT(Status::"Partially Picked");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:200413` — `EXIT(Status::" ");`

---

### Table 7354.CheckIncreaseBin

- Depth: 1
- Call path: Codeunit 7307.CheckBin → Table 7354.CheckIncreaseBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Code = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203538` — `EXIT;`
- **exit** — IF (ItemNo <> '') THEN → IF (NOT CheckWhseClass(ItemNo,IgnoreError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203542` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203567` — `EXIT(TRUE);`

---

### Table 7354.CheckWhseClass

- Depth: 1
- Call path: Codeunit 7307.CheckBinContent → Table 7354.CheckWhseClass
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5723 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (IgnoreError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203456` — `EXIT("Warehouse Class Code" = ProductGroup."Warehouse Class Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203458` — `EXIT(TRUE);`

---

### Table 900.CompletelyPicked

- Depth: 1
- Call path: Codeunit 7307.UpdateWhseDocHeader → Table 900.CompletelyPicked
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:95378` — `EXIT(AssemblyLineMgt.CompletelyPicked(Rec));`

---

### Codeunit 396.GetNextNo3

- Depth: 2
- Call path: Codeunit 7307.CheckLines → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 308 | READ | 1 |
| Table 309 | READ | 3 |
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797051` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797055` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797056` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797058-2797060` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797061-2797063` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797070` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797071-2797073` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797078` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797079` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797090` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797091-2797093` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797102` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797104-2797106` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797108` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797111` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2797114` — `EXIT(NoSeriesLine."Last No. Used");`

---

### Codeunit 6500.ItemTrkgQtyPostedOnSource

- Depth: 2
- Call path: Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Codeunit 6500.ItemTrkgQtyPostedOnSource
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

### Codeunit 6500.RemoveItemTrkgFromReservEntry

- Depth: 2
- Call path: Codeunit 7307.UpdateWhseDocHeader → Codeunit 6500.DeleteWhseItemTrkgLines → Codeunit 6500.RemoveItemTrkgFromReservEntry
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

### Codeunit 7302.CheckPutAwayAvailability

- Depth: 2
- Call path: Codeunit 7307.CheckBin → Table 7354.CheckIncreaseBin → Codeunit 7302.CheckPutAwayAvailability
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (ValueToPutAway <= ValueAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947355` — `EXIT;`
- **error** — IF (Prohibit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947357-2947360` — `ERROR(
          STRSUBSTNO(
            Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,
            CheckTableCaption,BinCode));`
- **error** — IF (NOT CONFIRM(
           STRSUBSTNO(
             Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,
             CheckTableCaption,BinCode) + STRSUBSTNO(Text002,CheckTableCaption),FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947367` — `ERROR(Text007);`

---

### Codeunit 7302.GetItem

- Depth: 2
- Call path: Codeunit 7307.RegisterWhseJnlLine → Codeunit 7302.GetBaseUOM → Codeunit 7302.GetItem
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

- **exit** — IF (ItemNo = Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947477` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947479` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947481` — `ItemTrackingCode.GET(Item."Item Tracking Code")`

---

### Codeunit 7312.CalcResidualPickedQty

- Depth: 2
- Call path: Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7312.CalcQtyOnOutboundBins → Codeunit 7312.CalcResidualPickedQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7312 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2955013` — `WhseEntry.SETCURRENTKEY("Source Type","Source Subtype","Source No.");`
- **exit** — IF (NOT WhseEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2955015` — `EXIT;`

---

### Codeunit 7312.FilterWhseEntry

- Depth: 2
- Call path: Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7312.CalcQtyOnOutboundBins → Codeunit 7312.FilterWhseEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.GetLocation

- Depth: 2
- Call path: Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7312.CalcQtyOnOutboundBins → Codeunit 7312.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode = '') ELSE → IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2953627` — `Location.GET(LocationCode);`

---

### Codeunit 7312.SetOutBoundFilter

- Depth: 2
- Call path: Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7312.CalcQtyOnOutboundBins → Codeunit 7312.SetOutBoundFilter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2954318` — `EXIT(Filter);`

---

### Codeunit 7314.CalcLineReservQtyOnPicksShips

- Depth: 2
- Call path: Codeunit 7307.CalcTotalAvailQtyToPick → Codeunit 7314.CalcLineReservedQtyOnInvt → Codeunit 7314.CalcLineReservQtyOnPicksShips
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 24

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 16 |
| Table 7321 | READ | 6 |
| Table 5407 | REF | 3 |

**Source-level effects by branch**

- **record_filter** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956094` — `WhseShipmentLine.SETCURRENTKEY("Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956095` — `WhseShipmentLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956096` — `WhseShipmentLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956097` — `WhseShipmentLine.SETRANGE("Source No.",SourceID);`
- **record_filter** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956098` — `WhseShipmentLine.SETRANGE("Source Line No.",SourceRefNo);`
- **record_calculation** — IF (SourceType <> DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956099` — `WhseShipmentLine.CALCSUMS("Qty. Picked (Base)","Qty. Shipped (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956103` — `WhseActivityLine.SETCURRENTKEY("Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956104` — `WhseActivityLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956105` — `WhseActivityLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956106` — `WhseActivityLine.SETRANGE("Source No.",SourceID);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956109` — `WhseActivityLine.SETRANGE("Source Line No.",SourceProdOrderLine);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956111` — `WhseActivityLine.SETRANGE("Source Line No.",SourceRefNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956113` — `WhseActivityLine.SETFILTER("Action Type",'%1|%2',WhseActivityLine."Action Type"::Take,WhseActivityLine."Action Type"::" ");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956114` — `WhseActivityLine.CALCSUMS("Qty. Outstanding (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956118` — `WarehouseActivityLine.SETCURRENTKEY("Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956119` — `WarehouseActivityLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956120` — `WarehouseActivityLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956121` — `WarehouseActivityLine.SETRANGE("Source No.",SourceID);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956124` — `WarehouseActivityLine.SETRANGE("Source Line No.",SourceProdOrderLine);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956126` — `WarehouseActivityLine.SETRANGE("Source Line No.",SourceRefNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956128` — `WarehouseActivityLine.SETFILTER("Action Type",'%1|%2',WhseActivityLine."Action Type"::Take,WhseActivityLine."Action Type"::" ");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956129` — `WarehouseActivityLine.CALCSUMS("Qty. Outstanding (Base)");`
- **exit** — IF (-ReservedQtyBase > (PickedNotYetShippedQty + OutstandingQtyOnPickLines)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956133` — `EXIT(PickedNotYetShippedQty + OutstandingQtyOnPickLines);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2956135` — `EXIT(-ReservedQtyBase)`

---

### Codeunit 825.CalcAmountToAuthorize

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcAmountToAuthorize
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |
| Table 826 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (AmountBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826222` — `DOPaymentSetup.GET;`
- **record_lookup** — IF (AmountBase <> 0) THEN → IF (DOPaymentSetup."Charge Value" <> 0) THEN → IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826228` — `Currency.GET(CurrencyCode);`
- **record_validation** — IF (AmountBase <> 0) THEN → IF (DOPaymentSetup."Charge Value" <> 0) THEN → IF (CurrencyCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826229` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — IF (AmountBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826248` — `EXIT(ChargeAmount);`

---

### Codeunit 825.CalcSalesDocAmount

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CalcSalesDocAmount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 4 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826292` — `Currency.GET(SalesHeader."Currency Code");`
- **record_validation** — IF (SalesHeader."Currency Code" = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826293` — `Currency.TESTFIELD("Amount Rounding Precision");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826306` — `EXIT(TotalAmt);`

---

### Codeunit 825.CheckAssociatedDoc

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CheckAssociatedDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 111 | READ | 5 |
| Table 36 | READ | 2 |
| Table 37 | READ | 14 |

**Source-level effects by branch**

- **exit** — IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826367` — `EXIT;`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826372` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826373` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826374` — `SalesLine.SETFILTER("Shipment No.",'<>%1','');`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826375` — `SalesLine.SETFILTER(Type,'<>%1',SalesLine.Type::" ");`
- **record_lookup** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice → IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826377-2826378` — `REPEAT
                SalesShptLine.GET(SalesLine."Shipment No.",SalesLine."Shipment Line No.");`
- **error** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Invoice → IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) THEN → IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(
                       SalesHeader."Document Type",SalesHeader."No.",
                       DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826384-2826388` — `ERROR(
                      Text008,
                      DOPaymentTransLogEntry."Transaction Type",
                      SalesHeader."Document Type",
                      SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826401` — `SalesLine.SETRANGE("Document Type",SalesHeader."Document Type");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826402` — `SalesLine.SETRANGE("Document No.",SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826403` — `SalesLine.SETFILTER(Type,'<>%1',SalesLine.Type::" ");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order → IF (SalesLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826405-2826406` — `REPEAT
                SalesShptLine.SETRANGE("Order No.",SalesHeader."No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826407` — `SalesShptLine.SETRANGE("Order Line No.",SalesLine."Line No.");`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order → IF (SalesShptLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826409-2826410` — `REPEAT
                    SalesLine2.SETRANGE("Document Type",SalesLine2."Document Type"::Invoice);`
- **record_filter** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826411` — `SalesLine2.SETRANGE("Shipment No.",SalesShptLine."Document No.");`
- **error** — CASE (SalesHeader."Document Type") = SalesHeader."Document Type"::Order → IF (SalesLine2.FINDFIRST) THEN → IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) THEN → IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(
                             SalesHeader."Document Type",
                             SalesHeader."No.",
                             DOPaymentTransLogEntry)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826419-2826423` — `ERROR(
                            Text008,
                            DOPaymentTransLogEntry."Transaction Type",
                            SalesHeader."Document Type",
                            SalesHeader."No.");`

---

### Codeunit 825.CheckSalesDoc

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.CheckSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 270 | READ | 1 |
| Table 289 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826082` — `SalesHeader.TESTFIELD("Payment Method Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826083` — `PaymentMethod.GET(SalesHeader."Payment Method Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826084` — `PaymentMethod.TESTFIELD("Payment Processor",PaymentMethod."Payment Processor"::"Dynamics Online");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826085` — `PaymentMethod.TESTFIELD("Bal. Account Type",PaymentMethod."Bal. Account Type"::"Bank Account");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826086` — `PaymentMethod.TESTFIELD("Bal. Account No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826087` — `BankAccount.GET(PaymentMethod."Bal. Account No.");`
- **error** — IF (BankAccount."Currency Code" <> SalesHeader."Currency Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826089-2826096` — `ERROR(
          Text004,
          SalesHeader.FIELDCAPTION("Currency Code"),
          SalesHeader."Document Type",
          SalesHeader."No.",
          BankAccount.TABLECAPTION,
          BankAccount."No.",
          PaymentMethod.TABLECAPTION);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826098` — `SalesHeader.TESTFIELD("Credit Card No.");`

---

### Codeunit 825.FindCurrencyCode

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.FindCurrencyCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826525` — `GLSetup.GET;`
- **record_validation** — IF (CurrencyCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826526` — `GLSetup.TESTFIELD("LCY Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826529` — `EXIT(CurrencyCode);`

---

### Codeunit 825.FinishTransaction

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.FinishTransaction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826509` — `COMMIT;`
- **error** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) THEN → IF (DOPaymentTransLogEntry.Amount <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826512-2826516` — `ERROR(
            Text002,
            DOPaymentTransLogEntry."Transaction Type",
            DOPaymentTransLogEntry.Amount,
            DOPaymentTransLogEntry."Transaction Description");`
- **error** — IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826518` — `ERROR(Text003,DOPaymentTransLogEntry."Transaction Type",DOPaymentTransLogEntry."Transaction Description");`

---

### Codeunit 825.InitTransaction

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.InitTransaction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 825 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (PaymentSetupLoaded) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826494` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826496` — `DOPaymentConnectionSetup.GET;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826497` — `DOPaymentConnectionSetup.TESTFIELD(Active);`
- **message** — IF (NOT TestMessageShown AND DOPaymentConnectionSetup."Run in Test Mode") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826500` — `MESSAGE(Text007);`

---

### Codeunit 825.VoidSalesDoc

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 825.VoidSalesDoc
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 829 | READ | 1 |
| Table 829 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — IF (VoidDOPaymentTransLogEntry.GET(TransEntryNo)) THEN → IF (VoidDOPaymentTransLogEntry."Transaction Result" = VoidDOPaymentTransLogEntry."Transaction Result"::Success) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826128` — `DOPaymentTransLogEntry.MODIFY;`
- **record_write** — IF (VoidDOPaymentTransLogEntry.GET(TransEntryNo)) THEN → IF (VoidDOPaymentTransLogEntry."Transaction Result" = VoidDOPaymentTransLogEntry."Transaction Result"::Success) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826131` — `DOPaymentTransLogEntry.MODIFY;`

---

### Codeunit 826.AuthorizePayment

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.AuthorizePayment
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2826630-2826637` — `EXIT(
        CreatePayment(
          ParentDOPaymentTransLogEntry,
          CreditCardNo,
          PaymentInfo,
          SourceType,
          SourceNo,
          ParentDOPaymentTransLogEntry."Transaction Type"::Authorization));`

---

### Codeunit 826.CreateBasicPaymentInfo

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 826.CreateBasicPaymentInfo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 829.FindPostingNotFinishedEntry

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 829.FindPostingNotFinishedEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2827196` — `EXIT(FINDFIRST);`

---

### Codeunit 829.FindValidAuthorizationEntry

- Depth: 2
- Call path: Codeunit 7307.EnsureAuthorizationOfSourceDoc → Codeunit 825.AuthorizeSalesDoc → Codeunit 829.FindValidAuthorizationEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2827182` — `EXIT(FINDFIRST);`

---

### Codeunit 905.CompletelyPicked

- Depth: 2
- Call path: Codeunit 7307.UpdateWhseDocHeader → Table 900.CompletelyPicked → Codeunit 905.CompletelyPicked
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 2 |

**Source-level effects by branch**

- **exit** — IF (AssemblyLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2830734-2830736` — `REPEAT
          IF NOT AssemblyLine.CompletelyPicked THEN
            EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2830738` — `EXIT(TRUE);`

---

### Page 6510.RegisterItemTrackingLines

- Depth: 2
- Call path: Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.RegisterItemTrackingLines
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

- Depth: 2
- Call path: Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.SetCalledFromSynchWhseItemTrkg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6510.SetPick

- Depth: 2
- Call path: Codeunit 7307.Code → Codeunit 6500.SynchronizeWhseItemTracking → Page 6510.SetPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 18.CustBlockedErrorMessage

- Depth: 2
- Call path: Codeunit 7307.CheckLines → Table 18.CheckBlockedCustOnDocs → Table 18.CustBlockedErrorMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:4264` — `ERROR(Text006,Action,Cust2."No.",Cust2.Blocked);`

---

### Table 5767.GetLocation

- Depth: 2
- Call path: Codeunit 7307.CheckLines → Table 5767.CheckWhseDocLine → Table 5767.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode = '') ELSE → IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:154012` — `Location.GET(LocationCode);`

---

### Table 7302.CalcQtyAvailToTake

- Depth: 2
- Call path: Codeunit 7307.CheckBinContent → Table 7302.CheckDecreaseBinContent → Table 7302.CalcQtyAvailToTake
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191140-191142` — `EXIT(
        "Quantity (Base)" -
        (("Pick Quantity (Base)" + "ATO Components Pick Qty (Base)") - ExcludeQtyBase + "Negative Adjmt. Qty. (Base)"));`

---

### Table 7302.GetItem

- Depth: 2
- Call path: Codeunit 7307.CheckBinContent → Table 7302.CheckDecreaseBinContent → Table 7302.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Item."No." = ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191444` — `EXIT;`
- **record_lookup** — IF (ItemNo = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191449` — `Item.GET(ItemNo);`

---

### Table 7302.GetLocation

- Depth: 2
- Call path: Codeunit 7307.CheckBinContent → Table 7302.CheckDecreaseBinContent → Table 7302.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191427` — `Location.GET(LocationCode);`

---

### Table 7354.CalcCubageAndWeight

- Depth: 2
- Call path: Codeunit 7307.CheckBin → Table 7354.CheckIncreaseBin → Table 7354.CalcCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7354.GetItem

- Depth: 2
- Call path: Codeunit 7307.CheckBinContent → Table 7354.CheckWhseClass → Table 7354.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ItemNo <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203411` — `Item.GET(ItemNo);`

---

### Table 7354.GetLocation

- Depth: 2
- Call path: Codeunit 7307.CheckBin → Table 7354.CheckIncreaseBin → Table 7354.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203573` — `Location.GET(LocationCode);`

---

## 4. Condition-to-data lineage

### Codeunit 7307.CalcBreakBulkQtyToPlace

IF condition: BreakBulkWhseActivLine.FIND('-')
- Source: AllObjects.txt:2950009
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CalcQtyAvailToRegisterBase

IF condition: WhseItemTrkgLine.FIND('-')
- Source: AllObjects.txt:2950285
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CalcQtyPickedNotShipped

IF condition: SNRequired
- Source: AllObjects.txt:2950671
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: AllObjects.txt:2950676
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: IF (SNRequired) = False
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FIND('-')
- Source: AllObjects.txt:2950681
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True -> IF (LNRequired) = True
  - Incoming path 2: IF (SNRequired) = False -> IF (LNRequired) = True
  - Incoming path 3: IF (SNRequired) = True -> IF (LNRequired) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired OR LNRequired
- Source: AllObjects.txt:2950693
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True -> IF (LNRequired) = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SNRequired, LNRequired
  - Incoming path 2: IF (SNRequired) = False -> IF (LNRequired) = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SNRequired, LNRequired
  - Incoming path 3: IF (SNRequired) = True -> IF (LNRequired) = False -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SNRequired, LNRequired
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegWhseActivLine.FINDSET
- Source: AllObjects.txt:2950700
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True -> IF (LNRequired) = True -> IF (ReservEntry.FIND('-')) = True -> IF (SNRequired OR LNRequired) = True
    - Unresolved incoming values: RegWhseActivLine.FINDSET
  - Incoming path 2: IF (SNRequired) = False -> IF (LNRequired) = True -> IF (ReservEntry.FIND('-')) = True -> IF (SNRequired OR LNRequired) = True
    - Unresolved incoming values: RegWhseActivLine.FINDSET
  - Incoming path 3: IF (SNRequired) = True -> IF (LNRequired) = False -> IF (ReservEntry.FIND('-')) = True -> IF (SNRequired OR LNRequired) = True
    - Unresolved incoming values: RegWhseActivLine.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CalcTotalAvailQtyToPick

IF condition: "Lot No." <> ''
- Source: AllObjects.txt:2950551
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: AllObjects.txt:2950552
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True
    - Unresolved incoming values: LNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: AllObjects.txt:2950558
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False
  - Incoming path 3: IF ("Lot No." <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: AllObjects.txt:2950559
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Movement")
- Source: AllObjects.txt:2950567
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Lot No." <> ''
- Source: AllObjects.txt:2950574
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: AllObjects.txt:2950575
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True
    - Unresolved incoming values: LNRequired
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True
    - Unresolved incoming values: LNRequired
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: AllObjects.txt:2950579
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True
  - Incoming path 2: IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True
  - 24 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: AllObjects.txt:2950580
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: SNRequired
  - 24 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SubTotalBase < 0
- Source: AllObjects.txt:2950601
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - SubTotalBase := QtyInWhseBase -             QtyOnPickBinsBase - QtyOnOutboundBinsBase - QtyOnDedicatedBinsBase - ABS(Item."Reserved Qty. on Inventory") (source line 2950598)
      - Upstream QtyInWhseBase has no tracked assignment on this path
      - Upstream QtyOnPickBinsBase has no tracked assignment on this path
  - Incoming path 2: IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - SubTotalBase := QtyInWhseBase -             QtyOnPickBinsBase - QtyOnOutboundBinsBase - QtyOnDedicatedBinsBase - ABS(Item."Reserved Qty. on Inventory") (source line 2950598)
      - Upstream QtyInWhseBase has no tracked assignment on this path
      - Upstream QtyOnPickBinsBase has no tracked assignment on this path
  - Incoming path 3: IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True
    - SubTotalBase := QtyInWhseBase -             QtyOnPickBinsBase - QtyOnOutboundBinsBase - QtyOnDedicatedBinsBase - ABS(Item."Reserved Qty. on Inventory") (source line 2950598)
      - Upstream QtyInWhseBase has no tracked assignment on this path
      - Upstream QtyOnPickBinsBase has no tracked assignment on this path
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SubTotalBase) < QtyReservedOnPickShipBase + LineReservedQtyBase
- Source: AllObjects.txt:2950609
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (SubTotalBase < 0) = True
    - LineReservedQtyBase := WhseAvailMgt.CalcLineReservedQtyOnInvt(                 "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",TRUE,'','',WhseActivLine2) (source line 2950605)
      - Upstream WhseActivLine2 has no tracked assignment on this path
    - Unresolved incoming values: SubTotalBase, QtyReservedOnPickShipBase
  - Incoming path 2: IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (SubTotalBase < 0) = True
    - LineReservedQtyBase := WhseAvailMgt.CalcLineReservedQtyOnInvt(                 "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",TRUE,'','',WhseActivLine2) (source line 2950605)
      - Upstream WhseActivLine2 has no tracked assignment on this path
    - Unresolved incoming values: SubTotalBase, QtyReservedOnPickShipBase
  - Incoming path 3: IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = True -> IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (SubTotalBase < 0) = True
    - LineReservedQtyBase := WhseAvailMgt.CalcLineReservedQtyOnInvt(                 "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.",TRUE,'','',WhseActivLine2) (source line 2950605)
      - Upstream WhseActivLine2 has no tracked assignment on this path
    - Unresolved incoming values: SubTotalBase, QtyReservedOnPickShipBase
  - 78 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SNRequired
- Source: AllObjects.txt:2950627
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False
    - Unresolved incoming values: SNRequired
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False
    - Unresolved incoming values: SNRequired
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False
    - Unresolved incoming values: SNRequired
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LNRequired
- Source: AllObjects.txt:2950632
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF (LNRequired) = True -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False -> IF (SNRequired) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 2: IF ("Lot No." <> '') = True -> IF (LNRequired) = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False -> IF (SNRequired) = True
    - Unresolved incoming values: LNRequired
  - Incoming path 3: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (SNRequired) = True -> IF (Location."Directed Put-away and Pick" OR            ("Activity Type" = "Activity Type"::"Invt. Move…) = False -> IF (SNRequired) = True
    - Unresolved incoming values: LNRequired
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CheckBin

IF condition: FIND('-')
- Source: AllObjects.txt:2949931
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CheckBinContent

IF condition: FIND('-')
- Source: AllObjects.txt:2949959
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLNRequired
- Source: AllObjects.txt:2949966
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - WhseLNRequired := FALSE (source line 2949965)
  - Incoming path 2: IF (FIND('-')) = False
    - WhseLNRequired := FALSE (source line 2949965)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: AllObjects.txt:2949968
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseLNRequired) = True
    - WhseSNRequired := FALSE (source line 2949965)
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseLNRequired) = True
    - WhseSNRequired := FALSE (source line 2949965)
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseLNRequired) = False
    - WhseSNRequired := FALSE (source line 2949965)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BreakBulkQtyBaseToPlace > 0
- Source: AllObjects.txt:2949974
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: BreakBulkQtyBaseToPlace
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: BreakBulkQtyBaseToPlace
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseLNRequired) = False -> IF (WhseSNRequired) = True
    - Unresolved incoming values: BreakBulkQtyBaseToPlace
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AbsQtyToHandleBase <> ABS("Qty. to Handle (Base)")
- Source: AllObjects.txt:2949978
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (BreakBulkQtyBaseToPlace > 0) = True
    - Unresolved incoming values: AbsQtyToHandleBase
  - Incoming path 2: IF (FIND('-')) = False -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (BreakBulkQtyBaseToPlace > 0) = True
    - Unresolved incoming values: AbsQtyToHandleBase
  - Incoming path 3: IF (FIND('-')) = True -> IF (WhseLNRequired) = False -> IF (WhseSNRequired) = True -> IF (BreakBulkQtyBaseToPlace > 0) = True
    - Unresolved incoming values: AbsQtyToHandleBase
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CheckItemTrackingInfoBlocked

IF condition: (SerialNo = '') AND (LotNo = '')
- Source: AllObjects.txt:2950786
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo, LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2950789
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SerialNo = '') AND (LotNo = '')) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF ((SerialNo = '') AND (LotNo = '')) = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)
- Source: AllObjects.txt:2950790
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SerialNo = '') AND (LotNo = '')) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ItemNo, VariantCode, SerialNo
  - Incoming path 2: IF ((SerialNo = '') AND (LotNo = '')) = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ItemNo, VariantCode, SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: AllObjects.txt:2950793
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SerialNo = '') AND (LotNo = '')) = True -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF ((SerialNo = '') AND (LotNo = '')) = False -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: IF ((SerialNo = '') AND (LotNo = '')) = True -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = False
    - Unresolved incoming values: LotNo
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNoInfo.GET(ItemNo,VariantCode,LotNo)
- Source: AllObjects.txt:2950794
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SerialNo = '') AND (LotNo = '')) = True -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemNo, VariantCode, LotNo
  - Incoming path 2: IF ((SerialNo = '') AND (LotNo = '')) = False -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemNo, VariantCode, LotNo
  - Incoming path 3: IF ((SerialNo = '') AND (LotNo = '')) = True -> IF (SerialNo <> '') = True -> IF (SerialNoInfo.GET(ItemNo,VariantCode,SerialNo)) = False -> IF (LotNo <> '') = True
    - Unresolved incoming values: ItemNo, VariantCode, LotNo
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CheckLines

IF condition: WhseActivLine.FIND('-')
- Source: AllObjects.txt:2950821
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActivLine."Destination Type" = WhseActivLine."Destination Type"::Customer)
- Source: AllObjects.txt:2950827
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Destination Type [Field 39, Option]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Destination Type::Customer - resolved; allowed values: [, Customer, Vendor, Location, Item, Family, Sales Order]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Activity Type", WhseActivLine."Destination Type"
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: WhseActivLine."Activity Type", WhseActivLine."Destination Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:2950834
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = False -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = False
    - Unresolved incoming values: Location."Bin Mandatory"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Pick") OR                 (WhseActivLine."Activity Type" = WhseActivLine."Acti…
- Source: AllObjects.txt:2950840
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseActivLine."Activity Type", WhseActivLine."Action Type"
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = False -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseActivLine."Activity Type", WhseActivLine."Action Type"
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = False -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: WhseActivLine."Activity Type", WhseActivLine."Action Type"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:2950850
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = False -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = False -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Registering No." = ''
- Source: AllObjects.txt:2950855
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = False -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = True -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> IF ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) AND                (WhseActiv…) = False -> IF (Location."Bin Mandatory") = True -> IF (((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR                 (WhseActi…) = True -> IF (Location."Bin Mandatory") = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CheckWhseItemTrkgLine

IF condition: NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement"))
- Source: AllObjects.txt:2950045
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivLine."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: AllObjects.txt:2950051
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)
- Source: AllObjects.txt:2950054
- Table field references:
  - TempWhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Place - unverified; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: TempWhseActivLine."Action Type"
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: TempWhseActivLine."Action Type"
  - Incoming path 3: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: TempWhseActivLine."Action Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine.FIND('-')
- Source: AllObjects.txt:2950059
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True
  - Incoming path 3: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = False -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired OR WhseLNRequired
- Source: AllObjects.txt:2950063
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - WhseSNRequired := FALSE (source line 2950062)
    - WhseLNRequired := FALSE (source line 2950062)
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - WhseSNRequired := FALSE (source line 2950062)
    - WhseLNRequired := FALSE (source line 2950062)
  - Incoming path 3: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = False -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - WhseSNRequired := FALSE (source line 2950062)
    - WhseLNRequired := FALSE (source line 2950062)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLNRequired
- Source: AllObjects.txt:2950069
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True
    - WhseLNRequired := FALSE (source line 2950062)
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True
    - WhseLNRequired := FALSE (source line 2950062)
  - Incoming path 3: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = False -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True
    - WhseLNRequired := FALSE (source line 2950062)
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine.FIND('-')
- Source: AllObjects.txt:2950083
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True
  - Incoming path 2: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True
  - Incoming path 3: IF (NOT          ((WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::Pick) OR           (W…) = True -> IF (WhseActivLine.FIND('-')) = False -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToRegisterBase > QtyAvailToRegisterBase
- Source: AllObjects.txt:2950104
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - QtyAvailToRegisterBase := CalcQtyAvailToRegisterBase(TempWhseActivLine) (source line 2950103)
      - Upstream TempWhseActivLine has no tracked assignment on this path
    - Unresolved incoming values: QtyToRegisterBase
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = True -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - QtyAvailToRegisterBase := CalcQtyAvailToRegisterBase(TempWhseActivLine) (source line 2950103)
      - Upstream TempWhseActivLine has no tracked assignment on this path
    - Unresolved incoming values: QtyToRegisterBase
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = False -> IF (NOT (TempWhseActivLine."Action Type" = TempWhseActivLine."Action Type"::Place)) = True -> IF (TempWhseActivLine.FIND('-')) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseLNRequired) = True -> IF (TempWhseActivLine.FIND('-')) = True
    - QtyAvailToRegisterBase := CalcQtyAvailToRegisterBase(TempWhseActivLine) (source line 2950103)
      - Upstream TempWhseActivLine has no tracked assignment on this path
    - Unresolved incoming values: QtyToRegisterBase
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToInsertBase < 0
- Source: AllObjects.txt:2950106
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: QtyAvailToInsertBase
  - Incoming path 2: CASE 
    - Unresolved incoming values: QtyAvailToInsertBase
  - Incoming path 3: CASE 
    - Unresolved incoming values: QtyAvailToInsertBase
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine."Serial No." <> ''
- Source: AllObjects.txt:2950109
- Table field references:
  - TempWhseActivLine -> Table 5767 (Warehouse Activity Line).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Serial No."
  - Incoming path 2: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Serial No."
  - Incoming path 3: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Serial No."
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase
- Source: AllObjects.txt:2950110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - Incoming path 2: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - Incoming path 3: CASE  -> IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseActivLine."Lot No." <> ''
- Source: AllObjects.txt:2950112
- Table field references:
  - TempWhseActivLine -> Table 5767 (Warehouse Activity Line).Lot No. [Field 6501, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Lot No."
  - Incoming path 2: IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Lot No."
  - Incoming path 3: IF (QtyAvailToInsertBase < 0) = True -> CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE 
    - Unresolved incoming values: TempWhseActivLine."Lot No."
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase
- Source: AllObjects.txt:2950113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE  -> IF (TempWhseActivLine."Lot No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - Incoming path 2: CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE  -> IF (TempWhseActivLine."Lot No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - Incoming path 3: CASE  -> IF (TempWhseActivLine."Serial No." <> '') = True -> IF (CalcTotalAvailQtyToPick(TempWhseActivLine,WhseSNRequired,WhseLNRequired) < QtyToRegisterBase) = True -> CASE  -> CASE  -> IF (TempWhseActivLine."Lot No." <> '') = True
    - Unresolved incoming values: TempWhseActivLine, WhseSNRequired, WhseLNRequired, QtyToRegisterBase
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.Code

IF condition: NOT WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949285
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:2949309
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949317
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle"
- Source: AllObjects.txt:2949321
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. Outstanding [Field 24, Decimal]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. to Handle [Field 26, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding", WhseActivLine."Qty. to Handle"
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding", WhseActivLine."Qty. to Handle"
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding", WhseActivLine."Qty. to Handle"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff
- Source: AllObjects.txt:2949327
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. Outstanding (Base) [Field 25, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding (Base)", QtyBaseDiff
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding (Base)", QtyBaseDiff
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False
    - Unresolved incoming values: WhseActivLine."Qty. Outstanding (Base)", QtyBaseDiff
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff
- Source: AllObjects.txt:2949330
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Qty. to Handle (Base) [Field 27, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: WhseActivLine."Qty. to Handle (Base)", QtyBaseDiff
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: WhseActivLine."Qty. to Handle (Base)", QtyBaseDiff
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: WhseActivLine."Qty. to Handle (Base)", QtyBaseDiff
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HideDialog
- Source: AllObjects.txt:2949332
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True -> IF (WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True -> IF (WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = False -> IF (WhseActivLine."Qty. Outstanding (Base)" > QtyBaseDiff) = True -> IF (WhseActivLine."Qty. to Handle (Base)" > QtyBaseDiff) = True
    - Unresolved incoming values: HideDialog
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LastLine OR                (OldWhseActivLine."Whse. Document Type" <> WhseActivLine."Whse. Document Type") OR                (OldWhseActivLine."Whse. Document No." <> WhseActivLine."Whse. Document No.") OR                (OldWhseActivLine.…
- Source: AllObjects.txt:2949343
- Table field references:
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 2949341)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - Incoming path 2: IF (NOT WhseActivLine.FIND('-')) = False -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 2949341)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - Incoming path 3: IF (NOT WhseActivLine.FIND('-')) = True -> IF (WhseActivLine.FIND('-')) = True -> IF (Location."Bin Mandatory") = False -> IF (WhseActivLine.FIND('-')) = True -> IF (WhseActivLine."Qty. Outstanding" = WhseActivLine."Qty. to Handle") = True
    - LastLine := WhseActivLine.NEXT = 0 (source line 2949341)
      - Upstream WhseActivLine.NEXT has no tracked assignment on this path
    - Unresolved incoming values: OldWhseActivLine."Whse. Document Type", WhseActivLine."Whse. Document Type", OldWhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document No.", OldWhseActivLine."Action Type", WhseActivLine."Action Type"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take
- Source: AllObjects.txt:2949350
- Table field references:
  - OldWhseActivLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OldWhseActivLine."Action Type"
  - Incoming path 2: CASE 
    - Unresolved incoming values: OldWhseActivLine."Action Type"
  - Incoming path 3: CASE 
    - Unresolved incoming values: OldWhseActivLine."Action Type"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:2949356
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE 
    - Unresolved incoming values: Location."Bin Mandatory"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: CASE  -> IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineCount = 1
- Source: AllObjects.txt:2949376
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 2949374)
      - Depends on LineCount assigned LineCount + 1 at line 2949374
  - Incoming path 2: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 2949374)
      - Depends on LineCount assigned LineCount + 1 at line 2949374
  - Incoming path 3: IF (OldWhseActivLine."Action Type" = OldWhseActivLine."Action Type"::Take) = True -> CASE  -> IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE 
    - LineCount := LineCount + 1 (source line 2949374)
      - Depends on LineCount assigned LineCount + 1 at line 2949374
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseActivLine.FIND('-')
- Source: AllObjects.txt:2949383
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - Incoming path 3: IF (Location."Bin Mandatory") = True -> IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE 
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2949389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: HideDialog
  - Incoming path 2: IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: HideDialog
  - Incoming path 3: IF (WhseActivLine.FIND('-')) = True -> CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = False
    - Unresolved incoming values: HideDialog
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT HideDialog
- Source: AllObjects.txt:2949392
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 2: CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: HideDialog
  - Incoming path 3: CASE  -> CASE  -> IF (LineCount = 1) = True -> CASE  -> IF (NOT WhseActivLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: HideDialog
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CreateRegActivHeader

IF condition: isFromHH
- Source: AllObjects.txt:2949499
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: isFromHH
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement"
- Source: AllObjects.txt:2949502
- Table field references:
  - WhseActivHeader -> Table 5766 (Warehouse Activity Header).Type [Field 1, Option]
- Option member: Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (isFromHH) = True
    - Unresolved incoming values: WhseActivHeader.Type
  - Incoming path 2: IF (isFromHH) = False
    - Unresolved incoming values: WhseActivHeader.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RegisteredWhseActivHeader.Finished
- Source: AllObjects.txt:2949539
- Table field references:
  - RegisteredWhseActivHeader -> Table 5772 (Registered Whse. Activity Hdr.).Finished [Field 50066, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (isFromHH) = True -> IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") = False
    - RegisteredWhseActivHeader.Finished := WhseActivHeader.Finished (source line 2949538)
      - Upstream WhseActivHeader.Finished has no tracked assignment on this path
  - Incoming path 2: IF (isFromHH) = False -> IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") = False
    - RegisteredWhseActivHeader.Finished := WhseActivHeader.Finished (source line 2949538)
      - Upstream WhseActivHeader.Finished has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseCommentLine.FIND('-')
- Source: AllObjects.txt:2949558
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (isFromHH) = True -> IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") = True
  - Incoming path 2: IF (isFromHH) = False -> IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") = True
  - Incoming path 3: IF (isFromHH) = True -> IF (WhseActivHeader.Type = WhseActivHeader.Type::"Invt. Movement") = False -> IF (RegisteredWhseActivHeader.Finished) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.CreateRegActivLine

IF condition: WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement"
- Source: AllObjects.txt:2949571
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivLine."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.DeleteBinContent

IF condition: (FromBinContent."Quantity (Base)" = 0) AND                (FromBinContent."Positive Adjmt. Qty. (Base)" = 0) AND                (FromBinContent."Put-away Quantity (Base)" - "Qty. Outstanding (Base)" <= 0)
- Source: AllObjects.txt:2950028
- Table field references:
  - FromBinContent.Quantity (Base) Positive Adjmt. Qty. (Base) Put-away Quantity (Base) Qty. Outstanding (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromBinContent."Quantity (Base)", FromBinContent."Positive Adjmt. Qty. (Base)", FromBinContent."Put-away Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.EnsureAuthorizationOfSourceDoc

IF condition: FINDSET
- Source: AllObjects.txt:2950728
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.GetItem

IF condition: ItemNo <> Item."No."
- Source: AllObjects.txt:2950714
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.GetItemUnitOfMeasure2

IF condition: (ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)
- Source: AllObjects.txt:2949880
- Table field references:
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemUnitOfMeasure."Item No.", ItemNo, ItemUnitOfMeasure.Code, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode)
- Source: AllObjects.txt:2949883
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)) = True
    - Unresolved incoming values: ItemNo, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.GetNextTempEntryNo

IF condition: TempTrackingSpecification.FINDLAST
- Source: AllObjects.txt:2950894
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.InitTempTrackingSpecification

IF condition: FINDSET
- Source: AllObjects.txt:2950247
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)
- Source: AllObjects.txt:2950259
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - QtyToHandleBase := QtyToRegisterBase (source line 2950256)
      - Depends on QtyToRegisterBase assigned 0 at line 2950257
    - Unresolved incoming values: WhseActivLine2, TempTrackingSpecification
  - Incoming path 2: IF (FINDSET) = False
    - QtyToHandleBase := QtyToRegisterBase (source line 2950256)
      - Depends on QtyToRegisterBase assigned 0 at line 2950257
    - Unresolved incoming values: WhseActivLine2, TempTrackingSpecification
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDFIRST
- Source: AllObjects.txt:2950263
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDFIRST
  - Incoming path 2: IF (FINDSET) = False -> IF (NOT UpdateTempTracking(WhseActivLine2,QtyToHandleBase,TempTrackingSpecification)) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.InsertRegWhseItemTrkgLine

IF condition: WhseItemTrkgLine2.FINDLAST
- Source: AllObjects.txt:2950399
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgLine2.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.LocationGet

IF condition: LocationCode = ''
- Source: AllObjects.txt:2949871
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:2949874
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.PickFinished

IF condition: lRec_WhseActHeader.FINDFIRST
- Source: AllObjects.txt:2950911
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: lRec_WhseActHeader.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_fromHH
- Source: AllObjects.txt:2950917
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True
    - Unresolved incoming values: par_fromHH
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseActLine.FIND('-')
- Source: AllObjects.txt:2950945
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True
  - Incoming path 2: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseShipmHeader.FIND('-')
- Source: AllObjects.txt:2950951
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = True
  - Incoming path 2: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = False -> IF (lRec_WhseActLine.FIND('-')) = True
  - Incoming path 3: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_fromHH
- Source: AllObjects.txt:2950954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = True -> IF (lRec_WhseShipmHeader.FIND('-')) = True
    - Unresolved incoming values: par_fromHH
  - Incoming path 2: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = False -> IF (lRec_WhseActLine.FIND('-')) = True -> IF (lRec_WhseShipmHeader.FIND('-')) = True
    - Unresolved incoming values: par_fromHH
  - Incoming path 3: IF (lRec_WhseActHeader.FINDFIRST) = True -> IF (par_fromHH) = True -> IF (lRec_WhseActLine.FIND('-')) = False -> IF (lRec_WhseShipmHeader.FIND('-')) = True
    - Unresolved incoming values: par_fromHH
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.PickFinishedFromRegisteredPick

IF condition: NOT par_RegisteredPick.Finished
- Source: AllObjects.txt:2950970
- Table field references:
  - par_RegisteredPick -> Table 5772 (Registered Whse. Activity Hdr.).Finished [Field 50066, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_RegisteredPick.Finished
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_RegisteredPick."Assigned User ID" = ''
- Source: AllObjects.txt:2950975
- Table field references:
  - par_RegisteredPick -> Table 5772 (Registered Whse. Activity Hdr.).Assigned User ID [Field 4, Code50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT par_RegisteredPick.Finished) = True
    - Unresolved incoming values: par_RegisteredPick."Assigned User ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_RegWhseActLine.FIND('-')
- Source: AllObjects.txt:2950990
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = True
  - Incoming path 2: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseShipmHeader.FIND('-')
- Source: AllObjects.txt:2950996
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = True -> IF (lRec_RegWhseActLine.FIND('-')) = True
  - Incoming path 2: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = False -> IF (lRec_RegWhseActLine.FIND('-')) = True
  - Incoming path 3: IF (NOT par_RegisteredPick.Finished) = True -> IF (par_RegisteredPick."Assigned User ID" = '') = True -> IF (lRec_RegWhseActLine.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.RegisterWhseItemTrkgLine

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: AllObjects.txt:2950143
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 2950142)
    - WhseLNRequired := FALSE (source line 2950142)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToRegisterBase > 0
- Source: AllObjects.txt:2950150
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - QtyToRegisterBase := InitTempTrackingSpecification(WhseActivLine2,TempTrackingSpecification) (source line 2950146)
      - Upstream WhseActivLine2 has no tracked assignment on this path
      - Upstream TempTrackingSpecification has no tracked assignment on this path
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - QtyToRegisterBase := InitTempTrackingSpecification(WhseActivLine2,TempTrackingSpecification) (source line 2950146)
      - Upstream WhseActivLine2 has no tracked assignment on this path
      - Upstream TempTrackingSpecification has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement")
- Source: AllObjects.txt:2950151
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Pick - resolved; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True
    - Unresolved incoming values: WhseActivLine2."Activity Type"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (QtyToRegisterBase > 0) = True
    - Unresolved incoming values: WhseActivLine2."Activity Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipment,              WhseActivLine2."Whse. Document Type"::Production,              WhseActivLine2."Whse. Document Type"::Assembly]) OR          …
- Source: AllObjects.txt:2950156
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Source Type [Field 4, Integer]
- Option member: Whse. Document Type::Shipment - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Option member: Whse. Document Type::Production - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Option member: Whse. Document Type::Assembly - unverified; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Activity Type", WhseActivLine2."Source Type"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Activity Type", WhseActivLine2."Source Type"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = False
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Activity Type", WhseActivLine2."Source Type"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND              WhseActivLine2."Assemble to Order"
- Source: AllObjects.txt:2950163
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Assemble to Order [Field 900, Boolean]
- Option member: Whse. Document Type::Shipment - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Assemble to Order"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Assemble to Order"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = False -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True
    - Unresolved incoming values: WhseActivLine2."Whse. Document Type", WhseActivLine2."Assemble to Order"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseDocType2
- Source: AllObjects.txt:2950169
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement"
- Source: AllObjects.txt:2950189
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Shipment)
    - Unresolved incoming values: WhseActivLine2."Activity Type"
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Production)
    - Unresolved incoming values: WhseActivLine2."Activity Type"
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (QtyToRegisterBase > 0) = True -> IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Assembly)
    - Unresolved incoming values: WhseActivLine2."Activity Type"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseActivLine2."Source Type"
- Source: AllObjects.txt:2950190
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Source Type [Field 4, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Source Type" = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2950212
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Type [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Shipment) -> IF (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine2."Source Type" IN (DATABASE::"Prod. Order Component")
    - Unresolved incoming values: WhseActivLine."Source Type", DATABASE
  - Incoming path 2: IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Shipment) -> IF (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine2."Source Type" IN (DATABASE::"Assembly Line")
    - Unresolved incoming values: WhseActivLine."Source Type", DATABASE
  - Incoming path 3: IF ((WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::Pick) OR            (WhseActivLin…) = True -> IF ((WhseActivLine2."Whse. Document Type" IN             [WhseActivLine2."Whse. Document Type"::Shipmen…) = True -> IF ((WhseActivLine2."Whse. Document Type" = WhseActivLine2."Whse. Document Type"::Shipment) AND        …) = True -> CASE WhseDocType2 IN (WhseActivLine2."Whse. Document Type"::Shipment) -> IF (WhseActivLine2."Activity Type" = WhseActivLine2."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine2."Source Type" unmatched
    - Unresolved incoming values: WhseActivLine."Source Type", DATABASE
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.RegisterWhseJnlLine

IF condition: "Action Type" = "Action Type"::Take
- Source: AllObjects.txt:2949412
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2949422
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Action Type" = "Action Type"::Take) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Action Type" = "Action Type"::Take) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Activity Type"
- Source: AllObjects.txt:2949447
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: AllObjects.txt:2949475
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Action Type" = "Action Type"::Take) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE "Activity Type" IN ("Activity Type"::"Put-away")
  - Incoming path 2: IF ("Action Type" = "Action Type"::Take) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE "Activity Type" IN ("Activity Type"::Pick)
  - Incoming path 3: IF ("Action Type" = "Action Type"::Take) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE "Activity Type" IN ("Activity Type"::Movement)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.SetAssigned

IF condition: par_FromHH
- Source: AllObjects.txt:2951050
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: par_FromHH
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader."Assigned User ID" = ''
- Source: AllObjects.txt:2951053
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Assigned User ID [Field 4, Code50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_FromHH) = True
    - Unresolved incoming values: par_WhseActHeader."Assigned User ID"
  - Incoming path 2: IF (par_FromHH) = False
    - Unresolved incoming values: par_WhseActHeader."Assigned User ID"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader."Assignment Date" = 0D
- Source: AllObjects.txt:2951055
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Assignment Date [Field 5, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Date"
  - Incoming path 2: IF (par_FromHH) = False -> IF (par_WhseActHeader."Assigned User ID" = '') = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Date"
  - Incoming path 3: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = False
    - Unresolved incoming values: par_WhseActHeader."Assignment Date"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: par_WhseActHeader."Assignment Time" = 0T
- Source: AllObjects.txt:2951057
- Table field references:
  - par_WhseActHeader -> Table 5766 (Warehouse Activity Header).Assignment Time [Field 6, Time]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = True -> IF (par_WhseActHeader."Assignment Date" = 0D) = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Time"
  - Incoming path 2: IF (par_FromHH) = False -> IF (par_WhseActHeader."Assigned User ID" = '') = True -> IF (par_WhseActHeader."Assignment Date" = 0D) = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Time"
  - Incoming path 3: IF (par_FromHH) = True -> IF (par_WhseActHeader."Assigned User ID" = '') = False -> IF (par_WhseActHeader."Assignment Date" = 0D) = True
    - Unresolved incoming values: par_WhseActHeader."Assignment Time"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.SetPointer

IF condition: (WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          WhseActivLine."Assemble to Order"
- Source: AllObjects.txt:2950430
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Assemble to Order [Field 900, Boolean]
- Option member: Whse. Document Type::Shipment - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivLine."Whse. Document Type", WhseActivLine."Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseDocType2
- Source: AllObjects.txt:2950436
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement"
- Source: AllObjects.txt:2950493
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Receipt)
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 2: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Shipment)
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 3: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::"Internal Put-away")
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Source Type" = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2950499
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Type [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Receipt) -> IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") = True
    - Unresolved incoming values: WhseActivLine."Source Type", DATABASE
  - Incoming path 2: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Shipment) -> IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") = True
    - Unresolved incoming values: WhseActivLine."Source Type", DATABASE
  - Incoming path 3: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::"Internal Put-away") -> IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") = True
    - Unresolved incoming values: WhseActivLine."Source Type", DATABASE
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.SourceLineQtyBase

IF condition: (WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          WhseActivLine."Assemble to Order"
- Source: AllObjects.txt:2950306
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Type [Field 7306, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Assemble to Order [Field 900, Boolean]
- Option member: Whse. Document Type::Shipment - resolved; allowed values: [, Receipt, Shipment, Internal Put-away, Internal Pick, Production, Movement Worksheet, , Assembly]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivLine."Whse. Document Type", WhseActivLine."Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseDocType2
- Source: AllObjects.txt:2950312
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhsePostedRcptLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")
- Source: AllObjects.txt:2950314
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Line No. [Field 7308, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Receipt)
    - Unresolved incoming values: WhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShipmentLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")
- Source: AllObjects.txt:2950319
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Line No. [Field 7308, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Shipment)
    - Unresolved incoming values: WhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseIntPutAwayLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")
- Source: AllObjects.txt:2950324
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Line No. [Field 7308, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::"Internal Put-away")
    - Unresolved incoming values: WhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseIntPickLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Document Line No.")
- Source: AllObjects.txt:2950329
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document Line No. [Field 7308, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::"Internal Pick")
    - Unresolved incoming values: WhseActivLine."Whse. Document No.", WhseActivLine."Whse. Document Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderComponent.GET(                WhseActivLine."Source Subtype",WhseActivLine."Source No.",                WhseActivLine."Source Line No.",WhseActivLine."Source Subline No.")
- Source: AllObjects.txt:2950334
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subtype [Field 5, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source No. [Field 6, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Line No. [Field 7, Integer]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subline No. [Field 8, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Production)
    - Unresolved incoming values: WhseActivLine."Source Subtype", WhseActivLine."Source No.", WhseActivLine."Source Line No.", WhseActivLine."Source Subline No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyLine.GET(                WhseActivLine."Source Subtype",WhseActivLine."Source No.",                WhseActivLine."Source Line No.")
- Source: AllObjects.txt:2950340
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subtype [Field 5, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source No. [Field 6, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Line No. [Field 7, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Assembly)
    - Unresolved incoming values: WhseActivLine."Source Subtype", WhseActivLine."Source No.", WhseActivLine."Source Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseMovementWksh.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Source No.",                WhseActivLine."Location Code",WhseActivLine."Source Line No.")
- Source: AllObjects.txt:2950346
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Whse. Document No. [Field 7307, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source No. [Field 6, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Location Code [Field 11, Code10]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Line No. [Field 7, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::"Movement Worksheet")
    - Unresolved incoming values: WhseActivLine."Whse. Document No.", WhseActivLine."Source No.", WhseActivLine."Location Code", WhseActivLine."Source Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement"
- Source: AllObjects.txt:2950353
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Receipt) -> IF (WhsePostedRcptLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Docu…) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 2: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Receipt) -> IF (WhsePostedRcptLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Docu…) = False
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 3: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = True -> CASE WhseDocType2 IN (WhseActivLine."Whse. Document Type"::Shipment) -> IF (WhseShipmentLine.GET(                WhseActivLine."Whse. Document No.",WhseActivLine."Whse. Docume…) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseActivLine."Source Document"
- Source: AllObjects.txt:2950354
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Document [Field 9, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderComponent.GET(                  WhseActivLine."Source Subtype",WhseActivLine."Source No.",                  WhseActivLine."Source Line No.",WhseActivLine."Source Subline No.")
- Source: AllObjects.txt:2950356
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subtype [Field 5, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source No. [Field 6, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Line No. [Field 7, Integer]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subline No. [Field 8, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 unmatched -> IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine."Source Document" IN (WhseActivLine."Source Document"::"Prod. Consumption")
    - Unresolved incoming values: WhseActivLine."Source Subtype", WhseActivLine."Source No.", WhseActivLine."Source Line No.", WhseActivLine."Source Subline No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyLine.GET(                  WhseActivLine."Source Subtype",WhseActivLine."Source No.",                  WhseActivLine."Source Line No.")
- Source: AllObjects.txt:2950362
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Subtype [Field 5, Option]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source No. [Field 6, Code20]
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Line No. [Field 7, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 unmatched -> IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine."Source Document" IN (WhseActivLine."Source Document"::"Assembly Consumption")
    - Unresolved incoming values: WhseActivLine."Source Subtype", WhseActivLine."Source No.", WhseActivLine."Source Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine2.FIND('-')
- Source: AllObjects.txt:2950375
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivLine."Whse. Document Type" = WhseActivLine."Whse. Document Type"::Shipment) AND          …) = False -> CASE WhseDocType2 unmatched -> IF (WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement") = True -> CASE WhseActivLine."Source Document" IN (WhseActivLine."Source Document"::" ")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UndoPickFinished

IF condition: lRec_RegWhseActLine.FIND('-')
- Source: AllObjects.txt:2951028
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_WhseShipmHeader.FIND('-')
- Source: AllObjects.txt:2951034
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (lRec_RegWhseActLine.FIND('-')) = True
  - Incoming path 2: IF (lRec_RegWhseActLine.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateAssemblyLine

IF condition: QtyPerUOM = AssemblyLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2949861
- Table field references:
  - AssemblyLine -> Table 901 (Assembly Line).Qty. per Unit of Measure [Field 61, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUOM, AssemblyLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdatePostedWhseRcptLine

IF condition: QtyPerUOM = PostedWhseRcptLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2949780
- Table field references:
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Qty. per Unit of Measure [Field 30, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUOM, PostedWhseRcptLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateProdCompLine

IF condition: QtyPerUOM = ProdCompLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2949846
- Table field references:
  - ProdCompLine -> Table 5407 (Prod. Order Component).Qty. per Unit of Measure [Field 60, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUOM, ProdCompLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateSourceDocForInvtMovement

IF condition: (WhseActivityLine."Action Type" = WhseActivityLine."Action Type"::Take) OR          (WhseActivityLine."Source Document" = WhseActivityLine."Source Document"::" ")
- Source: AllObjects.txt:2950866
- Table field references:
  - WhseActivityLine -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
  - WhseActivityLine -> Table 5767 (Warehouse Activity Line).Source Document [Field 9, Option]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Option member: Source Document:: - resolved; allowed values: [, Sales Order, , , Sales Return Order, Purchase Order, , , Purchase Return Order, Inbound Transfer, Outbound Transfer, Prod. Consumption, Prod. Output, , , , , , Service Order, 
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivityLine."Action Type", WhseActivityLine."Source Document"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateTempBinContentBuffer

IF condition: NOT TempBinContentBuffer.GET("Location Code","Bin Code","Item No.","Variant Code",UOMCode,"Lot No.","Serial No.")
- Source: AllObjects.txt:2949898
- Assignment provenance: path_specific; symbolic only, not evaluated
    - UOMCode := WMSMgt.GetBaseUOM("Item No.") (source line 2949897)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Action Type" = "Action Type"::Take
- Source: AllObjects.txt:2949912
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempBinContentBuffer.GET("Location Code","Bin Code","Item No.","Variant Code",UOMCode,"Lot No."…) = True
  - Incoming path 2: IF (NOT TempBinContentBuffer.GET("Location Code","Bin Code","Item No.","Variant Code",UOMCode,"Lot No."…) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateTempTracking

IF condition: WhseActivLine."Source Type" = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2950748
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Type [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivLine."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.ISEMPTY
- Source: AllObjects.txt:2950759
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseActivLine."Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF (WhseActivLine."Source Type" = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWhseDocHeader

IF condition: PostedWhseRcptLine.FINDFIRST
- Source: AllObjects.txt:2949668
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostedWhseRcptLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"Completely Put Away"
- Source: AllObjects.txt:2949672
- Table field references:
  - PostedWhseRcptHeader -> Table 7318 (Posted Whse. Receipt Header).Document Status [Field 15, Option]
- Option member: Document Status::Completely Put Away - unverified; allowed values: [, Partially Put Away, Completely Put Away]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True
    - PostedWhseRcptHeader."Document Status" := PostedWhseRcptHeader.GetHeaderStatus(0) (source line 2949669)
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False
    - Unresolved incoming values: PostedWhseRcptHeader."Document Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseInternalPickLine.FINDFIRST
- Source: AllObjects.txt:2949687
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True
    - Unresolved incoming values: WhseInternalPickLine.FINDFIRST
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True
    - Unresolved incoming values: WhseInternalPickLine.FINDFIRST
  - Incoming path 3: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False
    - Unresolved incoming values: WhseInternalPickLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Status"::"Completely Picked"
- Source: AllObjects.txt:2949691
- Table field references:
  - WhseInternalPickHeader -> Table 7333 (Whse. Internal Pick Header).Document Status [Field 34, Option]
- Option member: Document Status::Completely Picked - unverified; allowed values: [, Partially Picked, Completely Picked]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True
    - WhseInternalPickHeader."Document Status" := WhseInternalPickHeader.GetDocumentStatus(0) (source line 2949688)
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True
    - WhseInternalPickHeader."Document Status" := WhseInternalPickHeader.GetDocumentStatus(0) (source line 2949688)
  - Incoming path 3: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False -> IF (WhseInternalPickLine.FINDFIRST) = True
    - WhseInternalPickHeader."Document Status" := WhseInternalPickHeader.GetDocumentStatus(0) (source line 2949688)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseInternalPutAwayLine.FINDFIRST
- Source: AllObjects.txt:2949707
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True
    - Unresolved incoming values: WhseInternalPutAwayLine.FINDFIRST
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True
    - Unresolved incoming values: WhseInternalPutAwayLine.FINDFIRST
  - Incoming path 3: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True
    - Unresolved incoming values: WhseInternalPutAwayLine.FINDFIRST
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Document Status"::"Completely Put Away"
- Source: AllObjects.txt:2949711
- Table field references:
  - WhseInternalPutAwayHeader -> Table 7331 (Whse. Internal Put-away Header).Document Status [Field 11, Option]
- Option member: Document Status::Completely Put Away - unverified; allowed values: [, Partially Put Away, Completely Put Away]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True
    - WhseInternalPutAwayHeader."Document Status" := WhseInternalPutAwayHeader.GetDocumentStatus(0) (source line 2949708)
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True
    - WhseInternalPutAwayHeader."Document Status" := WhseInternalPutAwayHeader.GetDocumentStatus(0) (source line 2949708)
  - Incoming path 3: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True
    - WhseInternalPutAwayHeader."Document Status" := WhseInternalPutAwayHeader.GetDocumentStatus(0) (source line 2949708)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrder."Completely Picked"
- Source: AllObjects.txt:2949726
- Table field references:
  - ProdOrder -> Table 5405 (Production Order).Completely Picked [Field 7300, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True
    - Unresolved incoming values: ProdOrder."Completely Picked"
  - Incoming path 2: IF (PostedWhseRcptLine.FINDFIRST) = False -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True
    - Unresolved incoming values: ProdOrder."Completely Picked"
  - Incoming path 3: IF (PostedWhseRcptLine.FINDFIRST) = True -> IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True
    - Unresolved incoming values: ProdOrder."Completely Picked"
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyHeader.CompletelyPicked
- Source: AllObjects.txt:2949737
- Table field references:
  - AssemblyHeader.CompletelyPicked: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True -> IF (ProdOrder."Completely Picked") = True
    - Unresolved incoming values: AssemblyHeader.CompletelyPicked
  - Incoming path 2: IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = True -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True -> IF (ProdOrder."Completely Picked") = True
    - Unresolved incoming values: AssemblyHeader.CompletelyPicked
  - Incoming path 3: IF (PostedWhseRcptHeader."Document Status" =                  PostedWhseRcptHeader."Document Status"::"…) = False -> IF (WhseInternalPickLine.FINDFIRST) = True -> IF (WhseInternalPickHeader."Document Status" =                    WhseInternalPickHeader."Document Stat…) = True -> IF (WhseInternalPutAwayLine.FINDFIRST) = True -> IF (WhseInternalPutAwayHeader."Document Status" =                    WhseInternalPutAwayHeader."Documen…) = True -> IF (ProdOrder."Completely Picked") = True
    - Unresolved incoming values: AssemblyHeader.CompletelyPicked
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWhseIntPickLine

IF condition: WhseInternalPickLine."Qty. (Base)" =          WhseInternalPickLine."Qty. Picked (Base)" + QtyToHandleBase
- Source: AllObjects.txt:2949795
- Table field references:
  - WhseInternalPickLine.Qty. (Base) Qty. Picked (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseInternalPickLine."Qty. (Base)", WhseInternalPickLine."Qty. Picked (Base)", QtyToHandleBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyPerUOM = WhseInternalPickLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2949802
- Table field references:
  - WhseInternalPickLine -> Table 7334 (Whse. Internal Pick Line).Qty. per Unit of Measure [Field 30, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseInternalPickLine."Qty. (Base)" =          WhseInternalPickLine."Qty. Picked (Base)" + QtyToHand…) = False
    - Unresolved incoming values: QtyPerUOM, WhseInternalPickLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWhseIntPutAwayLine

IF condition: WhseInternalPutAwayLine."Qty. (Base)" =          WhseInternalPutAwayLine."Qty. Put Away (Base)" + QtyToHandleBase
- Source: AllObjects.txt:2949819
- Table field references:
  - WhseInternalPutAwayLine.Qty. (Base) Qty. Put Away (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseInternalPutAwayLine."Qty. (Base)", WhseInternalPutAwayLine."Qty. Put Away (Base)", QtyToHandleBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyPerUOM = WhseInternalPutAwayLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2949826
- Table field references:
  - WhseInternalPutAwayLine -> Table 7332 (Whse. Internal Put-away Line).Qty. per Unit of Measure [Field 30, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseInternalPutAwayLine."Qty. (Base)" =          WhseInternalPutAwayLine."Qty. Put Away (Base)" + Q…) = False
    - Unresolved incoming values: QtyPerUOM, WhseInternalPutAwayLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWhseShptLine

IF condition: QtyPerUOM = WhseShptLine."Qty. per Unit of Measure"
- Source: AllObjects.txt:2949753
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. per Unit of Measure [Field 30, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUOM, WhseShptLine."Qty. per Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Completely Picked" AND (WhseShptLine."Qty. Picked" <> WhseShptLine.Quantity)
- Source: AllObjects.txt:2949763
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Completely Picked [Field 46, Boolean]
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. Picked [Field 23, Decimal]
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyPerUOM = WhseShptLine."Qty. per Unit of Measure") = True
    - WhseShptLine."Completely Picked" := (WhseShptLine."Qty. Picked" = WhseShptLine.Quantity) OR (WhseShptLine."Qty. Picked (Base)" = WhseShptLine."Qty. (Base)") (source line 2949759)
      - Upstream WhseShptLine."Qty. Picked" has no tracked assignment on this path
      - Upstream WhseShptLine.Quantity has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Picked", WhseShptLine.Quantity
  - Incoming path 2: IF (QtyPerUOM = WhseShptLine."Qty. per Unit of Measure") = False
    - WhseShptLine."Completely Picked" := (WhseShptLine."Qty. Picked" = WhseShptLine.Quantity) OR (WhseShptLine."Qty. Picked (Base)" = WhseShptLine."Qty. (Base)") (source line 2949759)
      - Upstream WhseShptLine."Qty. Picked" has no tracked assignment on this path
      - Upstream WhseShptLine.Quantity has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Picked", WhseShptLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWhseSourceDocLine

IF condition: ("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order"
- Source: AllObjects.txt:2949595
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseDocType2
- Source: AllObjects.txt:2949599
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)
- Source: AllObjects.txt:2949601
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Shipment)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)
- Source: AllObjects.txt:2949608
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::"Internal Pick")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)
- Source: AllObjects.txt:2949615
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Production)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)
- Source: AllObjects.txt:2949622
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Assembly)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Action Type" <> "Action Type"::Place
- Source: AllObjects.txt:2949629
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Receipt)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Action Type" <> "Action Type"::Take
- Source: AllObjects.txt:2949636
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::"Internal Put-away")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Activity Type" = WhseActivLine."Activity Type"::"Invt. Movement"
- Source: AllObjects.txt:2949645
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Activity Type [Field 1, Option]
- Option member: Activity Type::Invt. Movement - unverified; allowed values: [, Put-away, Pick, Movement, Invt. Put-away, Invt. Pick, Invt. Movement]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::Shipment) -> IF (("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 2: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::Shipment) -> IF (("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)) = False
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - Incoming path 3: IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::"Internal Pick") -> IF (("Action Type" <> "Action Type"::Take) AND ("Breakbulk No." = 0)) = True
    - Unresolved incoming values: WhseActivLine."Activity Type"
  - 23 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7307.UpdateWindow

IF condition: NOT HideDialog
- Source: AllObjects.txt:2950800
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ControlNo
- Source: AllObjects.txt:2950801
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5402.GetQtyPerUnitOfMeasure

IF condition: UnitOfMeasureCode IN [Item."Base Unit of Measure",'']
- Source: AllObjects.txt:2865846
- Table field references:
  - Item -> Table 27 (Item).Base Unit of Measure [Field 8, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UnitOfMeasureCode, Item."Base Unit of Measure"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."No." <> ItemUnitOfMeasure."Item No.") OR          (UnitOfMeasureCode <> ItemUnitOfMeasure.Code)
- Source: AllObjects.txt:2865848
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

### Codeunit 7312.CalcQtyOnOutboundBins

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2954239
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutBoundFilter <> ''
- Source: AllObjects.txt:2954246
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True
    - OutBoundFilter := SetOutBoundFilter(Location) (source line 2954245)
      - Upstream Location has no tracked assignment on this path
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False
    - OutBoundFilter := SetOutBoundFilter(Location) (source line 2954245)
      - Upstream Location has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Pick"
- Source: AllObjects.txt:2954254
- Table field references:
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False
    - Unresolved incoming values: Location."Require Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:2954261
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Qty. Outstanding (Base)" < QtyOnOutboundBins
- Source: AllObjects.txt:2954271
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. Outstanding (Base) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2954270)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2954270)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2954270)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.GetBinTypeFilter

IF condition: FIND('-')
- Source: AllObjects.txt:2954297
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Filter <> ''
- Source: AllObjects.txt:2954301
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
    - Unresolved incoming values: Filter
  - Incoming path 2: IF (FIND('-')) = False
    - Unresolved incoming values: Filter
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcLineReservedQtyOnInvt

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2956009
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Serial No." <> ''
- Source: AllObjects.txt:2956017
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservEntry."Serial No."
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: ReservEntry."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Lot No." <> ''
- Source: AllObjects.txt:2956019
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."Lot No."
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True
    - Unresolved incoming values: ReservEntry."Lot No."
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False
    - Unresolved incoming values: ReservEntry."Lot No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FIND('-')
- Source: AllObjects.txt:2956021
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2956028
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SerialNo
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: SerialNo
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: AllObjects.txt:2956030
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: LotNo
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.FIND('-')
- Source: AllObjects.txt:2956032
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
  - Incoming path 3: IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HandleResPickAndShipQty
- Source: AllObjects.txt:2956038
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True -> IF (ReservEntry2.FIND('-')) = True
    - Unresolved incoming values: HandleResPickAndShipQty
  - Incoming path 2: IF (ReservEntry."Serial No." <> '') = True -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True -> IF (ReservEntry2.FIND('-')) = True
    - Unresolved incoming values: HandleResPickAndShipQty
  - Incoming path 3: IF (ReservEntry."Serial No." <> '') = False -> IF (ReservEntry."Lot No." <> '') = True -> IF (ReservEntry.FIND('-')) = True -> IF (SerialNo <> '') = True -> IF (LotNo <> '') = True -> IF (ReservEntry2.FIND('-')) = True
    - Unresolved incoming values: HandleResPickAndShipQty
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcQtyOnDedicatedBins

IF condition: LotNo <> ''
- Source: AllObjects.txt:2956277
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2956279
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcReservQtyOnPicksShips

IF condition: ReservEntry.FINDSET
- Source: AllObjects.txt:2956062
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntryBuffer.FIND
- Source: AllObjects.txt:2956065
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: TempReservEntryBuffer.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntryBuffer.FINDSET
- Source: AllObjects.txt:2956072
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF (TempReservEntryBuffer.FIND) = True
    - Unresolved incoming values: TempReservEntryBuffer.FINDSET
  - Incoming path 2: IF (ReservEntry.FINDSET) = True -> IF (TempReservEntryBuffer.FIND) = False
    - Unresolved incoming values: TempReservEntryBuffer.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.AuthorizeSalesDoc

IF condition: NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")
- Source: AllObjects.txt:2825757
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Payment Method Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",            SalesHeader."No.",            DOPaymentTransLogEntry)
- Source: AllObjects.txt:2825762
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AuthorizationRequired
- Source: AllObjects.txt:2825771
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True
    - Unresolved incoming values: AuthorizationRequired
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True
    - Unresolved incoming values: AuthorizationRequired
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False
    - Unresolved incoming values: AuthorizationRequired
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AmountToCapture = 0
- Source: AllObjects.txt:2825779
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True
    - AmountToCapture := CalcSalesDocAmount(SalesHeader,AuthorizationRequired) (source line 2825772)
      - Upstream SalesHeader has no tracked assignment on this path
      - Upstream AuthorizationRequired has no tracked assignment on this path
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True
    - AmountToCapture := CalcSalesDocAmount(SalesHeader,AuthorizationRequired) (source line 2825772)
      - Upstream SalesHeader has no tracked assignment on this path
      - Upstream AuthorizationRequired has no tracked assignment on this path
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True
    - AmountToCapture := CalcSalesDocAmount(SalesHeader,AuthorizationRequired) (source line 2825772)
      - Upstream SalesHeader has no tracked assignment on this path
      - Upstream AuthorizationRequired has no tracked assignment on this path
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",            SalesHeader."No.",            DOPaymentTransLogEntry)
- Source: AllObjects.txt:2825791
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AmountToCapture > DOPaymentTransLogEntry.Amount
- Source: AllObjects.txt:2825796
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Amount [Field 9, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True
    - AmountToCapture := AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",           SalesHeader."Posting Date") (source line 2825782)
      - Depends on AmountToCapture assigned AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",    … at line 2825782
      - Upstream SalesHeader."Currency Code" has no tracked assignment on this path
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True
    - AmountToCapture := AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",           SalesHeader."Posting Date") (source line 2825782)
      - Depends on AmountToCapture assigned AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",    … at line 2825782
      - Upstream SalesHeader."Currency Code" has no tracked assignment on this path
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True
    - AmountToCapture := AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",           SalesHeader."Posting Date") (source line 2825782)
      - Depends on AmountToCapture assigned AmountToCapture +         CalcAmountToAuthorize(           AmountToCapture,           SalesHeader."Currency Code",           SalesHeader."Currency Factor",    … at line 2825782
      - Upstream SalesHeader."Currency Code" has no tracked assignment on this path
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.GET(DOPaymentTransLogEntryNo)
- Source: AllObjects.txt:2825819
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True -> IF (AmountToCapture > DOPaymentTransLogEntry.Amount) = True
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           SalesHeader."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 2825812)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream SalesHeader."Credit Card No." has no tracked assignment on this path
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = True -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True -> IF (AmountToCapture > DOPaymentTransLogEntry.Amount) = True
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           SalesHeader."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 2825812)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream SalesHeader."Credit Card No." has no tracked assignment on this path
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(            SalesHeader."Document Type",          …) = False -> IF (AuthorizationRequired) = True -> IF (AmountToCapture = 0) = True -> IF (DOPaymentTransLogMgt.FindValidAuthorizationEntry(            SalesHeader."Document Type",          …) = True -> IF (AmountToCapture > DOPaymentTransLogEntry.Amount) = True
    - DOPaymentTransLogEntryNo := DOPaymentIntegrationMgt.AuthorizePayment(           DOPaymentTransLogEntry,           SalesHeader."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 2825812)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream SalesHeader."Credit Card No." has no tracked assignment on this path
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.IsAuthorizationRequired

IF condition: DOPaymentSetup.GET
- Source: AllObjects.txt:2826161
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.IsValidPaymentMethod

IF condition: PaymentMethod.GET(PaymentMethodCode)
- Source: AllObjects.txt:2826169
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PaymentMethodCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5766.InsertToLog

IF condition: STRLEN(lVar_ReasonCode) > 1
- Source: AllObjects.txt:153074
- Assignment provenance: path_specific; symbolic only, not evaluated
    - lVar_ReasonCode := MyWindow.InputBox(par_Text, 'INPUT', '', 300, 100) (source line 153072)
      - Upstream par_Text has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: lRec_Log.FINDLAST
- Source: AllObjects.txt:153077
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (STRLEN(lVar_ReasonCode) > 1) = True
    - Unresolved incoming values: lRec_Log.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5767.AutofillQtyToHandle

IF condition: FIND('-')
- Source: AllObjects.txt:153754
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Handle (Base)" <> "Qty. Outstanding (Base)"
- Source: AllObjects.txt:153757
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True
  - Incoming path 2: IF (FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NotEnough
- Source: AllObjects.txt:153761
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True
    - Unresolved incoming values: NotEnough
  - Incoming path 2: IF (FIND('-')) = False -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True
    - Unresolved incoming values: NotEnough
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = False
    - Unresolved incoming values: NotEnough
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. to Handle" < "Qty. Outstanding"
- Source: AllObjects.txt:153762
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True -> IF (NOT NotEnough) = True
  - Incoming path 2: IF (FIND('-')) = False -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True -> IF (NOT NotEnough) = True
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = False -> IF (NOT NotEnough) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NotEnough
- Source: AllObjects.txt:153766
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True -> IF (NOT NotEnough) = True -> IF ("Qty. to Handle" < "Qty. Outstanding") = True
    - NotEnough := TRUE (source line 153763)
  - Incoming path 2: IF (FIND('-')) = False -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = True -> IF (NOT NotEnough) = True -> IF ("Qty. to Handle" < "Qty. Outstanding") = True
    - NotEnough := TRUE (source line 153763)
  - Incoming path 3: IF (FIND('-')) = True -> IF ("Qty. to Handle (Base)" <> "Qty. Outstanding (Base)") = False -> IF (NOT NotEnough) = True -> IF ("Qty. to Handle" < "Qty. Outstanding") = True
    - NotEnough := TRUE (source line 153763)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5767.CheckBinInSourceDoc

IF condition: NOT (("Activity Type" = "Activity Type"::"Invt. Movement") AND               ("Action Type" = "Action Type"::Place) AND               ("Source Type" <> 0))
- Source: AllObjects.txt:153952
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Source Type"
- Source: AllObjects.txt:153958
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5767.CheckWhseDocLine

IF condition: "Bin Code" <> ''
- Source: AllObjects.txt:153890
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Breakbulk No." <> 0
- Source: AllObjects.txt:153891
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)
- Source: AllObjects.txt:153893
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = True
  - Incoming path 2: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order"
- Source: AllObjects.txt:153896
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = True -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True
  - Incoming path 2: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = False -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: WhseDocType2
- Source: AllObjects.txt:153900
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:153914
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = False -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True -> IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Production)
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:153922
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = False -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True -> IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = False -> CASE WhseDocType2 IN ("Whse. Document Type"::Assembly)
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Activity Type" = "Activity Type"::"Put-away") AND            ("Action Type" = "Action Type"::Take)
- Source: AllObjects.txt:153929
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = True -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True -> IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::Shipment)
  - Incoming path 2: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = True -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True -> IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::"Internal Pick")
  - Incoming path 3: IF ("Bin Code" <> '') = True -> IF ("Breakbulk No." <> 0) = True -> IF (("Activity Type" = "Activity Type"::Pick) AND            ("Action Type" = "Action Type"::Place)) = True -> IF (("Whse. Document Type" = "Whse. Document Type"::Shipment) AND "Assemble to Order") = True -> CASE WhseDocType2 IN ("Whse. Document Type"::Production) -> IF (Location."Directed Put-away and Pick") = True
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Whse. Document Type"
- Source: AllObjects.txt:153932
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.CheckDecreaseBinContent

IF condition: "Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]
- Source: AllObjects.txt:191304
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = Location."Adjustment Bin Code"
- Source: AllObjects.txt:191308
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Allow Breakbulk"
- Source: AllObjects.txt:191321
- Table field references:
  - Location -> Table 14 (Location).Allow Breakbulk [Field 7308, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: Location."Allow Breakbulk"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False
    - Unresolved incoming values: Location."Allow Breakbulk"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToPickBase < QtyBase
- Source: AllObjects.txt:191330
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 191329)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 191329)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 191329)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToPick = Qty
- Source: AllObjects.txt:191333
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 191332)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 191332)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 191332)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7318.GetHeaderStatus

IF condition: FIND('-')
- Source: AllObjects.txt:194720
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7319.GetLineStatus

IF condition: "Qty. Put Away" > 0
- Source: AllObjects.txt:195022
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Put Away" < Quantity
- Source: AllObjects.txt:195023
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Put Away" > 0) = True
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7320.GetDocumentStatus

IF condition: LineNo <> 0
- Source: AllObjects.txt:195517
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShptLine.FINDFIRST
- Source: AllObjects.txt:195519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False
    - Unresolved incoming values: WhseShptLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: AllObjects.txt:195523
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: AllObjects.txt:195527
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: AllObjects.txt:195531
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: AllObjects.txt:195533
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: AllObjects.txt:195540
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (LineNo <> 0) = False -> IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (LineNo <> 0) = True -> IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine.FINDFIRST
- Source: AllObjects.txt:195542
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 2: IF (NOT WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - Incoming path 3: IF (NOT WhseShptLine.FINDFIRST) = False -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True -> IF (WhseShptLine.FINDFIRST) = True
    - Unresolved incoming values: WhseShptLine.FINDFIRST
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7321.CalcStatusShptLine

IF condition: (Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")
- Source: AllObjects.txt:196355
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Shipped" > 0
- Source: AllObjects.txt:196357
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True
  - Incoming path 2: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")
- Source: AllObjects.txt:196359
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = False -> IF ("Qty. Shipped" > 0) = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = False
    - Unresolved incoming values: Quantity
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Picked" > 0
- Source: AllObjects.txt:196361
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = True -> IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) = True
  - Incoming path 2: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = False -> IF ("Qty. Shipped" > 0) = True -> IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) = True
  - Incoming path 3: IF ((Quantity = "Qty. Shipped") OR ("Qty. (Base)" = "Qty. Shipped (Base)")) = True -> IF ("Qty. Shipped" > 0) = False -> IF ((Quantity = "Qty. Picked") OR ("Qty. (Base)" = "Qty. Picked (Base)")) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7331.GetDocumentStatus

IF condition: NOT FINDFIRST
- Source: AllObjects.txt:198890
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:198894
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:198898
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = False
    - Unresolved incoming values: FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:198900
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = False -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7332.CalcStatusPutAwayLine

IF condition: (Quantity <> 0) AND (Quantity = "Qty. Put Away")
- Source: AllObjects.txt:199339
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Put Away" > 0
- Source: AllObjects.txt:199341
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity <> 0) AND (Quantity = "Qty. Put Away")) = True
  - Incoming path 2: IF ((Quantity <> 0) AND (Quantity = "Qty. Put Away")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7333.GetDocumentStatus

IF condition: NOT FINDFIRST
- Source: AllObjects.txt:199958
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:199962
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:199966
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = False
    - Unresolved incoming values: FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDFIRST
- Source: AllObjects.txt:199968
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF (FINDFIRST) = True -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF (FINDFIRST) = False -> IF (FINDFIRST) = True
    - Unresolved incoming values: FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7334.CalcStatusPickLine

IF condition: (Quantity <> 0) AND (Quantity = "Qty. Picked")
- Source: AllObjects.txt:200409
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Picked" > 0
- Source: AllObjects.txt:200411
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Quantity <> 0) AND (Quantity = "Qty. Picked")) = True
  - Incoming path 2: IF ((Quantity <> 0) AND (Quantity = "Qty. Picked")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CheckIncreaseBin

IF condition: "Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]
- Source: AllObjects.txt:203533
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Code = Location."Adjustment Bin Code"
- Source: AllObjects.txt:203537
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True
    - Unresolved incoming values: Code, Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Code, Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: AllObjects.txt:203540
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: ItemNo
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: ItemNo
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False
    - Unresolved incoming values: ItemNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckWhseClass(ItemNo,IgnoreError)
- Source: AllObjects.txt:203541
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True
    - Unresolved incoming values: ItemNo, IgnoreError
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))
- Source: AllObjects.txt:203544
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True
    - Unresolved incoming values: Qty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max. Capacity",             Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap."]
- Source: AllObjects.txt:203545
- Table field references:
  - Location -> Table 14 (Location).Bin Capacity Policy [Field 7309, Option]
- Option member: Bin Capacity Policy::Allow More Than Max. Capacity - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Option member: Bin Capacity Policy::Prohibit More Than Max. Cap. - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledbyPosting
- Source: AllObjects.txt:203550
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
    - Unresolved incoming values: CalledbyPosting
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)
- Source: AllObjects.txt:203555
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 203551)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 203551
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - Incoming path 2: IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 203551)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 203551
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - Incoming path 3: IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 203551)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 203551
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Maximum Weight" <> 0) AND (PutawayWeight > AvailableWeight)
- Source: AllObjects.txt:203561
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - Incoming path 2: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - Incoming path 3: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CheckWhseClass

IF condition: ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")
- Source: AllObjects.txt:203454
- Table field references:
  - Item -> Table 27 (Item).Item Category Code [Field 5702, Code10]
  - Item -> Table 27 (Item).Product Group Code [Field 5704, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Category Code", Item."Product Group Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IgnoreError
- Source: AllObjects.txt:203455
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 2: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = False
    - Unresolved incoming values: IgnoreError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: AllObjects.txt:2797045
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: AllObjects.txt:2797048
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: AllObjects.txt:2797049
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: AllObjects.txt:2797053
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False
    - Unresolved incoming values: NoSeriesLine.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: AllObjects.txt:2797054
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.ISEMPTY
- Source: AllObjects.txt:2797057
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")
- Source: AllObjects.txt:2797068
- Table field references:
  - NoSeries -> Table 308 (No. Series).Date Order [Field 5, Boolean]
  - NoSeriesLine -> Table 309 (No. Series Line).Last Date Used [Field 10, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - Incoming path 3: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True
    - Unresolved incoming values: NoSeries."Date Order", SeriesDate, NoSeriesLine."Last Date Used"
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: AllObjects.txt:2797069
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True -> IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Last No. Used" = ''
- Source: AllObjects.txt:2797076
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 2: IF (ModifySeries) = True -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - Incoming path 3: IF (ModifySeries) = False -> IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True
    - Unresolved incoming values: NoSeriesLine."Last No. Used"
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')
- Source: AllObjects.txt:2797077
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Starting No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = True
    - Unresolved incoming values: NoErrorsOrWarnings, NoSeriesLine."Starting No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeriesLine."Increment-by No." <= 1
- Source: AllObjects.txt:2797082
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Increment-by No. [Field 7, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 2: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - Incoming path 3: IF (NOT NoSeriesLine.FINDFIRST) = True -> IF (NoErrorsOrWarnings) = True -> IF (NOT NoSeriesLine.ISEMPTY) = True -> IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) = True -> IF (NoErrorsOrWarnings) = True -> IF (NoSeriesLine."Last No. Used" = '') = False
    - Unresolved incoming values: NoSeriesLine."Increment-by No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")
- Source: AllObjects.txt:2797086
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 2797080)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: AllObjects.txt:2797089
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND          (NoSeriesCode <> WarningNoSeriesCode) AND          (TryNoSeriesCode = …
- Source: AllObjects.txt:2797095
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Warning No. [Field 6, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: NoSeriesLine."Ending No.", NoSeriesLine."Warning No.", NoSeriesLine."Last No. Used", NoSeriesCode, WarningNoSeriesCode, TryNoSeriesCode
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: AllObjects.txt:2797101
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 2: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - Incoming path 3: CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True
    - Unresolved incoming values: NoErrorsOrWarnings
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: AllObjects.txt:2797110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - 63 additional incoming paths omitted.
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

### Codeunit 7302.CheckPutAwayAvailability

IF condition: ValueToPutAway <= ValueAvailable
- Source: AllObjects.txt:2947354
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueToPutAway, ValueAvailable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Prohibit
- Source: AllObjects.txt:2947356
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueToPutAway <= ValueAvailable) = True
    - Unresolved incoming values: Prohibit
  - Incoming path 2: IF (ValueToPutAway <= ValueAvailable) = False
    - Unresolved incoming values: Prohibit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(            STRSUBSTNO(              Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,              CheckTableCaption,BinCode) + STRSUBSTNO(Text002,CheckTableCaption),FALSE)
- Source: AllObjects.txt:2947362
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueToPutAway <= ValueAvailable) = True -> IF (Prohibit) = True
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - Incoming path 2: IF (ValueToPutAway <= ValueAvailable) = False -> IF (Prohibit) = True
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - Incoming path 3: IF (ValueToPutAway <= ValueAvailable) = True -> IF (Prohibit) = False
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetItem

IF condition: ItemNo = Item."No."
- Source: AllObjects.txt:2947476
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2947480
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo = Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (ItemNo = Item."No.") = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcResidualPickedQty

IF condition: NOT WhseEntry.FINDSET
- Source: AllObjects.txt:2955014
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.FilterWhseEntry

IF condition: LotNo <> ''
- Source: AllObjects.txt:2955000
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2955002
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True
    - Unresolved incoming values: SerialNo
  - Incoming path 2: IF (LotNo <> '') = False
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExcludeDedicatedBinContent
- Source: AllObjects.txt:2955004
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LotNo <> '') = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ExcludeDedicatedBinContent
  - Incoming path 2: IF (LotNo <> '') = False -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ExcludeDedicatedBinContent
  - Incoming path 3: IF (LotNo <> '') = True -> IF (SerialNo <> '') = False
    - Unresolved incoming values: ExcludeDedicatedBinContent
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:2953623
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:2953626
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcLineReservQtyOnPicksShips

IF condition: SourceType <> DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2956093
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2956108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType <> DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (SourceType <> DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2956123
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType <> DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 2: IF (SourceType <> DATABASE::"Prod. Order Component") = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: SourceType, DATABASE
  - Incoming path 3: IF (SourceType <> DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: SourceType, DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: -ReservedQtyBase > (PickedNotYetShippedQty + OutstandingQtyOnPickLines)
- Source: AllObjects.txt:2956132
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType <> DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservedQtyBase, PickedNotYetShippedQty, OutstandingQtyOnPickLines
  - Incoming path 2: IF (SourceType <> DATABASE::"Prod. Order Component") = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservedQtyBase, PickedNotYetShippedQty, OutstandingQtyOnPickLines
  - Incoming path 3: IF (SourceType <> DATABASE::"Prod. Order Component") = True -> IF (SourceType = DATABASE::"Prod. Order Component") = False -> IF (SourceType = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservedQtyBase, PickedNotYetShippedQty, OutstandingQtyOnPickLines
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CalcAmountToAuthorize

IF condition: AmountBase <> 0
- Source: AllObjects.txt:2826221
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AmountBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentSetup."Charge Value" <> 0
- Source: AllObjects.txt:2826223
- Table field references:
  - DOPaymentSetup -> Table 826 (DO Payment Setup).Charge Value [Field 6, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True
    - Unresolved incoming values: DOPaymentSetup."Charge Value"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:2826224
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True -> IF (DOPaymentSetup."Charge Value" <> 0) = True
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DOPaymentSetup."Charge Type"
- Source: AllObjects.txt:2826233
- Table field references:
  - DOPaymentSetup -> Table 826 (DO Payment Setup).Charge Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxChargeAmount > 0) AND (ChargeAmount > MaxChargeAmount)
- Source: AllObjects.txt:2826237
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True -> IF (DOPaymentSetup."Charge Value" <> 0) = True -> IF (CurrencyCode = '') = False -> CASE DOPaymentSetup."Charge Type" IN (DOPaymentSetup."Charge Type"::Percent)
    - ChargeAmount := ROUND(AmountBase * DOPaymentSetup."Charge Value" / 100,Currency."Amount Rounding Precision") (source line 2826236)
      - Upstream AmountBase has no tracked assignment on this path
      - Upstream DOPaymentSetup."Charge Value" has no tracked assignment on this path
    - Unresolved incoming values: MaxChargeAmount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrencyCode <> ''
- Source: AllObjects.txt:2826243
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (AmountBase <> 0) = True -> IF (DOPaymentSetup."Charge Value" <> 0) = True -> IF (CurrencyCode = '') = False -> CASE DOPaymentSetup."Charge Type" IN (DOPaymentSetup."Charge Type"::Fixed)
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CalcSalesDocAmount

IF condition: SalesHeader."Currency Code" = ''
- Source: AllObjects.txt:2826289
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AuthorizationRequired
- Source: AllObjects.txt:2826303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesHeader."Currency Code" = '') = True
    - Unresolved incoming values: AuthorizationRequired
  - Incoming path 2: IF (SalesHeader."Currency Code" = '') = False
    - Unresolved incoming values: AuthorizationRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CheckAssociatedDoc

IF condition: NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")
- Source: AllObjects.txt:2826366
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Payment Method Code [Field 104, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesHeader."Payment Method Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesHeader."Document Type"
- Source: AllObjects.txt:2826369
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET
- Source: AllObjects.txt:2826376
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice)
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")
- Source: AllObjects.txt:2826379
- Table field references:
  - SalesHeader2 -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesShptLine -> Table 111 (Sales Shipment Line).Order No. [Field 65, Code20]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesShptLine."Order No."
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = False
    - Unresolved incoming values: SalesHeader2."Document Type", SalesShptLine."Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type",SalesHeader."No.",                        DOPaymentTransLogEntry)
- Source: AllObjects.txt:2826380
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = False -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindValidAuthorizationEntry(                        SalesHeader."Document Type",                        SalesHeader2."No.",                        DOPaymentTransLogEntry)
- Source: AllObjects.txt:2826390
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader2 -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type…) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = False -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type…) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Invoice) -> IF (SalesLine.FINDSET) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Order,SalesShptLine."Order No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                        SalesHeader."Document Type…) = False
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FINDSET
- Source: AllObjects.txt:2826404
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order)
    - Unresolved incoming values: SalesLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesShptLine.FINDSET
- Source: AllObjects.txt:2826408
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True
    - Unresolved incoming values: SalesShptLine.FINDSET
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False
    - Unresolved incoming values: SalesShptLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine2.FINDFIRST
- Source: AllObjects.txt:2826412
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True
    - Unresolved incoming values: SalesLine2.FINDFIRST
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True
    - Unresolved incoming values: SalesLine2.FINDFIRST
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False
    - Unresolved incoming values: SalesLine2.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")
- Source: AllObjects.txt:2826413
- Table field references:
  - SalesHeader2 -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesLine2 -> Table 37 (Sales Line).Document No. [Field 3, Code20]
- Option member: Document Type::Invoice - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesLine2."Document No."
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesLine2."Document No."
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False -> IF (SalesLine2.FINDFIRST) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesLine2."Document No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Document Type",                              SalesHeader."No.",                              DOPaymentTransLogEntry)
- Source: AllObjects.txt:2826414
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 2: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - Incoming path 3: IF (NOT IsValidPaymentMethod(SalesHeader."Payment Method Code")) = False -> CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True
    - Unresolved incoming values: SalesHeader."Document Type", SalesHeader."No.", DOPaymentTransLogEntry
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogMgt.FindValidAuthorizationEntry(                              SalesHeader2."Document Type",                              SalesHeader2."No.",                              DOPaymentTransLogEntry)
- Source: AllObjects.txt:2826425
- Table field references:
  - SalesHeader2 -> Table 36 (Sales Header).Document Type [Field 1, Option]
  - SalesHeader2 -> Table 36 (Sales Header).No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Documen…) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 2: CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = False -> IF (SalesShptLine.FINDSET) = True -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Documen…) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - Incoming path 3: CASE SalesHeader."Document Type" IN (SalesHeader."Document Type"::Order) -> IF (SalesLine.FINDSET) = True -> IF (SalesShptLine.FINDSET) = False -> IF (SalesLine2.FINDFIRST) = True -> IF (SalesHeader2.GET(SalesHeader2."Document Type"::Invoice,SalesLine2."Document No.")) = True -> IF (DOPaymentTransLogMgt.FindPostingNotFinishedEntry(                              SalesHeader."Documen…) = True
    - Unresolved incoming values: SalesHeader2."Document Type", SalesHeader2."No.", DOPaymentTransLogEntry
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.CheckSalesDoc

IF condition: BankAccount."Currency Code" <> SalesHeader."Currency Code"
- Source: AllObjects.txt:2826088
- Table field references:
  - BankAccount -> Table 270 (Bank Account).Currency Code [Field 22, Code10]
  - SalesHeader -> Table 36 (Sales Header).Currency Code [Field 32, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BankAccount."Currency Code", SalesHeader."Currency Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FindCurrencyCode

IF condition: CurrencyCode = ''
- Source: AllObjects.txt:2826524
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.FinishTransaction

IF condition: DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed
- Source: AllObjects.txt:2826510
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Failed - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DOPaymentTransLogEntry.Amount <> 0
- Source: AllObjects.txt:2826511
- Table field references:
  - DOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Amount [Field 9, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DOPaymentTransLogEntry."Transaction Result" = DOPaymentTransLogEntry."Transaction Result"::Failed) = True
    - Unresolved incoming values: DOPaymentTransLogEntry.Amount
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.InitTransaction

IF condition: PaymentSetupLoaded
- Source: AllObjects.txt:2826493
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PaymentSetupLoaded
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TestMessageShown AND DOPaymentConnectionSetup."Run in Test Mode"
- Source: AllObjects.txt:2826499
- Table field references:
  - DOPaymentConnectionSetup -> Table 825 (DO Payment Connection Setup).Run in Test Mode [Field 4, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PaymentSetupLoaded) = True
    - Unresolved incoming values: TestMessageShown, DOPaymentConnectionSetup."Run in Test Mode"
  - Incoming path 2: IF (PaymentSetupLoaded) = False
    - Unresolved incoming values: TestMessageShown, DOPaymentConnectionSetup."Run in Test Mode"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 825.VoidSalesDoc

IF condition: VoidDOPaymentTransLogEntry.GET(TransEntryNo)
- Source: AllObjects.txt:2826125
- Assignment provenance: path_specific; symbolic only, not evaluated
    - TransEntryNo := DOPaymentIntegrationMgt.VoidPayment(           DOPaymentTransLogEntry,           DOPaymentTransLogEntry."Credit Card No.",           PaymentInfo,           SalesHeader."Document Type",           SalesHeader."No.") (source line 2826118)
      - Upstream DOPaymentTransLogEntry has no tracked assignment on this path
      - Upstream DOPaymentTransLogEntry."Credit Card No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VoidDOPaymentTransLogEntry."Transaction Result" = VoidDOPaymentTransLogEntry."Transaction Result"::Success
- Source: AllObjects.txt:2826126
- Table field references:
  - VoidDOPaymentTransLogEntry -> Table 829 (DO Payment Trans. Log Entry).Transaction Result [Field 7, Option]
- Option member: Transaction Result::Success - resolved; allowed values: Success, Failed
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VoidDOPaymentTransLogEntry.GET(TransEntryNo)) = True
    - Unresolved incoming values: VoidDOPaymentTransLogEntry."Transaction Result"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 905.CompletelyPicked

IF condition: AssemblyLine.FIND('-')
- Source: AllObjects.txt:2830733
- Assignment provenance: path_specific; symbolic only, not evaluated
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

### Table 18.CustBlockedErrorMessage

IF condition: Transaction
- Source: AllObjects.txt:4260
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Transaction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5767.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:154008
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:154011
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.GetItem

IF condition: Item."No." = ItemNo
- Source: AllObjects.txt:191443
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo = ''
- Source: AllObjects.txt:191446
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." = ItemNo) = True
    - Unresolved incoming values: ItemNo
  - Incoming path 2: IF (Item."No." = ItemNo) = False
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.GetLocation

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:191426
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CalcCubageAndWeight

IF condition: ("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)
- Source: AllObjects.txt:203306
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledbyPosting
- Source: AllObjects.txt:203308
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Maximum Cubage" <> 0
- Source: AllObjects.txt:203315
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
  - Incoming path 2: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Maximum Weight" <> 0
- Source: AllObjects.txt:203321
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ("Maximum Cubage" <> 0) = True
  - Incoming path 2: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = False -> IF ("Maximum Cubage" <> 0) = True
  - Incoming path 3: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ("Maximum Cubage" <> 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.GetItem

IF condition: ItemNo <> Item."No."
- Source: AllObjects.txt:203410
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.GetLocation

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:203572
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 9 | 0 |
| Table 112 — Sales Invoice Header | READ | 6 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 26 | 0 |
| Table 156 — Resource | READ | 1 | 0 |
| Table 167 — Job | READ | 2 | 0 |
| Table 172 — Standard Customer Sales Code | READ | 1 | 0 |
| Table 18 — Customer | READ | 37 | 1 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 21 — Cust. Ledger Entry | READ | 25 | 0 |
| Table 222 — Ship-to Address | READ | 1 | 0 |
| Table 225 — Post Code | READ | 3 | 1 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 3 | 0 |
| Table 27 — Item | READ | 49 | 1 |
| Table 270 — Bank Account | READ | 1 | 0 |
| Table 287 — Customer Bank Account | READ | 4 | 0 |
| Table 289 — Payment Method | READ | 3 | 0 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 4 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 8 | 1 |
| Table 32 — Item Ledger Entry | READ | 74 | 0 |
| Table 336 — Tracking Specification | READ | 60 | 1 |
| Table 337 — Reservation Entry | READ | 256 | 1 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 13 | 1 |
| Table 37 — Sales Line | READ | 54 | 1 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 10 | 0 |
| Table 4 — Currency | READ | 2 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 459 — Sales Prepayment % | READ | 3 | 0 |
| Table 50 — Accounting Period | READ | 2 | 0 |
| Table 50023 — All_Purpose_Table | READ | 2 | 1 |
| Table 5050 — Contact | READ | 7 | 0 |
| Table 5054 — Contact Business Relation | READ | 16 | 0 |
| Table 5079 — Marketing Setup | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 6 | 0 |
| Table 5404 — Item Unit of Measure | READ | 25 | 0 |
| Table 5405 — Production Order | READ | 6 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 19 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 5 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 2 | 0 |
| Table 5717 — Item Cross Reference | READ | 3 | 0 |
| Table 5723 — Product Group | READ | 2 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 6 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 6 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 8 | 1 |
| Table 5767 — Warehouse Activity Line | READ | 372 | 1 |
| Table 5769 — Warehouse Setup | READ | 26 | 1 |
| Table 5770 — Warehouse Comment Line | READ | 29 | 1 |
| Table 5773 — Registered Whse. Activity Line | READ | 40 | 1 |
| Table 5790 — Shipping Agent Services | READ | 1 | 0 |
| Table 5802 — Value Entry | READ | 1 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 3 | 0 |
| Table 5900 — Service Header | READ | 5 | 0 |
| Table 5902 — Service Line | READ | 7 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5940 — Service Item | READ | 2 | 0 |
| Table 5965 — Service Contract Header | READ | 8 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 8 | 1 |
| Table 6504 — Serial No. Information | READ | 14 | 0 |
| Table 6505 — Lot No. Information | READ | 14 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 79 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 132 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7002 — Sales Price | READ | 2 | 0 |
| Table 7004 — Sales Line Discount | READ | 2 | 0 |
| Table 7030 — Campaign Target Group | READ | 4 | 0 |
| Table 7300 — Zone | READ | 2 | 0 |
| Table 7301 — Warehouse Employee | READ | 29 | 1 |
| Table 7302 — Bin Content | READ | 109 | 0 |
| Table 7303 — Bin Type | READ | 6 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 25 | 0 |
| Table 7312 — Warehouse Entry | READ | 51 | 1 |
| Table 7317 — Warehouse Receipt Line | READ | 10 | 0 |
| Table 7318 — Posted Whse. Receipt Header | READ | 5 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 15 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 19 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 101 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7324 — Whse. Put-away Request | READ | 8 | 0 |
| Table 7325 — Whse. Pick Request | READ | 12 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 14 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7330 — Bin Content Buffer | READ | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | READ | 7 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 53 | 0 |
| Table 7333 — Whse. Internal Pick Header | READ | 6 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 49 | 0 |
| Table 7354 — Bin | READ | 24 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 824 — DO Payment Connection Details | READ | 4 | 0 |
| Table 825 — DO Payment Connection Setup | READ | 6 | 0 |
| Table 826 — DO Payment Setup | READ | 3 | 0 |
| Table 827 — DO Payment Credit Card | READ | 3 | 0 |
| Table 828 — DO Payment Credit Card Number | READ | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | READ | 20 | 0 |
| Table 83 — Item Journal Line | READ | 4 | 0 |
| Table 871 — Social Listening Search Topic | READ | 1 | 0 |
| Table 90 — BOM Component | READ | 8 | 0 |
| Table 900 — Assembly Header | READ | 9 | 0 |
| Table 901 — Assembly Line | READ | 44 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 905 — Assembly Setup | READ | 8 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 97 — Comment Line | READ | 9 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 99000754 — Work Center | READ | 1 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 14 — Location | REF | 1 | 0 |
| Table 156 — Resource | REF | 1 | 0 |
| Table 18 — Customer | REF | 5 | 0 |
| Table 210 — Job Journal Line | REF | 4 | 0 |
| Table 246 — Requisition Line | REF | 2 | 0 |
| Table 27 — Item | REF | 3 | 0 |
| Table 32 — Item Ledger Entry | REF | 6 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 26 | 1 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 16 | 1 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 12 | 0 |
| Table 5407 — Prod. Order Component | REF | 47 | 0 |
| Table 5741 — Transfer Line | REF | 22 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 3 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 2 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 8 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 9 | 0 |
| Table 7320 — Warehouse Shipment Header | REF | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 11 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 8 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 7 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 9 | 0 |
| Table 900 — Assembly Header | REF | 8 | 0 |
| Table 901 — Assembly Line | REF | 28 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 911 — Posted Assembly Line | REF | 3 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 10 — Shipment Method | RELATION | 3 | 0 |
| Table 14 — Location | RELATION | 93 | 0 |
| Table 167 — Job | RELATION | 2 | 1 |
| Table 18 — Customer | RELATION | 13 | 1 |
| Table 222 — Ship-to Address | RELATION | 2 | 1 |
| Table 225 — Post Code | RELATION | 8 | 1 |
| Table 23 — Vendor | RELATION | 6 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 45 | 0 |
| Table 286 — Territory | RELATION | 1 | 0 |
| Table 287 — Customer Bank Account | RELATION | 1 | 0 |
| Table 289 — Payment Method | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 3 | 0 |
| Table 292 — Reminder Terms | RELATION | 1 | 0 |
| Table 3 — Payment Terms | RELATION | 2 | 0 |
| Table 308 — No. Series | RELATION | 10 | 0 |
| Table 318 — Tax Area | RELATION | 1 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 10 | 1 |
| Table 349 — Dimension Value | RELATION | 10 | 1 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5 — Finance Charge Terms | RELATION | 1 | 0 |
| Table 5050 — Contact | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 7 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 7 | 0 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5700 — Stockkeeping Unit | RELATION | 1 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 1 |
| Table 5723 — Product Group | RELATION | 1 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | RELATION | 3 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 3 | 0 |
| Table 5957 — Service Zone | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 7300 — Zone | RELATION | 43 | 0 |
| Table 7301 — Warehouse Employee | RELATION | 5 | 0 |
| Table 7302 — Bin Content | RELATION | 1 | 0 |
| Table 7303 — Bin Type | RELATION | 3 | 0 |
| Table 7304 — Warehouse Class | RELATION | 2 | 0 |
| Table 7305 — Special Equipment | RELATION | 2 | 0 |
| Table 7318 — Posted Whse. Receipt Header | RELATION | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | RELATION | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | RELATION | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | RELATION | 1 | 0 |
| Table 7322 — Posted Whse. Shipment Header | RELATION | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | RELATION | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | RELATION | 1 | 0 |
| Table 7333 — Whse. Internal Pick Header | RELATION | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 18 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 8 — Language | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 901 — Assembly Line | RELATION | 1 | 0 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 99000773 — Family | RELATION | 4 | 0 |
| Table 336 — Tracking Specification | SOURCE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | SOURCE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 112 — Sales Invoice Header | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 1230 — SEPA Direct Debit Mandate | VAR | 1 | 0 |
| Table 14 — Location | VAR | 38 | 0 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 14 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 21 — Cust. Ledger Entry | VAR | 7 | 0 |
| Table 222 — Ship-to Address | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 3 | 0 |
| Table 246 — Requisition Line | VAR | 5 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 27 — Item | VAR | 35 | 0 |
| Table 270 — Bank Account | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 2 | 0 |
| Table 289 — Payment Method | VAR | 4 | 0 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 3 | 1 |
| Table 32 — Item Ledger Entry | VAR | 22 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 45 | 0 |
| Table 337 — Reservation Entry | VAR | 68 | 0 |
| Table 338 — Entry Summary | VAR | 3 | 0 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 21 | 1 |
| Table 37 — Sales Line | VAR | 25 | 1 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 381 — VAT Registration No. Format | VAR | 1 | 0 |
| Table 39 — Purchase Line | VAR | 7 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 459 — Sales Prepayment % | VAR | 1 | 0 |
| Table 50 — Accounting Period | VAR | 2 | 0 |
| Table 50023 — All_Purpose_Table | VAR | 1 | 1 |
| Table 5050 — Contact | VAR | 4 | 0 |
| Table 5054 — Contact Business Relation | VAR | 4 | 0 |
| Table 5079 — Marketing Setup | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 6 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 9 | 0 |
| Table 5405 — Production Order | VAR | 3 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 13 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 3 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5717 — Item Cross Reference | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 2 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 6 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 2 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 14 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 98 | 0 |
| Table 5769 — Warehouse Setup | VAR | 8 | 1 |
| Table 5770 — Warehouse Comment Line | VAR | 9 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | VAR | 3 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 6 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 6 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5940 — Service Item | VAR | 1 | 0 |
| Table 5965 — Service Contract Header | VAR | 1 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 8 | 0 |
| Table 6504 — Serial No. Information | VAR | 6 | 0 |
| Table 6505 — Lot No. Information | VAR | 6 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 9 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 32 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7002 — Sales Price | VAR | 1 | 0 |
| Table 7004 — Sales Line Discount | VAR | 1 | 0 |
| Table 7030 — Campaign Target Group | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 2 | 0 |
| Table 7301 — Warehouse Employee | VAR | 10 | 1 |
| Table 7302 — Bin Content | VAR | 43 | 0 |
| Table 7303 — Bin Type | VAR | 6 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 14 | 0 |
| Table 7312 — Warehouse Entry | VAR | 16 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 3 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 5 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 13 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 19 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 36 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7324 — Whse. Put-away Request | VAR | 4 | 0 |
| Table 7325 — Whse. Pick Request | VAR | 5 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 17 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7330 — Bin Content Buffer | VAR | 1 | 0 |
| Table 7331 — Whse. Internal Put-away Header | VAR | 7 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 16 | 0 |
| Table 7333 — Whse. Internal Pick Header | VAR | 8 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 21 | 0 |
| Table 7344 — Registered Invt. Movement Hdr. | VAR | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 16 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 81 — Gen. Journal Line | VAR | 6 | 0 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 824 — DO Payment Connection Details | VAR | 2 | 0 |
| Table 825 — DO Payment Connection Setup | VAR | 6 | 0 |
| Table 826 — DO Payment Setup | VAR | 3 | 0 |
| Table 827 — DO Payment Credit Card | VAR | 3 | 0 |
| Table 828 — DO Payment Credit Card Number | VAR | 1 | 0 |
| Table 829 — DO Payment Trans. Log Entry | VAR | 38 | 0 |
| Table 83 — Item Journal Line | VAR | 14 | 0 |
| Table 871 — Social Listening Search Topic | VAR | 1 | 0 |
| Table 90 — BOM Component | VAR | 7 | 0 |
| Table 900 — Assembly Header | VAR | 33 | 0 |
| Table 901 — Assembly Line | VAR | 39 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 6 | 0 |
| Table 905 — Assembly Setup | VAR | 3 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 97 — Comment Line | VAR | 2 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 172 — Standard Customer Sales Code | WRITE | 1 | 0 |
| Table 18 — Customer | WRITE | 5 | 1 |
| Table 222 — Ship-to Address | WRITE | 1 | 0 |
| Table 287 — Customer Bank Account | WRITE | 1 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 336 — Tracking Specification | WRITE | 3 | 0 |
| Table 337 — Reservation Entry | WRITE | 21 | 1 |
| Table 36 — Sales Header | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 5 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 413 — IC Partner | WRITE | 2 | 0 |
| Table 459 — Sales Prepayment % | WRITE | 1 | 0 |
| Table 50023 — All_Purpose_Table | WRITE | 1 | 1 |
| Table 5407 — Prod. Order Component | WRITE | 1 | 0 |
| Table 5717 — Item Cross Reference | WRITE | 1 | 0 |
| Table 5766 — Warehouse Activity Header | WRITE | 2 | 1 |
| Table 5767 — Warehouse Activity Line | WRITE | 43 | 1 |
| Table 5770 — Warehouse Comment Line | WRITE | 8 | 1 |
| Table 5772 — Registered Whse. Activity Hdr. | WRITE | 1 | 0 |
| Table 5773 — Registered Whse. Activity Line | WRITE | 3 | 1 |
| Table 5940 — Service Item | WRITE | 1 | 0 |
| Table 5965 — Service Contract Header | WRITE | 2 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 19 | 0 |
| Table 7002 — Sales Price | WRITE | 1 | 0 |
| Table 7004 — Sales Line Discount | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 10 | 0 |
| Table 7318 — Posted Whse. Receipt Header | WRITE | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | WRITE | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 7 | 1 |
| Table 7321 — Warehouse Shipment Line | WRITE | 4 | 0 |
| Table 7324 — Whse. Put-away Request | WRITE | 4 | 0 |
| Table 7325 — Whse. Pick Request | WRITE | 6 | 0 |
| Table 7330 — Bin Content Buffer | WRITE | 3 | 0 |
| Table 7331 — Whse. Internal Put-away Header | WRITE | 5 | 0 |
| Table 7332 — Whse. Internal Put-away Line | WRITE | 4 | 0 |
| Table 7333 — Whse. Internal Pick Header | WRITE | 5 | 0 |
| Table 7334 — Whse. Internal Pick Line | WRITE | 3 | 0 |
| Table 7344 — Registered Invt. Movement Hdr. | WRITE | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | WRITE | 1 | 0 |
| Table 824 — DO Payment Connection Details | WRITE | 2 | 0 |
| Table 825 — DO Payment Connection Setup | WRITE | 2 | 0 |
| Table 829 — DO Payment Trans. Log Entry | WRITE | 13 | 0 |
| Table 871 — Social Listening Search Topic | WRITE | 1 | 0 |
| Table 900 — Assembly Header | WRITE | 1 | 0 |
| Table 901 — Assembly Line | WRITE | 12 | 0 |
| Table 97 — Comment Line | WRITE | 2 | 0 |

## 6. Unresolved call targets

- `Codeunit 7307.RegisterWhseJnlLine` → `Codeunit 7301`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 7307.CalcTotalAvailQtyToPick | MODIFIED_STANDARD | Codeunit 7314.CalcLineReservedQtyOnInvt | STANDARD_UNCHANGED |
| Codeunit 7307.CalcTotalAvailQtyToPick | MODIFIED_STANDARD | Codeunit 7314.CalcQtyOnDedicatedBins | STANDARD_UNCHANGED |
| Codeunit 7307.CalcTotalAvailQtyToPick | MODIFIED_STANDARD | Codeunit 7314.CalcReservQtyOnPicksShips | STANDARD_UNCHANGED |
| Codeunit 7307.CheckBinContent | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Codeunit 7307.CheckLines | MODIFIED_STANDARD | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 7307.Code | MODIFIED_STANDARD | Codeunit 7307.CreateRegActivHeader | CHANGED |
| Codeunit 7307.Code | MODIFIED_STANDARD | Codeunit 7307.RegisterWhseJnlLine | CHANGED |
| Codeunit 7307.CreateRegActivHeader | CHANGED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Codeunit 7307.EnsureAuthorizationOfSourceDoc | MODIFIED_STANDARD | Codeunit 825.AuthorizeSalesDoc | STANDARD_UNCHANGED |
| Codeunit 7307.EnsureAuthorizationOfSourceDoc | MODIFIED_STANDARD | Codeunit 825.IsAuthorizationRequired | STANDARD_UNCHANGED |
| Codeunit 7307.EnsureAuthorizationOfSourceDoc | MODIFIED_STANDARD | Codeunit 825.IsValidPaymentMethod | STANDARD_UNCHANGED |
| Codeunit 7307.PickFinished | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Codeunit 7307.PickFinishedFromRegisteredPick | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Codeunit 7307.RegisterWhseJnlLine | CHANGED | Codeunit 7302.GetBaseUOM | MODIFIED_STANDARD |
| Codeunit 7307.RegisterWhseJnlLine | CHANGED | Codeunit 7307.GetItemUnitOfMeasure2 | MODIFIED_STANDARD |
| Codeunit 7307.RegisterWhseJnlLine | CHANGED | Codeunit 7307.LocationGet | MODIFIED_STANDARD |
| Codeunit 7307.SetAssigned | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Codeunit 7307.UpdateWhseDocHeader | MODIFIED_STANDARD | Table 7331.DeleteRelatedLines | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseDocHeader | MODIFIED_STANDARD | Table 7331.GetDocumentStatus | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseDocHeader | MODIFIED_STANDARD | Table 7333.DeleteRelatedLines | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseDocHeader | MODIFIED_STANDARD | Table 7333.GetDocumentStatus | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseDocHeader | MODIFIED_STANDARD | Table 900.CompletelyPicked | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseIntPickLine | MODIFIED_STANDARD | Table 7334.CalcStatusPickLine | STANDARD_UNCHANGED |
| Codeunit 7307.UpdateWhseIntPutAwayLine | MODIFIED_STANDARD | Table 7332.CalcStatusPutAwayLine | STANDARD_UNCHANGED |
| Codeunit 7307.setFromHH | ADDED | Codeunit 7307.Code | MODIFIED_STANDARD |
| Table 7302.CheckDecreaseBinContent | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Table 7331.DeleteRelatedLines | STANDARD_UNCHANGED | Codeunit 6500.DeleteWhseItemTrkgLines | MODIFIED_STANDARD |
| Table 7333.DeleteRelatedLines | STANDARD_UNCHANGED | Codeunit 6500.DeleteWhseItemTrkgLines | MODIFIED_STANDARD |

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

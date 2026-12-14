# NAV Business Process: Codeunit 7313

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 7313`
- Maximum call depth: `5`
- Procedures discovered: `36`
- CALL edges: `44`
- Procedures with condition analysis: `36`
- Table metadata loaded: `76`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 36 |
| Call edges | 44 |
| Tables referenced | 75 |
| Unresolved call targets | 0 |
| Table usage DELETEALL | 8 |
| Table usage INSERT | 4 |
| Table usage MODIFY | 3 |
| Table usage READ | 482 |
| Table usage REF | 36 |
| Table usage RELATION | 60 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 4 |
| Table usage VAR | 226 |
| Table usage WRITE | 15 |
| Source effect commit | 1 |
| Source effect error | 1 |
| Source effect exit | 32 |
| Source effect record_calculation | 5 |
| Source effect record_filter | 40 |
| Source effect record_lookup | 18 |
| Source effect record_validation | 3 |
| Source effect record_write | 11 |

## 3. Procedure call paths

### Codeunit 7313.AssignPlaceBinZone

- Depth: 0
- Call path: Codeunit 7313.AssignPlaceBinZone
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (Location.IsBWReceive AND
           (CrossDockInfo <> "Cross-Dock Information"::"Cross-Dock Items") AND
           ((Bin.Code = PostedWhseRcptLine."Bin Code") OR Location.IsBinBWReceiveOrShip(Bin.Code))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:370` — `Bin2.SETRANGE("Location Code",Location.Code);`
- **record_filter** — IF (Location.IsBWReceive AND
           (CrossDockInfo <> "Cross-Dock Information"::"Cross-Dock Items") AND
           ((Bin.Code = PostedWhseRcptLine."Bin Code") OR Location.IsBinBWReceiveOrShip(Bin.Code))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:371-372` — `Bin2.SETFILTER(Code,'<>%1&<>%2&<>%3',Location."Receipt Bin Code",Location."Shipment Bin Code",
            PostedWhseRcptLine."Bin Code");`

---

### Codeunit 7313.CalcAvailCubageAndWeight

- Depth: 0
- Call path: Codeunit 7313.CalcAvailCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7313.CalcQtyToPutAway

- Depth: 0
- Call path: Codeunit 7313.CalcQtyToPutAway
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7313.Code

- Depth: 0
- Call path: Codeunit 7313.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 4 |
| Table 7308 | READ | 3 |
| Table 7354 | READ | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:78` — `TempWhseActivLine.DELETEALL;`
- **exit** — IF (NOT Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:84` — `EXIT;`
- **exit** — IF (Location."Directed Put-away and Pick") THEN → IF (PutAwayTemplHeader.Code = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:93` — `EXIT;`
- **record_filter** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:96` — `PutAwayTemplLine.RESET;`
- **record_filter** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:97` — `PutAwayTemplLine.SETRANGE("Put-away Template Code",PutAwayTemplHeader.Code);`
- **exit** — IF (Location."Directed Put-away and Pick") THEN → IF (NOT PutAwayTemplLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:100` — `EXIT;`
- **exit** — IF (Location."Directed Put-away and Pick") THEN → IF (RemQtyToPutAwayBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:107` — `EXIT;`
- **record_calculation** — IF (Location."Directed Put-away and Pick") THEN → IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR
               PutAwayTemplLine."Find Fixed Bin" OR
               PutAwayTemplLine."Find Same Item" OR
               PutAwayTemplLine."Find Unit of Measure Match" OR
               PutAwayTemplLine."Find Bin w. Less than Min. Qty") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:130` — `BinContent.CALCFIELDS("Quantity (Base)","Put-away Quantity (Base)","Positive Adjmt. Qty. (Base)");`
- **record_calculation** — IF (Location."Directed Put-away and Pick") ELSE → IF (BinContent.GET(
                         "Location Code",Bin.Code,"Item No.","Variant Code",PutAwayItemUOM.Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:167` — `BinContent.CALCFIELDS("Quantity (Base)","Put-away Quantity (Base)","Positive Adjmt. Qty. (Base)");`
- **record_lookup** — IF (WMSMgt.GetDefaultBin("Item No.","Variant Code","Location Code",Bin.Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:195` — `Bin.GET(Location.Code,Bin.Code);`

---

### Codeunit 7313.CreateBinContent

- Depth: 0
- Call path: Codeunit 7313.CreateBinContent
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | INSERT | 1 |
| Table 27 | READ | 1 |
| Table 7302 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:542` — `Rec_Item.GET("Item No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:547` — `NewBinContent.INSERT;`

---

### Codeunit 7313.CreateBreakPackageLines

- Depth: 0
- Call path: Codeunit 7313.CreateBreakPackageLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7313.CreateNewWhseActivity

- Depth: 0
- Call path: Codeunit 7313.CreateNewWhseActivity
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | INSERT | 1 |
| Table 5767 | MODIFY | 1 |
| Table 7318 | READ | 1 |
| Table 5767 | VALIDATE | 1 |
| Table 5767 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:264-265` — `WITH PostedWhseRcptLine DO BEGIN
        gRec_PostedWhseRcptHdr.GET(PostedWhseRcptLine."No.");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:332` — `WhseActivLine.VALIDATE(Quantity,ROUND(QtyToHandleBase / WhseActivLine."Qty. per Unit of Measure",0.00001));`
- **record_validation** — IF ("Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:345` — `WhseActivLine.TESTFIELD("Qty. per Unit of Measure",1);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:350` — `WhseActivLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:354` — `WhseActivLine.MODIFY;`

---

### Codeunit 7313.EverythingIsHandled

- Depth: 0
- Call path: Codeunit 7313.EverythingIsHandled
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:688` — `EXIT(EverythingHandled);`

---

### Codeunit 7313.FindBin

- Depth: 0
- Call path: Codeunit 7313.FindBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 5 |

**Source-level effects by branch**

- **exit** — IF (FIND('+')) THEN → IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:449` — `EXIT(TRUE);`
- **record_filter** — IF (FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:450-452` — `REPEAT
            IF PutAwayTemplLine."Find Empty Bin" THEN BEGIN
              WhseActivLine.SETCURRENTKEY("Bin Code","Location Code","Action Type");`
- **record_filter** — IF (FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:453` — `WhseActivLine.SETRANGE("Bin Code",Code);`
- **record_filter** — IF (FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:454` — `WhseActivLine.SETRANGE("Location Code",LocationCode);`
- **record_filter** — IF (FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:455` — `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Place);`
- **exit** — IF (FIND('+')) THEN → IF (WhseActivLine.ISEMPTY) THEN → IF (NOT PutAwayTemplLine."Find Floating Bin" OR IsFloatingBin) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:458` — `EXIT(TRUE);`
- **exit** — IF (FIND('+')) ELSE → IF (IsFloatingBin) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:461` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:465` — `EXIT(FALSE)`

---

### Codeunit 7313.FindBinContent

- Depth: 0
- Call path: Codeunit 7313.FindBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:426` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:428` — `EXIT(FALSE)`

---

### Codeunit 7313.GetBin

- Depth: 0
- Call path: Codeunit 7313.GetBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((Bin."Location Code" <> LocationCode) OR
         (Bin.Code <> BinCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:590` — `Bin.GET(LocationCode,BinCode)`

---

### Codeunit 7313.GetFirstPutAwayDocument

- Depth: 0
- Call path: Codeunit 7313.GetFirstPutAwayDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:703` — `Found := TempWhseActivHeader.FIND('-');`
- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:706` — `WhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:707` — `WhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- **record_lookup** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:708` — `Found := WhseActivLine.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:710` — `EXIT(Found);`

---

### Codeunit 7313.GetItemAndSKU

- Depth: 0
- Call path: Codeunit 7313.GetItemAndSKU
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:596` — `Item.GET(ItemNo);`

---

### Codeunit 7313.GetLocation

- Depth: 0
- Call path: Codeunit 7313.GetLocation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode <> Location.Code) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:582` — `Location.GET(LocationCode)`

---

### Codeunit 7313.GetMessage

- Depth: 0
- Call path: Codeunit 7313.GetMessage
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7313.GetNextPutAwayDocument

- Depth: 0
- Call path: Codeunit 7313.GetNextPutAwayDocument
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:721` — `WhseActivLine.SETRANGE("Activity Type",WhseActivHeader.Type);`
- **record_filter** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:722` — `WhseActivLine.SETRANGE("No.",WhseActivHeader."No.");`
- **record_lookup** — IF (Found) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:723` — `Found := WhseActivLine.FINDFIRST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:725` — `EXIT(Found);`

---

### Codeunit 7313.GetPutAwayTemplate

- Depth: 0
- Call path: Codeunit 7313.GetPutAwayTemplate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7307 | READ | 6 |

**Source-level effects by branch**

- **record_lookup** — IF (SKU."Put-away Template Code" <> '') THEN → IF (SKU."Put-away Template Code" <> PutAwayTemplHeader.Code) THEN → IF (NOT PutAwayTemplHeader.GET(SKU."Put-away Template Code")) THEN → IF ((Item."Put-away Template Code" <> '') AND
               (Item."Put-away Template Code" <> PutAwayTemplHeader.Code)) THEN → IF (NOT PutAwayTemplHeader.GET(Item."Put-away Template Code")) THEN → IF ((PutAwayTemplHeader.Code <> Location."Put-away Template Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:659` — `PutAwayTemplHeader.GET(Location."Put-away Template Code");`
- **record_lookup** — IF (SKU."Put-away Template Code" <> '') ELSE → IF ((Item."Put-away Template Code" <> '') OR
           (Item."Put-away Template Code" <> PutAwayTemplHeader.Code)) THEN → IF (NOT PutAwayTemplHeader.GET(Item."Put-away Template Code")) THEN → IF ((PutAwayTemplHeader.Code <> Location."Put-away Template Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:667` — `PutAwayTemplHeader.GET(Location."Put-away Template Code")`
- **record_lookup** — IF (SKU."Put-away Template Code" <> '') ELSE → IF ((Item."Put-away Template Code" <> '') OR
           (Item."Put-away Template Code" <> PutAwayTemplHeader.Code)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:669` — `PutAwayTemplHeader.GET(Location."Put-away Template Code")`

---

### Codeunit 7313.GetPutAwayUOM

- Depth: 0
- Call path: Codeunit 7313.GetPutAwayUOM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 5 |

**Source-level effects by branch**

- **exit** — IF (NOT Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:625` — `EXIT;`
- **exit** — IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND
         (SKU."Item No." = PutAwayItemUOM."Item No.") AND
         (SKU."Put-away Unit of Measure Code" = PutAwayItemUOM.Code)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:631` — `EXIT;`
- **record_lookup** — IF ((SKU."Put-away Unit of Measure Code" <> '') AND
         ((Item."No." <> PutAwayItemUOM."Item No.") OR
          (SKU."Put-away Unit of Measure Code" <> PutAwayItemUOM.Code))) THEN → IF (NOT PutAwayItemUOM.GET(Item."No.",SKU."Put-away Unit of Measure Code")) THEN → IF (NOT PutAwayItemUOM.GET(Item."No.",Item."Put-away Unit of Measure Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:639` — `PutAwayItemUOM.GET(Item."No.",PostedWhseRcptLine."Unit of Measure Code")`
- **record_lookup** — IF ((SKU."Put-away Unit of Measure Code" <> '') AND
         ((Item."No." <> PutAwayItemUOM."Item No.") OR
          (SKU."Put-away Unit of Measure Code" <> PutAwayItemUOM.Code))) ELSE → IF ((Item."No." <> PutAwayItemUOM."Item No.") OR
           (Item."Put-away Unit of Measure Code" <> PutAwayItemUOM.Code)) THEN → IF (NOT PutAwayItemUOM.GET(Item."No.",Item."Put-away Unit of Measure Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:645` — `PutAwayItemUOM.GET(Item."No.",PostedWhseRcptLine."Unit of Measure Code")`

---

### Codeunit 7313.GetQtyHandledBase

- Depth: 0
- Call path: Codeunit 7313.GetQtyHandledBase
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:749` — `TempRec.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:750` — `TempRec.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:756` — `TempRec.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:758` — `TempWhseItemTrkgLine.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:759` — `EXIT(QtyHandledBase);`

---

### Codeunit 7313.GetSpecEquipmentCode

- Depth: 0
- Call path: Codeunit 7313.GetSpecEquipmentCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **exit** — CASE (Location."Special Equipment") = Location."Special Equipment"::"According to Bin" → IF (Bin."Special Equipment Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:558` — `EXIT(Bin."Special Equipment Code");`
- **exit** — CASE (Location."Special Equipment") = Location."Special Equipment"::"According to Bin" → IF (SKU."Special Equipment Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:561` — `EXIT(SKU."Special Equipment Code");`
- **exit** — CASE (Location."Special Equipment") = Location."Special Equipment"::"According to Bin" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:563` — `EXIT(Item."Special Equipment Code")`
- **exit** — CASE (Location."Special Equipment") = Location."Special Equipment"::"According to SKU/Item" → IF (SKU."Special Equipment Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:568` — `EXIT(SKU."Special Equipment Code");`
- **exit** — CASE (Location."Special Equipment") = Location."Special Equipment"::"According to SKU/Item" → IF (Item."Special Equipment Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:571` — `EXIT(Item."Special Equipment Code");`
- **exit** — CASE (Location."Special Equipment") = Location."Special Equipment"::"According to SKU/Item" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:574` — `EXIT(Bin."Special Equipment Code")`

---

### Codeunit 7313.GetWarehouseClassCode

- Depth: 0
- Call path: Codeunit 7313.GetWarehouseClassCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5723 | READ | 1 |

---

### Codeunit 7313.GetWhseActivHeaderNo

- Depth: 0
- Call path: Codeunit 7313.GetWhseActivHeaderNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7313.InsertBreakPackageLines

- Depth: 0
- Call path: Codeunit 7313.InsertBreakPackageLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | INSERT | 1 |
| Table 5767 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:256` — `WhseActivLine.INSERT;`
- **exit** — IF (TempWhseActivLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:258` — `EXIT(TRUE);`

---

### Codeunit 7313.InsertTempWhseActivHeader

- Depth: 0
- Call path: Codeunit 7313.InsertTempWhseActivHeader
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:695` — `TempWhseActivHeader.INSERT;`

---

### Codeunit 7313.InsertWhseActivHeader

- Depth: 0
- Call path: Codeunit 7313.InsertWhseActivHeader
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5766 | INSERT | 1 |
| Table 5766 | VALIDATE | 1 |
| Table 5766 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:390` — `WhseActivHeader.VALIDATE("Assigned User ID",AssignedID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:397` — `WhseActivHeader.INSERT(TRUE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:398` — `COMMIT;`

---

### Codeunit 7313.IsFloatingBin

- Depth: 0
- Call path: Codeunit 7313.IsFloatingBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Bin.Dedicated = TRUE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:824` — `EXIT(FALSE);`
- **exit** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:831-833` — `REPEAT
            IF Fixed OR Default THEN
              EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:835` — `EXIT(TRUE);`

---

### Codeunit 7313.MakeCrossDockPutAway

- Depth: 0
- Call path: Codeunit 7313.MakeCrossDockPutAway
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |
| Table 7302 | READ | 1 |
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:768-770` — `WITH PostedWhseRcptLine DO BEGIN
        IF NOT CrossDock THEN
          EXIT;`
- **exit** — IF (NOT UseCrossDock) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:773` — `EXIT;`
- **record_lookup** — IF ("Qty. Cross-Docked" <> 0) THEN → IF (NOT Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:776` — `PutAwayItemUOM.GET("Item No.","Unit of Measure Code")`
- **record_lookup** — IF ("Qty. Cross-Docked" <> 0) THEN → IF (NOT Location."Bin Mandatory") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:778` — `Bin.GET("Location Code","Cross-Dock Bin Code");`

---

### Codeunit 7313.SetCrossDockValues

- Depth: 0
- Call path: Codeunit 7313.SetCrossDockValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7313.SetValues

- Depth: 0
- Call path: Codeunit 7313.SetValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7313.UpdateTempWhseItemTrkgLines

- Depth: 0
- Call path: Codeunit 7313.UpdateTempWhseItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7313.txt:744` — `TempWhseItemTrkgLine.INSERT;`

---

### Codeunit 5780.GetUseCrossDock

- Depth: 1
- Call path: Codeunit 7313.MakeCrossDockPutAway → Codeunit 5780.GetUseCrossDock
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5780.txt:40` — `Location.GET(LocationCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5780.txt:41` — `Item.GET(ItemNo);`

---

### Codeunit 7302.GetDefaultBin

- Depth: 1
- Call path: Codeunit 7313.Code → Codeunit 7302.GetDefaultBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:834` — `BinContent.SETCURRENTKEY(Default);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:835` — `BinContent.SETRANGE(Default,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:836` — `BinContent.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:837` — `BinContent.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:838` — `BinContent.SETRANGE("Variant Code",VariantCode);`
- **exit** — IF (BinContent.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:841` — `EXIT(TRUE);`

---

### Table 14.IsBinBWReceiveOrShip

- Depth: 1
- Call path: Codeunit 7313.AssignPlaceBinZone → Table 14.IsBinBWReceiveOrShip
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:670-671` — `EXIT(("Receipt Bin Code" <> '') AND (BinCode = "Receipt Bin Code") OR
        ("Shipment Bin Code" <> '') AND (BinCode = "Shipment Bin Code"));`

---

### Table 14.IsBWReceive

- Depth: 1
- Call path: Codeunit 7313.AssignPlaceBinZone → Table 14.IsBWReceive
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:660` — `EXIT("Bin Mandatory" AND (NOT "Directed Put-away and Pick") AND "Require Receive");`

---

### Table 7302.CalcQtyBase

- Depth: 1
- Call path: Codeunit 7313.Code → Table 7302.CalcQtyBase
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 22

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 7 |
| Table 7311 | READ | 7 |
| Table 7312 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:844-846` — `WhseEntry.SETCURRENTKEY(
        "Item No.","Bin Code","Location Code","Variant Code",
        "Unit of Measure Code","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:847` — `WhseEntry.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:848` — `WhseEntry.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:849` — `WhseEntry.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:850` — `WhseEntry.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:851` — `WhseEntry.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:854` — `WhseEntry.CALCSUMS("Qty. (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:857-860` — `WhseActivLine.SETCURRENTKEY(
        "Item No.","Bin Code","Location Code",
        "Action Type","Variant Code","Unit of Measure Code",
        "Breakbulk No.","Activity Type","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:861` — `WhseActivLine.SETRANGE("Item No.","Item No." );`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:862` — `WhseActivLine.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:863` — `WhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:864` — `WhseActivLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:865` — `WhseActivLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:868` — `WhseActivLine.CALCSUMS("Qty. Outstanding (Base)");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:870-872` — `WhseJnlLine.SETCURRENTKEY(
        "Item No.","From Bin Code","Location Code","Entry Type","Variant Code",
        "Unit of Measure Code","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:873` — `WhseJnlLine.SETRANGE("Item No.","Item No." );`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:874` — `WhseJnlLine.SETRANGE("From Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:875` — `WhseJnlLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:876` — `WhseJnlLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:877` — `WhseJnlLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:880` — `WhseJnlLine.CALCSUMS("Qty. (Absolute, Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:883-886` — `EXIT(
        "Quantity (Base)" +
        WhseActivLine."Qty. Outstanding (Base)" +
        WhseJnlLine."Qty. (Absolute, Base)");`

---

### Table 7303.CreateBinTypeFilter

- Depth: 1
- Call path: Codeunit 7313.Code → Table 7303.CreateBinTypeFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7303 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — CASE (Type) = Type::Receive (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7303.txt:137` — `BinType.SETRANGE(Receive,TRUE);`
- **record_filter** — CASE (Type) = Type::Ship (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7303.txt:139` — `BinType.SETRANGE(Ship,TRUE);`
- **record_filter** — CASE (Type) = Type::"Put-away" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7303.txt:141` — `BinType.SETRANGE("Put Away",TRUE);`
- **record_filter** — CASE (Type) = Type::Pick (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7303.txt:143` — `BinType.SETRANGE(Pick,TRUE);`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7303.txt:155` — `ERROR(Text003,BinType.TABLECAPTION);`

---

## 4. Condition-to-data lineage

### Codeunit 7313.AssignPlaceBinZone

IF condition: Location.IsBWReceive AND            (CrossDockInfo <> "Cross-Dock Information"::"Cross-Dock Items") AND            ((Bin.Code = PostedWhseRcptLine."Bin Code") OR Location.IsBinBWReceiveOrShip(Bin.Code))
- Source: Codeunit7313.txt:366
- Table field references:
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Bin Code [Field 12, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CrossDockInfo, Bin.Code, PostedWhseRcptLine."Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Bin2.FINDFIRST
- Source: Codeunit7313.txt:373
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.IsBWReceive AND            (CrossDockInfo <> "Cross-Dock Information"::"Cross-Dock Items")…) = True
    - Unresolved incoming values: Bin2.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.CalcAvailCubageAndWeight

IF condition: ("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)
- Source: Codeunit7313.txt:503
- Table field references:
  - PutAwayItemUOM -> Table 5404 (Item Unit of Measure).Cubage [Field 7303, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PutAwayItemUOM.Cubage
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailPerCubageBase < 0
- Source: Codeunit7313.txt:505
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True
    - AvailPerCubageBase := AvailPerCubageBase DIV PutAwayItemUOM.Cubage * PutAwayItemUOM."Qty. per Unit of Measure" (source line 504)
      - Depends on AvailPerCubageBase assigned AvailPerCubageBase DIV PutAwayItemUOM.Cubage * PutAwayItemUOM."Qty. per Unit of Measure" at line 504
      - Upstream PutAwayItemUOM.Cubage has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailPerCubageBase < QtyToPutAwayBase
- Source: Codeunit7313.txt:507
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True -> IF (AvailPerCubageBase < 0) = True
    - AvailPerCubageBase := 0 (source line 506)
    - Unresolved incoming values: QtyToPutAwayBase
  - Incoming path 2: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True -> IF (AvailPerCubageBase < 0) = False
    - AvailPerCubageBase := AvailPerCubageBase DIV PutAwayItemUOM.Cubage * PutAwayItemUOM."Qty. per Unit of Measure" (source line 504)
      - Depends on AvailPerCubageBase assigned AvailPerCubageBase DIV PutAwayItemUOM.Cubage * PutAwayItemUOM."Qty. per Unit of Measure" at line 504
      - Upstream PutAwayItemUOM.Cubage has no tracked assignment on this path
    - Unresolved incoming values: QtyToPutAwayBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Maximum Weight" <> 0) AND (PutAwayItemUOM.Weight <> 0)
- Source: Codeunit7313.txt:510
- Table field references:
  - PutAwayItemUOM -> Table 5404 (Item Unit of Measure).Weight [Field 7304, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True -> IF (AvailPerCubageBase < 0) = True -> IF (AvailPerCubageBase < QtyToPutAwayBase) = True
    - Unresolved incoming values: PutAwayItemUOM.Weight
  - Incoming path 2: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True -> IF (AvailPerCubageBase < 0) = False -> IF (AvailPerCubageBase < QtyToPutAwayBase) = True
    - Unresolved incoming values: PutAwayItemUOM.Weight
  - Incoming path 3: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True -> IF (AvailPerCubageBase < 0) = True -> IF (AvailPerCubageBase < QtyToPutAwayBase) = False
    - Unresolved incoming values: PutAwayItemUOM.Weight
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailPerWeightBase < 0
- Source: Codeunit7313.txt:512
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True -> IF (AvailPerCubageBase < 0) = True -> IF (AvailPerCubageBase < QtyToPutAwayBase) = True -> IF (("Maximum Weight" <> 0) AND (PutAwayItemUOM.Weight <> 0)) = True
    - AvailPerWeightBase := AvailPerWeightBase DIV PutAwayItemUOM.Weight * PutAwayItemUOM."Qty. per Unit of Measure" (source line 511)
      - Depends on AvailPerWeightBase assigned AvailPerWeightBase DIV PutAwayItemUOM.Weight * PutAwayItemUOM."Qty. per Unit of Measure" at line 511
      - Upstream PutAwayItemUOM.Weight has no tracked assignment on this path
  - Incoming path 2: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True -> IF (AvailPerCubageBase < 0) = False -> IF (AvailPerCubageBase < QtyToPutAwayBase) = True -> IF (("Maximum Weight" <> 0) AND (PutAwayItemUOM.Weight <> 0)) = True
    - AvailPerWeightBase := AvailPerWeightBase DIV PutAwayItemUOM.Weight * PutAwayItemUOM."Qty. per Unit of Measure" (source line 511)
      - Depends on AvailPerWeightBase assigned AvailPerWeightBase DIV PutAwayItemUOM.Weight * PutAwayItemUOM."Qty. per Unit of Measure" at line 511
      - Upstream PutAwayItemUOM.Weight has no tracked assignment on this path
  - Incoming path 3: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True -> IF (AvailPerCubageBase < 0) = True -> IF (AvailPerCubageBase < QtyToPutAwayBase) = False -> IF (("Maximum Weight" <> 0) AND (PutAwayItemUOM.Weight <> 0)) = True
    - AvailPerWeightBase := AvailPerWeightBase DIV PutAwayItemUOM.Weight * PutAwayItemUOM."Qty. per Unit of Measure" (source line 511)
      - Depends on AvailPerWeightBase assigned AvailPerWeightBase DIV PutAwayItemUOM.Weight * PutAwayItemUOM."Qty. per Unit of Measure" at line 511
      - Upstream PutAwayItemUOM.Weight has no tracked assignment on this path
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailPerWeightBase < QtyToPutAwayBase
- Source: Codeunit7313.txt:514
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True -> IF (AvailPerCubageBase < 0) = True -> IF (AvailPerCubageBase < QtyToPutAwayBase) = True -> IF (("Maximum Weight" <> 0) AND (PutAwayItemUOM.Weight <> 0)) = True -> IF (AvailPerWeightBase < 0) = True
    - AvailPerWeightBase := 0 (source line 513)
    - QtyToPutAwayBase := AvailPerCubageBase (source line 508)
      - Depends on AvailPerCubageBase assigned 0 at line 506
  - Incoming path 2: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True -> IF (AvailPerCubageBase < 0) = False -> IF (AvailPerCubageBase < QtyToPutAwayBase) = True -> IF (("Maximum Weight" <> 0) AND (PutAwayItemUOM.Weight <> 0)) = True -> IF (AvailPerWeightBase < 0) = True
    - AvailPerWeightBase := 0 (source line 513)
    - QtyToPutAwayBase := AvailPerCubageBase (source line 508)
      - Depends on AvailPerCubageBase assigned AvailPerCubageBase DIV PutAwayItemUOM.Cubage * PutAwayItemUOM."Qty. per Unit of Measure" at line 504
  - Incoming path 3: IF (("Maximum Cubage" <> 0) AND (PutAwayItemUOM.Cubage <> 0)) = True -> IF (AvailPerCubageBase < 0) = True -> IF (AvailPerCubageBase < QtyToPutAwayBase) = False -> IF (("Maximum Weight" <> 0) AND (PutAwayItemUOM.Weight <> 0)) = True -> IF (AvailPerWeightBase < 0) = True
    - AvailPerWeightBase := 0 (source line 513)
    - Unresolved incoming values: QtyToPutAwayBase
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.CalcQtyToPutAway

IF condition: Location."Bin Mandatory"
- Source: Codeunit7313.txt:472
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EmptyZoneBin AND Location."Directed Put-away and Pick"
- Source: Codeunit7313.txt:474
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: EmptyZoneBin, Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPutAwayBase >= RemQtyToPutAwayBase
- Source: Codeunit7313.txt:476
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (NOT EmptyZoneBin AND Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: QtyToPutAwayBase, RemQtyToPutAwayBase
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (NOT EmptyZoneBin AND Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: QtyToPutAwayBase, RemQtyToPutAwayBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPutAwayBase > 0
- Source: Codeunit7313.txt:485
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (NOT EmptyZoneBin AND Location."Directed Put-away and Pick") = True -> IF (QtyToPutAwayBase >= RemQtyToPutAwayBase) = True
    - QtyToPutAwayBase := RemQtyToPutAwayBase (source line 477)
      - Upstream RemQtyToPutAwayBase has no tracked assignment on this path
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (NOT EmptyZoneBin AND Location."Directed Put-away and Pick") = False -> IF (QtyToPutAwayBase >= RemQtyToPutAwayBase) = True
    - QtyToPutAwayBase := RemQtyToPutAwayBase (source line 477)
      - Upstream RemQtyToPutAwayBase has no tracked assignment on this path
  - Incoming path 3: IF (Location."Bin Mandatory") = True -> IF (NOT EmptyZoneBin AND Location."Directed Put-away and Pick") = True -> IF (QtyToPutAwayBase >= RemQtyToPutAwayBase) = False
    - Unresolved incoming values: QtyToPutAwayBase
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewBinContent AND Location."Directed Put-away and Pick"
- Source: Codeunit7313.txt:487
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory") = True -> IF (NOT EmptyZoneBin AND Location."Directed Put-away and Pick") = True -> IF (QtyToPutAwayBase >= RemQtyToPutAwayBase) = True -> IF (QtyToPutAwayBase > 0) = True
    - Unresolved incoming values: NewBinContent, Location."Directed Put-away and Pick"
  - Incoming path 2: IF (Location."Bin Mandatory") = True -> IF (NOT EmptyZoneBin AND Location."Directed Put-away and Pick") = False -> IF (QtyToPutAwayBase >= RemQtyToPutAwayBase) = True -> IF (QtyToPutAwayBase > 0) = True
    - Unresolved incoming values: NewBinContent, Location."Directed Put-away and Pick"
  - Incoming path 3: IF (Location."Bin Mandatory") = True -> IF (NOT EmptyZoneBin AND Location."Directed Put-away and Pick") = True -> IF (QtyToPutAwayBase >= RemQtyToPutAwayBase) = False -> IF (QtyToPutAwayBase > 0) = True
    - Unresolved incoming values: NewBinContent, Location."Directed Put-away and Pick"
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.Code

IF condition: NOT Location."Bin Mandatory"
- Source: Codeunit7313.txt:81
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7313.txt:87
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Bin Mandatory") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (NOT Location."Bin Mandatory") = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PutAwayTemplHeader.Code = ''
- Source: Codeunit7313.txt:91
- Table field references:
  - PutAwayTemplHeader -> Table 7307 (Put-away Template Header).Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: PutAwayTemplHeader.Code
  - Incoming path 2: IF (NOT Location."Bin Mandatory") = False -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: PutAwayTemplHeader.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PutAwayTemplLine.FIND('-')
- Source: Codeunit7313.txt:98
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True
  - Incoming path 2: IF (NOT Location."Bin Mandatory") = False -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True
  - Incoming path 3: IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure"
- Source: Codeunit7313.txt:103
- Table field references:
  - PutAwayItemUOM -> Table 5404 (Item Unit of Measure).Qty. per Unit of Measure [Field 3, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True
    - Unresolved incoming values: PutAwayItemUOM."Qty. per Unit of Measure"
  - Incoming path 2: IF (NOT Location."Bin Mandatory") = False -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True
    - Unresolved incoming values: PutAwayItemUOM."Qty. per Unit of Measure"
  - Incoming path 3: IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = False -> IF (NOT PutAwayTemplLine.FIND('-')) = True
    - Unresolved incoming values: PutAwayItemUOM."Qty. per Unit of Measure"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemQtyToPutAwayBase = 0
- Source: Codeunit7313.txt:106
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True
    - Unresolved incoming values: RemQtyToPutAwayBase
  - Incoming path 2: IF (NOT Location."Bin Mandatory") = False -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True
    - Unresolved incoming values: RemQtyToPutAwayBase
  - Incoming path 3: IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = False -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True
    - Unresolved incoming values: RemQtyToPutAwayBase
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7313.txt:114
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (NOT Location."Bin Mandatory") = False -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = False -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                PutAwayTemplLine."Find Fixed Bin" OR                PutAwayTemplLine."Find Same Item" OR                PutAwayTemplLine."Find Unit of Measur…
- Source: Codeunit7313.txt:118
- Table field references:
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Empty Bin [Field 9, Boolean]
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Floating Bin [Field 5, Boolean]
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Fixed Bin [Field 4, Boolean]
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Same Item [Field 6, Boolean]
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Unit of Measure Match [Field 7, Boolean]
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Bin w. Less than Min. Qty [Field 8, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: PutAwayTemplLine."Find Empty Bin", PutAwayTemplLine."Find Floating Bin", PutAwayTemplLine."Find Fixed Bin", PutAwayTemplLine."Find Same Item", PutAwayTemplLine."Find Unit of Measure Match", PutAwayTemplLine."Find Bin w. Less than Min. Qty"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: PutAwayTemplLine."Find Empty Bin", PutAwayTemplLine."Find Floating Bin", PutAwayTemplLine."Find Fixed Bin", PutAwayTemplLine."Find Same Item", PutAwayTemplLine."Find Unit of Measure Match", PutAwayTemplLine."Find Bin w. Less than Min. Qty"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = False -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: PutAwayTemplLine."Find Empty Bin", PutAwayTemplLine."Find Floating Bin", PutAwayTemplLine."Find Fixed Bin", PutAwayTemplLine."Find Same Item", PutAwayTemplLine."Find Unit of Measure Match", PutAwayTemplLine."Find Bin w. Less than Min. Qty"
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode)
- Source: Codeunit7313.txt:125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True
    - Unresolved incoming values: WarehouseClassCode
  - Incoming path 2: IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True
    - Unresolved incoming values: WarehouseClassCode
  - Incoming path 3: IF (PutAwayTemplHeader.Code = '') = False -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True
    - Unresolved incoming values: WarehouseClassCode
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (NOT PutAwayTemplLine."Find Bin w. Less than Min. Qty" OR                         (BinContentQtyBase < BinContent."Min. Qty." * BinContent."Qty. per Unit of Measure")) AND                        (NOT PutAwayTemplLine."Find Empty Bin" OR (B…
- Source: Codeunit7313.txt:133
- Table field references:
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Bin w. Less than Min. Qty [Field 8, Boolean]
  - BinContent -> Table 7302 (Bin Content).Min. Qty. [Field 15, Decimal]
  - BinContent -> Table 7302 (Bin Content).Qty. per Unit of Measure [Field 5404, Decimal]
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Empty Bin [Field 9, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True -> IF (FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode)) = True
    - BinContentQtyBase := BinContent."Quantity (Base)" + BinContent."Put-away Quantity (Base)" + BinContent."Positive Adjmt. Qty. (Base)" (source line 131)
      - Upstream BinContent."Quantity (Base)" has no tracked assignment on this path
      - Upstream BinContent."Put-away Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: PutAwayTemplLine."Find Bin w. Less than Min. Qty", BinContent."Min. Qty.", BinContent."Qty. per Unit of Measure", PutAwayTemplLine."Find Empty Bin"
  - Incoming path 2: IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True -> IF (FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode)) = True
    - BinContentQtyBase := BinContent."Quantity (Base)" + BinContent."Put-away Quantity (Base)" + BinContent."Positive Adjmt. Qty. (Base)" (source line 131)
      - Upstream BinContent."Quantity (Base)" has no tracked assignment on this path
      - Upstream BinContent."Put-away Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: PutAwayTemplLine."Find Bin w. Less than Min. Qty", BinContent."Min. Qty.", BinContent."Qty. per Unit of Measure", PutAwayTemplLine."Find Empty Bin"
  - Incoming path 3: IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True -> IF (FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode)) = True
    - BinContentQtyBase := BinContent."Quantity (Base)" + BinContent."Put-away Quantity (Base)" + BinContent."Positive Adjmt. Qty. (Base)" (source line 131)
      - Upstream BinContent."Quantity (Base)" has no tracked assignment on this path
      - Upstream BinContent."Put-away Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: PutAwayTemplLine."Find Bin w. Less than Min. Qty", BinContent."Min. Qty.", BinContent."Qty. per Unit of Measure", PutAwayTemplLine."Find Empty Bin"
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BinContent."Max. Qty." <> 0) AND                          (BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" >= BinContentQtyBase)
- Source: Codeunit7313.txt:137
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Max. Qty. [Field 16, Decimal]
  - BinContent -> Table 7302 (Bin Content).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True -> IF (FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode)) = True -> IF ((NOT PutAwayTemplLine."Find Bin w. Less than Min. Qty" OR                         (BinContentQtyBas…) = True
    - BinContentQtyBase := BinContent."Quantity (Base)" + BinContent."Put-away Quantity (Base)" + BinContent."Positive Adjmt. Qty. (Base)" (source line 131)
      - Upstream BinContent."Quantity (Base)" has no tracked assignment on this path
      - Upstream BinContent."Put-away Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: BinContent."Max. Qty.", BinContent."Qty. per Unit of Measure"
  - Incoming path 2: IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True -> IF (FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode)) = True -> IF ((NOT PutAwayTemplLine."Find Bin w. Less than Min. Qty" OR                         (BinContentQtyBas…) = True
    - BinContentQtyBase := BinContent."Quantity (Base)" + BinContent."Put-away Quantity (Base)" + BinContent."Positive Adjmt. Qty. (Base)" (source line 131)
      - Upstream BinContent."Quantity (Base)" has no tracked assignment on this path
      - Upstream BinContent."Put-away Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: BinContent."Max. Qty.", BinContent."Qty. per Unit of Measure"
  - Incoming path 3: IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True -> IF (FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode)) = True -> IF ((NOT PutAwayTemplLine."Find Bin w. Less than Min. Qty" OR                         (BinContentQtyBas…) = True
    - BinContentQtyBase := BinContent."Quantity (Base)" + BinContent."Put-away Quantity (Base)" + BinContent."Positive Adjmt. Qty. (Base)" (source line 131)
      - Upstream BinContent."Quantity (Base)" has no tracked assignment on this path
      - Upstream BinContent."Put-away Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: BinContent."Max. Qty.", BinContent."Qty. per Unit of Measure"
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPutAwayBase > RemQtyToPutAwayBase
- Source: Codeunit7313.txt:141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True -> IF (FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode)) = True -> IF ((NOT PutAwayTemplLine."Find Bin w. Less than Min. Qty" OR                         (BinContentQtyBas…) = True -> IF ((BinContent."Max. Qty." <> 0) AND                          (BinContent."Max. Qty." * BinContent."Qt…) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 140)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - Incoming path 2: IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True -> IF (FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode)) = True -> IF ((NOT PutAwayTemplLine."Find Bin w. Less than Min. Qty" OR                         (BinContentQtyBas…) = True -> IF ((BinContent."Max. Qty." <> 0) AND                          (BinContent."Max. Qty." * BinContent."Qt…) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 140)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - Incoming path 3: IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin") OR                P…) = True -> IF (FindBinContent("Location Code","Item No.","Variant Code",WarehouseClassCode)) = True -> IF ((NOT PutAwayTemplLine."Find Bin w. Less than Min. Qty" OR                         (BinContentQtyBas…) = True -> IF ((BinContent."Max. Qty." <> 0) AND                          (BinContent."Max. Qty." * BinContent."Qt…) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 140)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (BinContent."Max. Qty." <> 0) AND                          (BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" >= BinContentQtyBase)
- Source: Codeunit7313.txt:144
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Max. Qty. [Field 16, Decimal]
  - BinContent -> Table 7302 (Bin Content).Qty. per Unit of Measure [Field 5404, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - BinContentQtyBase := BinContent."Quantity (Base)" + BinContent."Put-away Quantity (Base)" + BinContent."Positive Adjmt. Qty. (Base)" (source line 131)
      - Upstream BinContent."Quantity (Base)" has no tracked assignment on this path
      - Upstream BinContent."Put-away Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: BinContent."Max. Qty.", BinContent."Qty. per Unit of Measure"
  - Incoming path 2: CASE  -> CASE 
    - BinContentQtyBase := BinContent."Quantity (Base)" + BinContent."Put-away Quantity (Base)" + BinContent."Positive Adjmt. Qty. (Base)" (source line 131)
      - Upstream BinContent."Quantity (Base)" has no tracked assignment on this path
      - Upstream BinContent."Put-away Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: BinContent."Max. Qty.", BinContent."Qty. per Unit of Measure"
  - Incoming path 3: CASE  -> CASE 
    - BinContentQtyBase := BinContent."Quantity (Base)" + BinContent."Put-away Quantity (Base)" + BinContent."Positive Adjmt. Qty. (Base)" (source line 131)
      - Upstream BinContent."Quantity (Base)" has no tracked assignment on this path
      - Upstream BinContent."Put-away Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: BinContent."Max. Qty.", BinContent."Qty. per Unit of Measure"
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPutAwayBase > RemQtyToPutAwayBase
- Source: Codeunit7313.txt:149
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((BinContent."Max. Qty." <> 0) AND                          (BinContent."Max. Qty." * BinContent."Qt…) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 147)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - Incoming path 2: CASE  -> CASE  -> IF ((BinContent."Max. Qty." <> 0) AND                          (BinContent."Max. Qty." * BinContent."Qt…) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 147)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - Incoming path 3: CASE  -> CASE  -> IF ((BinContent."Max. Qty." <> 0) AND                          (BinContent."Max. Qty." * BinContent."Qt…) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 147)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindBin("Location Code",WarehouseClassCode)
- Source: Codeunit7313.txt:160
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: WarehouseClassCode
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: WarehouseClassCode
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (PutAwayTemplHeader.Code = '') = False -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: WarehouseClassCode
  - 31 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(                          "Location Code",Bin.Code,"Item No.","Variant Code",PutAwayItemUOM.Code)
- Source: Codeunit7313.txt:164
- Table field references:
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
  - PutAwayItemUOM -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (FindBin("Location Code",WarehouseClassCode)) = True
    - Unresolved incoming values: Bin.Code, PutAwayItemUOM.Code
  - Incoming path 2: IF (PutAwayTemplHeader.Code = '') = True -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (FindBin("Location Code",WarehouseClassCode)) = True
    - Unresolved incoming values: Bin.Code, PutAwayItemUOM.Code
  - Incoming path 3: IF (PutAwayTemplHeader.Code = '') = False -> IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (FindBin("Location Code",WarehouseClassCode)) = True
    - Unresolved incoming values: Bin.Code, PutAwayItemUOM.Code
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent."Max. Qty." <> 0
- Source: Codeunit7313.txt:173
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Max. Qty. [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (FindBin("Location Code",WarehouseClassCode)) = True -> IF (BinContent.GET(                          "Location Code",Bin.Code,"Item No.","Variant Code",PutAway…) = True
    - Unresolved incoming values: BinContent."Max. Qty."
  - Incoming path 2: IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (FindBin("Location Code",WarehouseClassCode)) = True -> IF (BinContent.GET(                          "Location Code",Bin.Code,"Item No.","Variant Code",PutAway…) = True
    - Unresolved incoming values: BinContent."Max. Qty."
  - Incoming path 3: IF (NOT PutAwayTemplLine.FIND('-')) = True -> IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (FindBin("Location Code",WarehouseClassCode)) = True -> IF (BinContent.GET(                          "Location Code",Bin.Code,"Item No.","Variant Code",PutAway…) = True
    - Unresolved incoming values: BinContent."Max. Qty."
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPutAwayBase > RemQtyToPutAwayBase
- Source: Codeunit7313.txt:175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (FindBin("Location Code",WarehouseClassCode)) = True -> IF (BinContent.GET(                          "Location Code",Bin.Code,"Item No.","Variant Code",PutAway…) = True -> IF (BinContent."Max. Qty." <> 0) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 174)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - Incoming path 2: IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (FindBin("Location Code",WarehouseClassCode)) = True -> IF (BinContent.GET(                          "Location Code",Bin.Code,"Item No.","Variant Code",PutAway…) = True -> IF (BinContent."Max. Qty." <> 0) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 174)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - Incoming path 3: IF ("Qty. per Unit of Measure" > PutAwayItemUOM."Qty. per Unit of Measure") = True -> IF (RemQtyToPutAwayBase = 0) = True -> IF (Location."Directed Put-away and Pick") = False -> IF (FindBin("Location Code",WarehouseClassCode)) = True -> IF (BinContent.GET(                          "Location Code",Bin.Code,"Item No.","Variant Code",PutAway…) = True -> IF (BinContent."Max. Qty." <> 0) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 174)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent."Max. Qty." <> 0
- Source: Codeunit7313.txt:180
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Max. Qty. [Field 16, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: BinContent."Max. Qty."
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: BinContent."Max. Qty."
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: BinContent."Max. Qty."
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPutAwayBase > RemQtyToPutAwayBase
- Source: Codeunit7313.txt:183
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (BinContent."Max. Qty." <> 0) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 181)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - Incoming path 2: CASE  -> CASE  -> IF (BinContent."Max. Qty." <> 0) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 181)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - Incoming path 3: CASE  -> CASE  -> IF (BinContent."Max. Qty." <> 0) = True
    - QtyToPutAwayBase := BinContent."Max. Qty." * BinContent."Qty. per Unit of Measure" - BinContentQtyBase (source line 181)
      - Upstream BinContent."Max. Qty." has no tracked assignment on this path
      - Upstream BinContent."Qty. per Unit of Measure" has no tracked assignment on this path
    - Unresolved incoming values: RemQtyToPutAwayBase
  - 65 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WMSMgt.GetDefaultBin("Item No.","Variant Code","Location Code",Bin.Code)
- Source: Codeunit7313.txt:194
- Table field references:
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((BinContent."Max. Qty." <> 0) AND                          (BinContent."Max. Qty." * BinContent."Qt…) = True -> IF (QtyToPutAwayBase > RemQtyToPutAwayBase) = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: Bin.Code
  - Incoming path 2: IF ((BinContent."Max. Qty." <> 0) AND                          (BinContent."Max. Qty." * BinContent."Qt…) = True -> IF (QtyToPutAwayBase > RemQtyToPutAwayBase) = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: Bin.Code
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Bin.Code
  - 82 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EverythingHandled AND Location."Always Create Put-away Line"
- Source: Codeunit7313.txt:200
- Table field references:
  - Location -> Table 14 (Location).Always Create Put-away Line [Field 7319, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> CASE  -> IF (WMSMgt.GetDefaultBin("Item No.","Variant Code","Location Code",Bin.Code)) = True -> CASE 
    - Unresolved incoming values: EverythingHandled, Location."Always Create Put-away Line"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: EverythingHandled, Location."Always Create Put-away Line"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: EverythingHandled, Location."Always Create Put-away Line"
  - 82 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPickBase > 0
- Source: Codeunit7313.txt:205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: QtyToPickBase
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: QtyToPickBase
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: QtyToPickBase
  - 82 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertBreakPackageLines
- Source: Codeunit7313.txt:206
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (QtyToPickBase > 0) = True
    - Unresolved incoming values: InsertBreakPackageLines
  - Incoming path 2: CASE  -> CASE  -> IF (QtyToPickBase > 0) = True
    - Unresolved incoming values: InsertBreakPackageLines
  - Incoming path 3: CASE  -> CASE  -> IF (QtyToPickBase > 0) = True
    - Unresolved incoming values: InsertBreakPackageLines
  - 82 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Unit of Measure Code" <> PutAwayItemUOM.Code) AND                Location."Directed Put-away and Pick"
- Source: Codeunit7313.txt:211
- Table field references:
  - PutAwayItemUOM -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (QtyToPickBase > 0) = True -> IF (InsertBreakPackageLines) = False
    - Unresolved incoming values: PutAwayItemUOM.Code, Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE  -> IF (QtyToPickBase > 0) = True -> IF (InsertBreakPackageLines) = False
    - Unresolved incoming values: PutAwayItemUOM.Code, Location."Directed Put-away and Pick"
  - Incoming path 3: CASE  -> CASE  -> IF (QtyToPickBase > 0) = True -> IF (InsertBreakPackageLines) = False
    - Unresolved incoming values: PutAwayItemUOM.Code, Location."Directed Put-away and Pick"
  - 82 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MessageText = ''
- Source: Codeunit7313.txt:221
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (QtyToPickBase > 0) = False
    - Unresolved incoming values: MessageText
  - Incoming path 2: CASE  -> CASE  -> IF (QtyToPickBase > 0) = False
    - Unresolved incoming values: MessageText
  - Incoming path 3: CASE  -> CASE  -> IF (QtyToPickBase > 0) = False
    - Unresolved incoming values: MessageText
  - 82 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7313.txt:222
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (QtyToPickBase > 0) = False -> IF (MessageText = '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE  -> IF (QtyToPickBase > 0) = False -> IF (MessageText = '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: CASE  -> CASE  -> IF (QtyToPickBase > 0) = False -> IF (MessageText = '') = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 82 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.CreateNewWhseActivity

IF condition: (WhseActivHeader."No." = '') AND InsertHeader
- Source: Codeunit7313.txt:266
- Table field references:
  - WhseActivHeader -> Table 5766 (Warehouse Activity Header).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivHeader."No.", InsertHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Source Type" = 0
- Source: Codeunit7313.txt:279
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Source Type [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True
    - WhseActivLine."Source Type" := "Source Type" (source line 274)
  - Incoming path 2: IF ((WhseActivHeader."No." = '') AND InsertHeader) = False
    - WhseActivLine."Source Type" := "Source Type" (source line 274)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BreakbulkFilter
- Source: Codeunit7313.txt:291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = True
    - Unresolved incoming values: BreakbulkFilter
  - Incoming path 2: IF ((WhseActivHeader."No." = '') AND InsertHeader) = False -> IF (WhseActivLine."Source Type" = 0) = True
    - Unresolved incoming values: BreakbulkFilter
  - Incoming path 3: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = False
    - Unresolved incoming values: BreakbulkFilter
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ActionType
- Source: Codeunit7313.txt:293
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EmptyZoneBin
- Source: Codeunit7313.txt:301
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."No." = '') AND InsertHeader) = False -> IF (WhseActivLine."Source Type" = 0) = False -> IF (BreakbulkFilter) = False -> CASE ActionType IN (ActionType::Place)
    - Unresolved incoming values: EmptyZoneBin
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine."Bin Code" <> ''
- Source: Codeunit7313.txt:310
- Table field references:
  - WhseActivLine -> Table 5767 (Warehouse Activity Line).Bin Code [Field 7300, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE ActionType IN (ActionType::Take)
    - WhseActivLine."Bin Code" := "Bin Code" (source line 296)
  - Incoming path 2: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE ActionType IN (ActionType::Place) -> IF (NOT EmptyZoneBin) = True
    - Unresolved incoming values: WhseActivLine."Bin Code"
  - Incoming path 3: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE ActionType IN (ActionType::Place) -> IF (NOT EmptyZoneBin) = False
    - Unresolved incoming values: WhseActivLine."Bin Code"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BreakPackage OR (ActionType = 0) OR            NOT Location."Directed Put-away and Pick"
- Source: Codeunit7313.txt:323
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE ActionType IN (ActionType::Take) -> IF (WhseActivLine."Bin Code" <> '') = True
    - Unresolved incoming values: BreakPackage, ActionType, Location."Directed Put-away and Pick"
  - Incoming path 2: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE ActionType IN (ActionType::Place) -> IF (NOT EmptyZoneBin) = True -> IF (WhseActivLine."Bin Code" <> '') = True
    - Unresolved incoming values: BreakPackage, ActionType, Location."Directed Put-away and Pick"
  - Incoming path 3: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE ActionType IN (ActionType::Place) -> IF (NOT EmptyZoneBin) = False -> IF (WhseActivLine."Bin Code" <> '') = True
    - Unresolved incoming values: BreakPackage, ActionType, Location."Directed Put-away and Pick"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToHandleBase <> 0
- Source: Codeunit7313.txt:333
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE ActionType IN (ActionType::Take) -> IF (WhseActivLine."Bin Code" <> '') = True -> IF (BreakPackage OR (ActionType = 0) OR            NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: QtyToHandleBase
  - Incoming path 2: IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE ActionType IN (ActionType::Place) -> IF (NOT EmptyZoneBin) = True -> IF (WhseActivLine."Bin Code" <> '') = True -> IF (BreakPackage OR (ActionType = 0) OR            NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: QtyToHandleBase
  - Incoming path 3: IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE ActionType IN (ActionType::Place) -> IF (NOT EmptyZoneBin) = False -> IF (WhseActivLine."Bin Code" <> '') = True -> IF (BreakPackage OR (ActionType = 0) OR            NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: QtyToHandleBase
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DoNotFillQtytoHandle
- Source: Codeunit7313.txt:338
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE 
    - Unresolved incoming values: DoNotFillQtytoHandle
  - Incoming path 2: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE 
    - Unresolved incoming values: DoNotFillQtytoHandle
  - Incoming path 3: IF ((WhseActivHeader."No." = '') AND InsertHeader) = False -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE 
    - Unresolved incoming values: DoNotFillQtytoHandle
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: Codeunit7313.txt:344
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE  -> IF (DoNotFillQtytoHandle) = True -> CASE 
  - Incoming path 2: IF ((WhseActivHeader."No." = '') AND InsertHeader) = False -> IF (WhseActivLine."Source Type" = 0) = True -> IF (BreakbulkFilter) = True -> CASE  -> IF (DoNotFillQtytoHandle) = True -> CASE 
  - Incoming path 3: IF ((WhseActivHeader."No." = '') AND InsertHeader) = True -> IF (WhseActivLine."Source Type" = 0) = False -> IF (BreakbulkFilter) = True -> CASE  -> IF (DoNotFillQtytoHandle) = True -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.FindBin

IF condition: PutAwayTemplLine."Find Empty Bin"
- Source: Codeunit7313.txt:445
- Table field references:
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Empty Bin [Field 9, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PutAwayTemplLine."Find Empty Bin"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('+')
- Source: Codeunit7313.txt:447
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PutAwayTemplLine."Find Empty Bin") = True
  - Incoming path 2: IF (PutAwayTemplLine."Find Empty Bin") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin")
- Source: Codeunit7313.txt:448
- Table field references:
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Empty Bin [Field 9, Boolean]
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Floating Bin [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PutAwayTemplLine."Find Empty Bin") = True -> IF (FIND('+')) = True
    - Unresolved incoming values: PutAwayTemplLine."Find Empty Bin", PutAwayTemplLine."Find Floating Bin"
  - Incoming path 2: IF (PutAwayTemplLine."Find Empty Bin") = False -> IF (FIND('+')) = True
    - Unresolved incoming values: PutAwayTemplLine."Find Empty Bin", PutAwayTemplLine."Find Floating Bin"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine.ISEMPTY
- Source: Codeunit7313.txt:456
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PutAwayTemplLine."Find Empty Bin") = True -> IF (FIND('+')) = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin")) = True
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - Incoming path 2: IF (PutAwayTemplLine."Find Empty Bin") = False -> IF (FIND('+')) = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin")) = True
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - Incoming path 3: IF (PutAwayTemplLine."Find Empty Bin") = True -> IF (FIND('+')) = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin")) = False
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PutAwayTemplLine."Find Floating Bin" OR IsFloatingBin
- Source: Codeunit7313.txt:457
- Table field references:
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Floating Bin [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PutAwayTemplLine."Find Empty Bin") = True -> IF (FIND('+')) = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin")) = True -> IF (WhseActivLine.ISEMPTY) = True
    - Unresolved incoming values: PutAwayTemplLine."Find Floating Bin", IsFloatingBin
  - Incoming path 2: IF (PutAwayTemplLine."Find Empty Bin") = False -> IF (FIND('+')) = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin")) = True -> IF (WhseActivLine.ISEMPTY) = True
    - Unresolved incoming values: PutAwayTemplLine."Find Floating Bin", IsFloatingBin
  - Incoming path 3: IF (PutAwayTemplLine."Find Empty Bin") = True -> IF (FIND('+')) = True -> IF (NOT (PutAwayTemplLine."Find Empty Bin" OR PutAwayTemplLine."Find Floating Bin")) = False -> IF (WhseActivLine.ISEMPTY) = True
    - Unresolved incoming values: PutAwayTemplLine."Find Floating Bin", IsFloatingBin
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsFloatingBin
- Source: Codeunit7313.txt:460
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PutAwayTemplLine."Find Empty Bin") = True -> IF (FIND('+')) = False
    - Unresolved incoming values: IsFloatingBin
  - Incoming path 2: IF (PutAwayTemplLine."Find Empty Bin") = False -> IF (FIND('+')) = False
    - Unresolved incoming values: IsFloatingBin
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.FindBinContent

IF condition: PutAwayTemplLine."Find Fixed Bin"
- Source: Codeunit7313.txt:410
- Table field references:
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Fixed Bin [Field 4, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PutAwayTemplLine."Find Fixed Bin"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PutAwayTemplLine."Find Same Item"
- Source: Codeunit7313.txt:417
- Table field references:
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Same Item [Field 6, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PutAwayTemplLine."Find Fixed Bin") = True
    - Unresolved incoming values: PutAwayTemplLine."Find Same Item"
  - Incoming path 2: IF (PutAwayTemplLine."Find Fixed Bin") = False
    - Unresolved incoming values: PutAwayTemplLine."Find Same Item"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PutAwayTemplLine."Find Unit of Measure Match"
- Source: Codeunit7313.txt:423
- Table field references:
  - PutAwayTemplLine -> Table 7308 (Put-away Template Line).Find Unit of Measure Match [Field 7, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PutAwayTemplLine."Find Fixed Bin") = True -> IF (PutAwayTemplLine."Find Same Item") = True
    - Unresolved incoming values: PutAwayTemplLine."Find Unit of Measure Match"
  - Incoming path 2: IF (PutAwayTemplLine."Find Fixed Bin") = False -> IF (PutAwayTemplLine."Find Same Item") = True
    - Unresolved incoming values: PutAwayTemplLine."Find Unit of Measure Match"
  - Incoming path 3: IF (PutAwayTemplLine."Find Fixed Bin") = True -> IF (PutAwayTemplLine."Find Same Item") = False
    - Unresolved incoming values: PutAwayTemplLine."Find Unit of Measure Match"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('+')
- Source: Codeunit7313.txt:425
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PutAwayTemplLine."Find Fixed Bin") = True -> IF (PutAwayTemplLine."Find Same Item") = True -> IF (PutAwayTemplLine."Find Unit of Measure Match") = True
  - Incoming path 2: IF (PutAwayTemplLine."Find Fixed Bin") = False -> IF (PutAwayTemplLine."Find Same Item") = True -> IF (PutAwayTemplLine."Find Unit of Measure Match") = True
  - Incoming path 3: IF (PutAwayTemplLine."Find Fixed Bin") = True -> IF (PutAwayTemplLine."Find Same Item") = False -> IF (PutAwayTemplLine."Find Unit of Measure Match") = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetBin

IF condition: (Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)
- Source: Codeunit7313.txt:587
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetFirstPutAwayDocument

IF condition: Found
- Source: Codeunit7313.txt:704
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Found := TempWhseActivHeader.FIND('-') (source line 703)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetItemAndSKU

IF condition: Item."No." <> ItemNo
- Source: Codeunit7313.txt:595
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemNo <> SKU."Item No.") OR          (LocationCode <> SKU."Location Code") OR          (VariantCode <> SKU."Variant Code")
- Source: Codeunit7313.txt:599
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Item No. [Field 1, Code20]
  - SKU -> Table 5700 (Stockkeeping Unit).Location Code [Field 3, Code10]
  - SKU -> Table 5700 (Stockkeeping Unit).Variant Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: ItemNo, SKU."Item No.", LocationCode, SKU."Location Code", VariantCode, SKU."Variant Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False
    - Unresolved incoming values: ItemNo, SKU."Item No.", LocationCode, SKU."Location Code", VariantCode, SKU."Variant Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SKU.GET(Location.Code,Item."No.",PostedWhseRcptLine."Variant Code")
- Source: Codeunit7313.txt:603
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
  - Item -> Table 27 (Item).No. [Field 1, Code20]
  - PostedWhseRcptLine -> Table 7319 (Posted Whse. Receipt Line).Variant Code [Field 31, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True -> IF ((ItemNo <> SKU."Item No.") OR          (LocationCode <> SKU."Location Code") OR          (VariantCo…) = True
    - Unresolved incoming values: Location.Code, Item."No.", PostedWhseRcptLine."Variant Code"
  - Incoming path 2: IF (Item."No." <> ItemNo) = False -> IF ((ItemNo <> SKU."Item No.") OR          (LocationCode <> SKU."Location Code") OR          (VariantCo…) = True
    - Unresolved incoming values: Location.Code, Item."No.", PostedWhseRcptLine."Variant Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetLocation

IF condition: LocationCode <> Location.Code
- Source: Codeunit7313.txt:581
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode, Location.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetNextPutAwayDocument

IF condition: Found
- Source: Codeunit7313.txt:719
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Found := TempWhseActivHeader.NEXT <> 0 (source line 718)
      - Upstream TempWhseActivHeader.NEXT has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetPutAwayTemplate

IF condition: SKU."Put-away Template Code" <> ''
- Source: Codeunit7313.txt:650
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Put-away Template Code [Field 7302, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SKU."Put-away Template Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKU."Put-away Template Code" <> PutAwayTemplHeader.Code
- Source: Codeunit7313.txt:651
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Put-away Template Code [Field 7302, Code10]
  - PutAwayTemplHeader -> Table 7307 (Put-away Template Header).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SKU."Put-away Template Code" <> '') = True
    - Unresolved incoming values: SKU."Put-away Template Code", PutAwayTemplHeader.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PutAwayTemplHeader.GET(SKU."Put-away Template Code")
- Source: Codeunit7313.txt:652
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Put-away Template Code [Field 7302, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SKU."Put-away Template Code" <> '') = True -> IF (SKU."Put-away Template Code" <> PutAwayTemplHeader.Code) = True
    - Unresolved incoming values: SKU."Put-away Template Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Put-away Template Code" <> '') AND                (Item."Put-away Template Code" <> PutAwayTemplHeader.Code)
- Source: Codeunit7313.txt:653
- Table field references:
  - Item -> Table 27 (Item).Put-away Template Code [Field 7302, Code10]
  - PutAwayTemplHeader -> Table 7307 (Put-away Template Header).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SKU."Put-away Template Code" <> '') = True -> IF (SKU."Put-away Template Code" <> PutAwayTemplHeader.Code) = True -> IF (NOT PutAwayTemplHeader.GET(SKU."Put-away Template Code")) = True
    - Unresolved incoming values: Item."Put-away Template Code", PutAwayTemplHeader.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PutAwayTemplHeader.GET(Item."Put-away Template Code")
- Source: Codeunit7313.txt:656
- Table field references:
  - Item -> Table 27 (Item).Put-away Template Code [Field 7302, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SKU."Put-away Template Code" <> '') = True -> IF (SKU."Put-away Template Code" <> PutAwayTemplHeader.Code) = True -> IF (NOT PutAwayTemplHeader.GET(SKU."Put-away Template Code")) = True -> IF ((Item."Put-away Template Code" <> '') AND                (Item."Put-away Template Code" <> PutAwayT…) = True
    - Unresolved incoming values: Item."Put-away Template Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PutAwayTemplHeader.Code <> Location."Put-away Template Code")
- Source: Codeunit7313.txt:657
- Table field references:
  - PutAwayTemplHeader -> Table 7307 (Put-away Template Header).Code [Field 1, Code10]
  - Location -> Table 14 (Location).Put-away Template Code [Field 7305, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SKU."Put-away Template Code" <> '') = True -> IF (SKU."Put-away Template Code" <> PutAwayTemplHeader.Code) = True -> IF (NOT PutAwayTemplHeader.GET(SKU."Put-away Template Code")) = True -> IF ((Item."Put-away Template Code" <> '') AND                (Item."Put-away Template Code" <> PutAwayT…) = True -> IF (NOT PutAwayTemplHeader.GET(Item."Put-away Template Code")) = True
    - Unresolved incoming values: PutAwayTemplHeader.Code, Location."Put-away Template Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."Put-away Template Code" <> '') OR            (Item."Put-away Template Code" <> PutAwayTemplHeader.Code)
- Source: Codeunit7313.txt:661
- Table field references:
  - Item -> Table 27 (Item).Put-away Template Code [Field 7302, Code10]
  - PutAwayTemplHeader -> Table 7307 (Put-away Template Header).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SKU."Put-away Template Code" <> '') = False
    - Unresolved incoming values: Item."Put-away Template Code", PutAwayTemplHeader.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PutAwayTemplHeader.GET(Item."Put-away Template Code")
- Source: Codeunit7313.txt:664
- Table field references:
  - Item -> Table 27 (Item).Put-away Template Code [Field 7302, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SKU."Put-away Template Code" <> '') = False -> IF ((Item."Put-away Template Code" <> '') OR            (Item."Put-away Template Code" <> PutAwayTemplH…) = True
    - Unresolved incoming values: Item."Put-away Template Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PutAwayTemplHeader.Code <> Location."Put-away Template Code")
- Source: Codeunit7313.txt:665
- Table field references:
  - PutAwayTemplHeader -> Table 7307 (Put-away Template Header).Code [Field 1, Code10]
  - Location -> Table 14 (Location).Put-away Template Code [Field 7305, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SKU."Put-away Template Code" <> '') = False -> IF ((Item."Put-away Template Code" <> '') OR            (Item."Put-away Template Code" <> PutAwayTemplH…) = True -> IF (NOT PutAwayTemplHeader.GET(Item."Put-away Template Code")) = True
    - Unresolved incoming values: PutAwayTemplHeader.Code, Location."Put-away Template Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetPutAwayUOM

IF condition: NOT Location."Directed Put-away and Pick"
- Source: Codeunit7313.txt:622
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = PutAwayItemUOM."Item No.") AND          (SKU."Put-away Unit of Measure Code" = PutAwayItemUOM.Code)
- Source: Codeunit7313.txt:627
- Table field references:
  - PutAwayItemUOM -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - PutAwayItemUOM -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
  - SKU -> Table 5700 (Stockkeeping Unit).Item No. [Field 1, Code20]
  - SKU -> Table 5700 (Stockkeeping Unit).Put-away Unit of Measure Code [Field 7307, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True
    - PutAwayItemUOM.Code := PostedWhseRcptLine."Unit of Measure Code" (source line 623)
      - Upstream PostedWhseRcptLine."Unit of Measure Code" has no tracked assignment on this path
    - Unresolved incoming values: PutAwayItemUOM."Item No.", SKU."Item No.", SKU."Put-away Unit of Measure Code"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: PutAwayItemUOM."Item No.", PutAwayItemUOM.Code, SKU."Item No.", SKU."Put-away Unit of Measure Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.") OR           (SKU."Put-away Unit of Measure Code" <> PutAwayItemUOM.Code))
- Source: Codeunit7313.txt:633
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Put-away Unit of Measure Code [Field 7307, Code10]
  - Item -> Table 27 (Item).No. [Field 1, Code20]
  - PutAwayItemUOM -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - PutAwayItemUOM -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = True
    - PutAwayItemUOM.Code := PostedWhseRcptLine."Unit of Measure Code" (source line 623)
      - Upstream PostedWhseRcptLine."Unit of Measure Code" has no tracked assignment on this path
    - Unresolved incoming values: SKU."Put-away Unit of Measure Code", Item."No.", PutAwayItemUOM."Item No."
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = True
    - Unresolved incoming values: SKU."Put-away Unit of Measure Code", Item."No.", PutAwayItemUOM."Item No.", PutAwayItemUOM.Code
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = False
    - PutAwayItemUOM.Code := PostedWhseRcptLine."Unit of Measure Code" (source line 623)
      - Upstream PostedWhseRcptLine."Unit of Measure Code" has no tracked assignment on this path
    - Unresolved incoming values: SKU."Put-away Unit of Measure Code", Item."No.", PutAwayItemUOM."Item No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PutAwayItemUOM.GET(Item."No.",SKU."Put-away Unit of Measure Code")
- Source: Codeunit7313.txt:637
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
  - SKU -> Table 5700 (Stockkeeping Unit).Put-away Unit of Measure Code [Field 7307, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = True -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = True
    - Unresolved incoming values: Item."No.", SKU."Put-away Unit of Measure Code"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = True -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = True
    - Unresolved incoming values: Item."No.", SKU."Put-away Unit of Measure Code"
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = False -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = True
    - Unresolved incoming values: Item."No.", SKU."Put-away Unit of Measure Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PutAwayItemUOM.GET(Item."No.",Item."Put-away Unit of Measure Code")
- Source: Codeunit7313.txt:638
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
  - Item -> Table 27 (Item).Put-away Unit of Measure Code [Field 7307, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = True -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = True -> IF (NOT PutAwayItemUOM.GET(Item."No.",SKU."Put-away Unit of Measure Code")) = True
    - Unresolved incoming values: Item."No.", Item."Put-away Unit of Measure Code"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = True -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = True -> IF (NOT PutAwayItemUOM.GET(Item."No.",SKU."Put-away Unit of Measure Code")) = True
    - Unresolved incoming values: Item."No.", Item."Put-away Unit of Measure Code"
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = False -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = True -> IF (NOT PutAwayItemUOM.GET(Item."No.",SKU."Put-away Unit of Measure Code")) = True
    - Unresolved incoming values: Item."No.", Item."Put-away Unit of Measure Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Item."No." <> PutAwayItemUOM."Item No.") OR            (Item."Put-away Unit of Measure Code" <> PutAwayItemUOM.Code)
- Source: Codeunit7313.txt:641
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
  - PutAwayItemUOM -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - Item -> Table 27 (Item).Put-away Unit of Measure Code [Field 7307, Code10]
  - PutAwayItemUOM -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = True -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = False
    - PutAwayItemUOM.Code := PostedWhseRcptLine."Unit of Measure Code" (source line 623)
      - Upstream PostedWhseRcptLine."Unit of Measure Code" has no tracked assignment on this path
    - Unresolved incoming values: Item."No.", PutAwayItemUOM."Item No.", Item."Put-away Unit of Measure Code"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = True -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = False
    - Unresolved incoming values: Item."No.", PutAwayItemUOM."Item No.", Item."Put-away Unit of Measure Code", PutAwayItemUOM.Code
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = False -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = False
    - PutAwayItemUOM.Code := PostedWhseRcptLine."Unit of Measure Code" (source line 623)
      - Upstream PostedWhseRcptLine."Unit of Measure Code" has no tracked assignment on this path
    - Unresolved incoming values: Item."No.", PutAwayItemUOM."Item No.", Item."Put-away Unit of Measure Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PutAwayItemUOM.GET(Item."No.",Item."Put-away Unit of Measure Code")
- Source: Codeunit7313.txt:644
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
  - Item -> Table 27 (Item).Put-away Unit of Measure Code [Field 7307, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = True -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = False -> IF ((Item."No." <> PutAwayItemUOM."Item No.") OR            (Item."Put-away Unit of Measure Code" <> Pu…) = True
    - Unresolved incoming values: Item."No.", Item."Put-away Unit of Measure Code"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = True -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = False -> IF ((Item."No." <> PutAwayItemUOM."Item No.") OR            (Item."Put-away Unit of Measure Code" <> Pu…) = True
    - Unresolved incoming values: Item."No.", Item."Put-away Unit of Measure Code"
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PutAwayItemUOM."Item No." <> '') AND (PutAwayItemUOM.Code <> '') AND          (SKU."Item No." = Pu…) = False -> IF ((SKU."Put-away Unit of Measure Code" <> '') AND          ((Item."No." <> PutAwayItemUOM."Item No.")…) = False -> IF ((Item."No." <> PutAwayItemUOM."Item No.") OR            (Item."Put-away Unit of Measure Code" <> Pu…) = True
    - Unresolved incoming values: Item."No.", Item."Put-away Unit of Measure Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetQtyHandledBase

IF condition: TempWhseItemTrkgLine.FIND('-')
- Source: Codeunit7313.txt:752
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetSpecEquipmentCode

CASE condition: Location."Special Equipment"
- Source: Codeunit7313.txt:553
- Table field references:
  - Location -> Table 14 (Location).Special Equipment [Field 7321, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Bin."Special Equipment Code" <> ''
- Source: Codeunit7313.txt:557
- Table field references:
  - Bin -> Table 7354 (Bin).Special Equipment Code [Field 20, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Location."Special Equipment" IN (Location."Special Equipment"::"According to Bin")
    - Unresolved incoming values: Bin."Special Equipment Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKU."Special Equipment Code" <> ''
- Source: Codeunit7313.txt:560
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Special Equipment Code [Field 7301, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Location."Special Equipment" IN (Location."Special Equipment"::"According to Bin") -> IF (Bin."Special Equipment Code" <> '') = True
    - Unresolved incoming values: SKU."Special Equipment Code"
  - Incoming path 2: CASE Location."Special Equipment" IN (Location."Special Equipment"::"According to Bin") -> IF (Bin."Special Equipment Code" <> '') = False
    - Unresolved incoming values: SKU."Special Equipment Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SKU."Special Equipment Code" <> ''
- Source: Codeunit7313.txt:567
- Table field references:
  - SKU -> Table 5700 (Stockkeeping Unit).Special Equipment Code [Field 7301, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Location."Special Equipment" IN (Location."Special Equipment"::"According to SKU/Item")
    - Unresolved incoming values: SKU."Special Equipment Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Special Equipment Code" <> ''
- Source: Codeunit7313.txt:570
- Table field references:
  - Item -> Table 27 (Item).Special Equipment Code [Field 7301, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Location."Special Equipment" IN (Location."Special Equipment"::"According to SKU/Item") -> IF (SKU."Special Equipment Code" <> '') = True
    - Unresolved incoming values: Item."Special Equipment Code"
  - Incoming path 2: CASE Location."Special Equipment" IN (Location."Special Equipment"::"According to SKU/Item") -> IF (SKU."Special Equipment Code" <> '') = False
    - Unresolved incoming values: Item."Special Equipment Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.GetWarehouseClassCode

IF condition: (Item."Item Category Code" <> ProductGroup."Item Category Code") OR          (Item."Product Group Code" <> ProductGroup.Code)
- Source: Codeunit7313.txt:610
- Table field references:
  - Item -> Table 27 (Item).Item Category Code [Field 5702, Code10]
  - ProductGroup -> Table 5723 (Product Group).Item Category Code [Field 1, Code10]
  - Item -> Table 27 (Item).Product Group Code [Field 5704, Code10]
  - ProductGroup -> Table 5723 (Product Group).Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Category Code", ProductGroup."Item Category Code", Item."Product Group Code", ProductGroup.Code
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")
- Source: Codeunit7313.txt:613
- Table field references:
  - Item -> Table 27 (Item).Item Category Code [Field 5702, Code10]
  - Item -> Table 27 (Item).Product Group Code [Field 5704, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((Item."Item Category Code" <> ProductGroup."Item Category Code") OR          (Item."Product Group C…) = True
    - Unresolved incoming values: Item."Item Category Code", Item."Product Group Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.InsertBreakPackageLines

IF condition: TempWhseActivLine.FIND('-')
- Source: Codeunit7313.txt:248
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.IsFloatingBin

IF condition: Bin.Dedicated = TRUE
- Source: Codeunit7313.txt:823
- Table field references:
  - Bin -> Table 7354 (Bin).Dedicated [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin.Dedicated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit7313.txt:830
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Bin.Dedicated = TRUE) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (Bin.Dedicated = TRUE) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7313.MakeCrossDockPutAway

IF condition: NOT UseCrossDock
- Source: Codeunit7313.txt:772
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseCrossDock
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. Cross-Docked" <> 0
- Source: Codeunit7313.txt:774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UseCrossDock) = True
  - Incoming path 2: IF (NOT UseCrossDock) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Bin Mandatory"
- Source: Codeunit7313.txt:775
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UseCrossDock) = True -> IF ("Qty. Cross-Docked" <> 0) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (NOT UseCrossDock) = False -> IF ("Qty. Cross-Docked" <> 0) = True
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7313.txt:781
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UseCrossDock) = True -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (NOT UseCrossDock) = False -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (NOT UseCrossDock) = True -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7313.txt:790
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UseCrossDock) = True -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (NOT UseCrossDock) = False -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (NOT UseCrossDock) = True -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = False -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CrossDockBinContent.GET("Location Code","Cross-Dock Bin Code","Item No.","Variant Code",UOMCode)
- Source: Codeunit7313.txt:794
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UseCrossDock) = True -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True
    - UOMCode := PutAwayItemUOM.Code (source line 791)
      - Upstream PutAwayItemUOM.Code has no tracked assignment on this path
  - Incoming path 2: IF (NOT UseCrossDock) = False -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True
    - UOMCode := PutAwayItemUOM.Code (source line 791)
      - Upstream PutAwayItemUOM.Code has no tracked assignment on this path
  - Incoming path 3: IF (NOT UseCrossDock) = True -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = False -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True
    - UOMCode := PutAwayItemUOM.Code (source line 791)
      - Upstream PutAwayItemUOM.Code has no tracked assignment on this path
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Bin Mandatory"
- Source: Codeunit7313.txt:798
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UseCrossDock) = True -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (CrossDockBinContent.GET("Location Code","Cross-Dock Bin Code","Item No.","Variant Code",UOMCode)) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (NOT UseCrossDock) = False -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (CrossDockBinContent.GET("Location Code","Cross-Dock Bin Code","Item No.","Variant Code",UOMCode)) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (NOT UseCrossDock) = True -> IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = False -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (CrossDockBinContent.GET("Location Code","Cross-Dock Bin Code","Item No.","Variant Code",UOMCode)) = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7313.txt:804
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (CrossDockBinContent.GET("Location Code","Cross-Dock Bin Code","Item No.","Variant Code",UOMCode)) = True -> IF (NOT Location."Bin Mandatory") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (CrossDockBinContent.GET("Location Code","Cross-Dock Bin Code","Item No.","Variant Code",UOMCode)) = True -> IF (NOT Location."Bin Mandatory") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF ("Qty. Cross-Docked" <> 0) = True -> IF (NOT Location."Bin Mandatory") = False -> IF (Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF (CrossDockBinContent.GET("Location Code","Cross-Dock Bin Code","Item No.","Variant Code",UOMCode)) = True -> IF (NOT Location."Bin Mandatory") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5780.GetUseCrossDock

IF condition: SKU.GET(LocationCode,ItemNo)
- Source: Codeunit5780.txt:42
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode, ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Use Cross-Docking" AND Location."Use Cross-Docking"
- Source: Codeunit5780.txt:45
- Table field references:
  - Item -> Table 27 (Item).Use Cross-Docking [Field 7384, Boolean]
  - Location -> Table 14 (Location).Use Cross-Docking [Field 5729, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SKU.GET(LocationCode,ItemNo)) = True
    - Item."Use Cross-Docking" := SKU."Use Cross-Docking" (source line 43)
      - Upstream SKU."Use Cross-Docking" has no tracked assignment on this path
    - Unresolved incoming values: Location."Use Cross-Docking"
  - Incoming path 2: IF (SKU.GET(LocationCode,ItemNo)) = False
    - Unresolved incoming values: Item."Use Cross-Docking", Location."Use Cross-Docking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetDefaultBin

IF condition: BinContent.FINDFIRST
- Source: Codeunit7302.txt:839
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7303.CreateBinTypeFilter

CASE condition: Type
- Source: Table7303.txt:135
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinType.FIND('-')
- Source: Table7303.txt:145
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE Type IN (Type::Receive)
  - Incoming path 2: CASE Type IN (Type::Ship)
  - Incoming path 3: CASE Type IN (Type::"Put-away")
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | DELETEALL | 2 | 0 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 5766 — Warehouse Activity Header | INSERT | 1 | 0 |
| Table 5767 — Warehouse Activity Line | INSERT | 2 | 0 |
| Table 7302 — Bin Content | INSERT | 1 | 0 |
| Table 5767 — Warehouse Activity Line | MODIFY | 1 | 1 |
| Table 7317 — Warehouse Receipt Line | MODIFY | 1 | 0 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 14 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 11 | 1 |
| Table 32 — Item Ledger Entry | READ | 9 | 0 |
| Table 337 — Reservation Entry | READ | 26 | 0 |
| Table 36 — Sales Header | READ | 5 | 0 |
| Table 37 — Sales Line | READ | 18 | 0 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 4 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 7 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 17 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 2 | 0 |
| Table 5723 — Product Group | READ | 2 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 12 | 0 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5765 — Warehouse Request | READ | 2 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 45 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | READ | 12 | 0 |
| Table 5769 — Warehouse Setup | READ | 5 | 0 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6504 — Serial No. Information | READ | 8 | 0 |
| Table 6505 — Lot No. Information | READ | 8 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7300 — Zone | READ | 3 | 0 |
| Table 7301 — Warehouse Employee | READ | 13 | 0 |
| Table 7302 — Bin Content | READ | 71 | 0 |
| Table 7303 — Bin Type | READ | 12 | 0 |
| Table 7307 — Put-away Template Header | READ | 6 | 0 |
| Table 7308 — Put-away Template Line | READ | 3 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 4 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 13 | 0 |
| Table 7312 — Warehouse Entry | READ | 31 | 1 |
| Table 7316 — Warehouse Receipt Header | READ | 12 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 3 | 0 |
| Table 7318 — Posted Whse. Receipt Header | READ | 1 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 12 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 3 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 2 | 0 |
| Table 7354 — Bin | READ | 23 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 900 — Assembly Header | READ | 2 | 0 |
| Table 901 — Assembly Line | READ | 6 | 0 |
| Table 99000754 — Work Center | READ | 4 | 0 |
| Table 99000758 — Machine Center | READ | 1 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 14 — Location | REF | 8 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 27 — Item | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 6 | 0 |
| Table 39 — Purchase Line | REF | 3 | 0 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 1 | 0 |
| Table 5407 — Prod. Order Component | REF | 4 | 0 |
| Table 5741 — Transfer Line | REF | 4 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 4 | 0 |
| Table 901 — Assembly Line | REF | 2 | 0 |
| Table 14 — Location | RELATION | 18 | 0 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 27 — Item | RELATION | 9 | 0 |
| Table 348 — Dimension | RELATION | 1 | 1 |
| Table 349 — Dimension Value | RELATION | 1 | 1 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 1 |
| Table 5723 — Product Group | RELATION | 1 | 1 |
| Table 7300 — Zone | RELATION | 5 | 0 |
| Table 7303 — Bin Type | RELATION | 1 | 0 |
| Table 7304 — Warehouse Class | RELATION | 1 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 13 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | SOURCE | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VALIDATE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VALIDATE | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VALIDATE | 1 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 14 — Location | VAR | 11 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 8 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 3 | 0 |
| Table 336 — Tracking Specification | VAR | 2 | 0 |
| Table 337 — Reservation Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 4 | 0 |
| Table 37 — Sales Line | VAR | 8 | 0 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 2 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 4 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5723 — Product Group | VAR | 2 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 3 | 0 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 11 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 17 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | VAR | 5 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6504 — Serial No. Information | VAR | 1 | 0 |
| Table 6505 — Lot No. Information | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 2 | 0 |
| Table 7301 — Warehouse Employee | VAR | 6 | 0 |
| Table 7302 — Bin Content | VAR | 19 | 0 |
| Table 7303 — Bin Type | VAR | 3 | 0 |
| Table 7307 — Put-away Template Header | VAR | 1 | 0 |
| Table 7308 — Put-away Template Line | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 11 | 0 |
| Table 7312 — Warehouse Entry | VAR | 8 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 3 | 0 |
| Table 7318 — Posted Whse. Receipt Header | VAR | 1 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 6 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 4 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 9 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 10 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 901 — Assembly Line | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 2 | 0 |
| Table 99000758 — Machine Center | VAR | 1 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5766 — Warehouse Activity Header | WRITE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | WRITE | 3 | 0 |
| Table 5768 — Whse. Cross-Dock Opportunity | WRITE | 2 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | WRITE | 1 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 7313.CalcQtyToPutAway | MODIFIED_STANDARD | Codeunit 7313.CreateBinContent | CHANGED |
| Codeunit 7313.CalcQtyToPutAway | MODIFIED_STANDARD | Codeunit 7313.CreateNewWhseActivity | CHANGED |
| Codeunit 7313.Code | MODIFIED_STANDARD | Codeunit 7313.CreateNewWhseActivity | CHANGED |
| Codeunit 7313.Code | MODIFIED_STANDARD | Table 7302.CalcQtyBase | CHANGED |
| Codeunit 7313.Code | MODIFIED_STANDARD | Table 7303.CreateBinTypeFilter | STANDARD_UNCHANGED |
| Codeunit 7313.CreateBreakPackageLines | MODIFIED_STANDARD | Codeunit 7313.CreateNewWhseActivity | CHANGED |
| Codeunit 7313.CreateNewWhseActivity | CHANGED | Codeunit 7313.AssignPlaceBinZone | MODIFIED_STANDARD |
| Codeunit 7313.CreateNewWhseActivity | CHANGED | Codeunit 7313.GetBin | MODIFIED_STANDARD |
| Codeunit 7313.CreateNewWhseActivity | CHANGED | Codeunit 7313.GetSpecEquipmentCode | MODIFIED_STANDARD |
| Codeunit 7313.InsertWhseActivHeader | CHANGED | Codeunit 7313.Code | MODIFIED_STANDARD |
| Codeunit 7313.InsertWhseActivHeader | CHANGED | Codeunit 7313.InsertTempWhseActivHeader | MODIFIED_STANDARD |
| Codeunit 7313.MakeCrossDockPutAway | MODIFIED_STANDARD | Codeunit 5780.GetUseCrossDock | STANDARD_UNCHANGED |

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

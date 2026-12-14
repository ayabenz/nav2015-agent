# NAV Business Process: Codeunit 7301

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 7301`
- Maximum call depth: `5`
- Procedures discovered: `29`
- CALL edges: `40`
- Procedures with condition analysis: `29`
- Table metadata loaded: `91`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 29 |
| Call edges | 40 |
| Tables referenced | 90 |
| Unresolved call targets | 0 |
| Table usage DELETE | 4 |
| Table usage DELETEALL | 11 |
| Table usage INSERT | 20 |
| Table usage MODIFY | 21 |
| Table usage MODIFYALL | 1 |
| Table usage READ | 825 |
| Table usage REF | 179 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 20 |
| Table usage VAR | 419 |
| Table usage WRITE | 57 |
| Source effect error | 3 |
| Source effect exit | 21 |
| Source effect record_calculation | 5 |
| Source effect record_filter | 50 |
| Source effect record_lookup | 12 |
| Source effect record_validation | 1 |
| Source effect record_write | 10 |

## 3. Procedure call paths

### Codeunit 7301.Code

- Depth: 0
- Call path: Codeunit 7301.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7312 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:41-43` — `WITH WhseJnlLine DO BEGIN
        IF ("Qty. (Absolute)" = 0) AND ("Qty. (Base)" = 0) AND (NOT "Phys. Inventory") THEN
          EXIT;`

---

### Codeunit 7301.DeleteDefaultBinContent

- Depth: 0
- Call path: Codeunit 7301.DeleteDefaultBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | MODIFY | 1 |
| Table 7302 | READ | 6 |
| Table 7302 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:380` — `BinContent.SETCURRENTKEY(Default);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:381` — `BinContent.SETRANGE(Default,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:382` — `BinContent.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:383` — `BinContent.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:384` — `BinContent.SETRANGE("Variant Code",VariantCode);`
- **record_write** — IF (BinContent.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:387` — `BinContent.MODIFY;`

---

### Codeunit 7301.DeleteFromBinContent

- Depth: 0
- Call path: Codeunit 7301.DeleteFromBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | DELETE | 1 |
| Table 7302 | READ | 8 |
| Table 7312 | READ | 9 |
| Table 7302 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:166-169` — `WITH WhseEntry DO BEGIN
        FromBinContent.GET(
          "Location Code","Bin Code","Item No.",
          "Variant Code","Unit of Measure Code");`
- **record_filter** — IF (WhseLNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:172` — `FromBinContent.SETRANGE("Lot No. Filter","Lot No.");`
- **record_filter** — IF (WhseSNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:174` — `FromBinContent.SETRANGE("Serial No. Filter","Serial No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:176` — `FromBinContent.CALCFIELDS("Quantity (Base)","Positive Adjmt. Qty. (Base)","Put-away Quantity (Base)");`
- **record_filter** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:178-179` — `WhseEntry2.SETCURRENTKEY(
            "Item No.","Bin Code","Location Code","Variant Code","Unit of Measure Code");`
- **record_filter** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:180` — `WhseEntry2.SETRANGE("Item No.","Item No.");`
- **record_filter** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:181` — `WhseEntry2.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:182` — `WhseEntry2.SETRANGE("Location Code","Location Code");`
- **record_filter** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:183` — `WhseEntry2.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:184` — `WhseEntry2.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_filter** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN → IF (WhseLNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:186` — `WhseEntry2.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN → IF (WhseSNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:188` — `WhseEntry2.SETRANGE("Serial No.","Serial No.");`
- **record_calculation** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:189` — `WhseEntry2.CALCSUMS(Cubage,Weight,"Qty. (Base)");`
- **record_filter** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:195` — `FromBinContent.SETRANGE("Lot No. Filter");`
- **record_filter** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:196` — `FromBinContent.SETRANGE("Serial No. Filter");`
- **record_calculation** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:197` — `FromBinContent.CALCFIELDS("Quantity (Base)");`
- **record_write** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN → IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) THEN → IF ((FromBinContent."Positive Adjmt. Qty. (Base)" = 0) AND
               (FromBinContent."Put-away Quantity (Base)" = 0) AND
               (NOT FromBinContent.Fixed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:203` — `FromBinContent.DELETE;`
- **record_calculation** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) ELSE → IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:206` — `FromBinContent.CALCFIELDS(Quantity);`
- **record_validation** — IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) ELSE → IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" < 0) THEN → IF (FromBinContent.Quantity + Quantity = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:210-215` — `FromBinContent.FIELDERROR(
                "Quantity (Base)",
                STRSUBSTNO(
                  Text000,
                  FromBinContent."Quantity (Base)",
                  -(FromBinContent."Quantity (Base)" + "Qty. (Base)")));`

---

### Codeunit 7301.GetBin

- Depth: 0
- Call path: Codeunit 7301.GetBin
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
  - Evidence: `Codeunit7301.txt:424` — `Bin.GET(LocationCode,BinCode);`

---

### Codeunit 7301.GetItem

- Depth: 0
- Call path: Codeunit 7301.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:444` — `Item.GET(ItemNo);`

---

### Codeunit 7301.GetItemDescription

- Depth: 0
- Call path: Codeunit 7301.GetItemDescription
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (Item.Description = Description2) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:437` — `EXIT('');`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:438` — `EXIT(Description2);`

---

### Codeunit 7301.GetLocation

- Depth: 0
- Call path: Codeunit 7301.GetLocation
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
  - Evidence: `Codeunit7301.txt:430` — `Location.GET(LocationCode);`

---

### Codeunit 7301.GetWhseRegister

- Depth: 0
- Call path: Codeunit 7301.GetWhseRegister
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7301.InitWhseEntry

- Depth: 0
- Call path: Codeunit 7301.InitWhseEntry
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 1 |

---

### Codeunit 7301.InsertToBinContent

- Depth: 0
- Call path: Codeunit 7301.InsertToBinContent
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
  - Evidence: `Codeunit7301.txt:340` — `Rec_Item.GET(BinContent."Item No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:345` — `BinContent.INSERT;`

---

### Codeunit 7301.InsertWhseEntry

- Depth: 0
- Call path: Codeunit 7301.InsertWhseEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | MODIFY | 3 |
| Table 6502 | READ | 1 |
| Table 7312 | READ | 4 |
| Table 7354 | WRITE | 3 |

**Source-level effects by branch**

- **error** — IF (ItemTrackingCode.GET(Item."Item Tracking Code")) THEN → IF (("Serial No." <> '') AND
             ("Bin Code" <> Location."Adjustment Bin Code") AND
             (Quantity > 0) AND
             ItemTrackingCode."SN Specific Tracking") THEN → IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:265` — `ERROR(Text001,"Serial No.");`
- **record_write** — IF (Quantity > 0) THEN → IF (Bin.Empty) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:281` — `Bin.MODIFY;`
- **record_filter** — IF (Quantity > 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:284` — `WhseEntry2.SETCURRENTKEY("Bin Code","Location Code");`
- **record_filter** — IF (Quantity > 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:285` — `WhseEntry2.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — IF (Quantity > 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:286` — `WhseEntry2.SETRANGE("Location Code","Location Code");`
- **record_calculation** — IF (Quantity > 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:287` — `WhseEntry2.CALCSUMS("Qty. (Base)");`
- **record_write** — IF (Quantity > 0) ELSE → IF (WhseEntry2."Qty. (Base)" = 0) THEN → IF (NOT Bin.Empty) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:291` — `Bin.MODIFY;`
- **record_write** — IF (Quantity > 0) ELSE → IF (WhseEntry2."Qty. (Base)" = 0) ELSE → IF (Bin.Empty) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:296` — `Bin.MODIFY;`

---

### Codeunit 7301.InsertWhseReg

- Depth: 0
- Call path: Codeunit 7301.InsertWhseReg
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7313 | INSERT | 1 |
| Table 7313 | MODIFY | 1 |
| Table 7313 | READ | 1 |
| Table 7313 | WRITE | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:407` — `WhseReg.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:415` — `WhseReg.MODIFY;`

---

### Codeunit 7301.RegisterRoundResidual

- Depth: 0
- Call path: Codeunit 7301.RegisterRoundResidual
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7301.SetWhseRegister

- Depth: 0
- Call path: Codeunit 7301.SetWhseRegister
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7301.UpdateDefaultBinContent

- Depth: 0
- Call path: Codeunit 7301.UpdateDefaultBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | MODIFY | 2 |
| Table 7302 | READ | 11 |
| Table 7302 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:354` — `BinContent.SETCURRENTKEY(Default);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:355` — `BinContent.SETRANGE(Default,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:356` — `BinContent.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:357` — `BinContent.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:358` — `BinContent.SETRANGE("Variant Code",VariantCode);`
- **record_write** — IF (BinContent.FINDFIRST) THEN → IF (BinContent."Bin Code" <> BinCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:362` — `BinContent.MODIFY;`
- **record_filter** — IF (BinContent."Bin Code" <> BinCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:366` — `BinContent2.SETRANGE("Location Code",LocationCode);`
- **record_filter** — IF (BinContent."Bin Code" <> BinCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:367` — `BinContent2.SETRANGE("Item No.",ItemNo);`
- **record_filter** — IF (BinContent."Bin Code" <> BinCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:368` — `BinContent2.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (BinContent."Bin Code" <> BinCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:369` — `BinContent2.SETRANGE("Bin Code",BinCode);`
- **record_lookup** — IF (BinContent."Bin Code" <> BinCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:370` — `BinContent2.FINDFIRST;`
- **record_write** — IF (BinContent."Bin Code" <> BinCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7301.txt:372` — `BinContent2.MODIFY;`

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 1
- Call path: Codeunit 7301.DeleteFromBinContent → Codeunit 6500.CheckWhseItemTrkgSetup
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

### Codeunit 6500.GetWhseExpirationDate

- Depth: 1
- Call path: Codeunit 7301.InsertWhseEntry → Codeunit 6500.GetWhseExpirationDate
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

### Codeunit 7302.CheckDefaultBin

- Depth: 1
- Call path: Codeunit 7301.InsertToBinContent → Codeunit 7302.CheckDefaultBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:849` — `BinContent.SETCURRENTKEY(Default);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:850` — `BinContent.SETRANGE(Default,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:851` — `BinContent.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:852` — `BinContent.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:853` — `BinContent.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:854` — `BinContent.SETFILTER("Bin Code",'<>%1',BinCode);`
- **exit** — IF (BinContent.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:856` — `EXIT(TRUE);`

---

### Codeunit 7302.GetBaseUOM

- Depth: 1
- Call path: Codeunit 7301.InitWhseEntry → Codeunit 7302.GetBaseUOM
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1055` — `EXIT(Item."Base Unit of Measure");`

---

### Codeunit 7302.SerialNoOnInventory

- Depth: 1
- Call path: Codeunit 7301.InsertWhseEntry → Codeunit 7302.SerialNoOnInventory
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1444` — `EXIT("Qty. (Base)" > 0);`

---

### Codeunit 7317.IsOpenShopFloorBin

- Depth: 1
- Call path: Codeunit 7301.InsertToBinContent → Codeunit 7317.IsOpenShopFloorBin
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 99000754 | READ | 3 |
| Table 99000758 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:173` — `Location.GET(LocationCode);`
- **exit** — IF (BinCode = Location."Open Shop Floor Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:175` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:177` — `WorkCenter.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:178` — `WorkCenter.SETRANGE("Open Shop Floor Bin Code",BinCode);`
- **exit** — IF (WorkCenter.COUNT > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:180` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:182` — `MachineCenter.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:183` — `MachineCenter.SETRANGE("Open Shop Floor Bin Code",BinCode);`
- **exit** — IF (MachineCenter.COUNT > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:185` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7317.txt:187` — `EXIT(FALSE);`

---

### Codeunit 6500.ExistingExpirationDate

- Depth: 2
- Call path: Codeunit 7301.InsertWhseEntry → Codeunit 6500.GetWhseExpirationDate → Codeunit 6500.ExistingExpirationDate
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

### Codeunit 6500.WhseExistingExpirationDate

- Depth: 2
- Call path: Codeunit 7301.InsertWhseEntry → Codeunit 6500.GetWhseExpirationDate → Codeunit 6500.WhseExistingExpirationDate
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

### Codeunit 7302.GetItem

- Depth: 2
- Call path: Codeunit 7301.InitWhseEntry → Codeunit 7302.GetBaseUOM → Codeunit 7302.GetItem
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
  - Evidence: `Codeunit7302.txt:1061` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1063` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1065` — `ItemTrackingCode.GET(Item."Item Tracking Code")`

---

### Codeunit 7302.GetLocation

- Depth: 2
- Call path: Codeunit 7301.InsertWhseEntry → Codeunit 7302.SerialNoOnInventory → Codeunit 7302.GetLocation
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
  - Evidence: `Codeunit7302.txt:1028` — `Location.GET(LocationCode);`

---

### Codeunit 6500.GetLotSNDataSet

- Depth: 3
- Call path: Codeunit 7301.InsertWhseEntry → Codeunit 6500.GetWhseExpirationDate → Codeunit 6500.ExistingExpirationDate → Codeunit 6500.GetLotSNDataSet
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

### Codeunit 6520.SpecificTracking

- Depth: 3
- Call path: Codeunit 7301.InsertWhseEntry → Codeunit 6500.GetWhseExpirationDate → Codeunit 6500.ExistingExpirationDate → Codeunit 6520.SpecificTracking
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

### Codeunit 6520.GetItemTrackingCode

- Depth: 4
- Call path: Codeunit 7301.InsertWhseEntry → Codeunit 6500.GetWhseExpirationDate → Codeunit 6500.ExistingExpirationDate → Codeunit 6520.SpecificTracking → Codeunit 6520.GetItemTrackingCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6502 | READ | 1 |

---

### Codeunit 6520.GetItem

- Depth: 5
- Call path: Codeunit 7301.InsertWhseEntry → Codeunit 6500.GetWhseExpirationDate → Codeunit 6500.ExistingExpirationDate → Codeunit 6520.SpecificTracking → Codeunit 6520.GetItemTrackingCode → Codeunit 6520.GetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

---

## 4. Condition-to-data lineage

### Codeunit 7301.Code

IF condition: WhseEntryNo = 0
- Source: Codeunit7301.txt:45
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalWhseEntry.FINDLAST
- Source: Codeunit7301.txt:47
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseEntryNo = 0) = True
    - Unresolved incoming values: GlobalWhseEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Bin Code" <> ''
- Source: Codeunit7301.txt:51
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseEntryNo = 0) = True -> IF (GlobalWhseEntry.FINDLAST) = True
  - Incoming path 2: IF (WhseEntryNo = 0) = True -> IF (GlobalWhseEntry.FINDLAST) = False
  - Incoming path 3: IF (WhseEntryNo = 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "To Bin Code" <> ''
- Source: Codeunit7301.txt:53
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseEntryNo = 0) = True -> IF (GlobalWhseEntry.FINDLAST) = True -> IF ("From Bin Code" <> '') = True
  - Incoming path 2: IF (WhseEntryNo = 0) = True -> IF (GlobalWhseEntry.FINDLAST) = False -> IF ("From Bin Code" <> '') = True
  - Incoming path 3: IF (WhseEntryNo = 0) = False -> IF ("From Bin Code" <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.DeleteDefaultBinContent

IF condition: BinContent.FINDFIRST
- Source: Codeunit7301.txt:385
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.DeleteFromBinContent

IF condition: WhseLNRequired
- Source: Codeunit7301.txt:171
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseLNRequired := FALSE (source line 170)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: Codeunit7301.txt:173
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseLNRequired) = True
    - WhseSNRequired := FALSE (source line 170)
  - Incoming path 2: IF (WhseLNRequired) = False
    - WhseSNRequired := FALSE (source line 170)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0
- Source: Codeunit7301.txt:177
- Table field references:
  - FromBinContent.Quantity (Base) Qty. (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: FromBinContent."Quantity (Base)"
  - Incoming path 2: IF (WhseLNRequired) = False -> IF (WhseSNRequired) = True
    - Unresolved incoming values: FromBinContent."Quantity (Base)"
  - Incoming path 3: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = False
    - Unresolved incoming values: FromBinContent."Quantity (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLNRequired
- Source: Codeunit7301.txt:185
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True
    - WhseLNRequired := FALSE (source line 170)
  - Incoming path 2: IF (WhseLNRequired) = False -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True
    - WhseLNRequired := FALSE (source line 170)
  - Incoming path 3: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = False -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True
    - WhseLNRequired := FALSE (source line 170)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: Codeunit7301.txt:187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True
    - WhseSNRequired := FALSE (source line 170)
  - Incoming path 2: IF (WhseLNRequired) = False -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True
    - WhseSNRequired := FALSE (source line 170)
  - Incoming path 3: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = False -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True
    - WhseSNRequired := FALSE (source line 170)
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseEntry2."Qty. (Base)" + "Qty. (Base)" <> 0
- Source: Codeunit7301.txt:192
- Table field references:
  - WhseEntry2.Qty. (Base) Qty. (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseEntry2."Qty. (Base)"
  - Incoming path 2: IF (WhseLNRequired) = False -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseEntry2."Qty. (Base)"
  - Incoming path 3: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = False -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseEntry2."Qty. (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0
- Source: Codeunit7301.txt:198
- Table field references:
  - FromBinContent.Quantity (Base) Qty. (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseEntry2."Qty. (Base)" + "Qty. (Base)" <> 0) = True
    - Unresolved incoming values: FromBinContent."Quantity (Base)"
  - Incoming path 2: IF (WhseLNRequired) = False -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseEntry2."Qty. (Base)" + "Qty. (Base)" <> 0) = True
    - Unresolved incoming values: FromBinContent."Quantity (Base)"
  - Incoming path 3: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = False -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseEntry2."Qty. (Base)" + "Qty. (Base)" <> 0) = True
    - Unresolved incoming values: FromBinContent."Quantity (Base)"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromBinContent."Positive Adjmt. Qty. (Base)" = 0) AND                (FromBinContent."Put-away Quantity (Base)" = 0) AND                (NOT FromBinContent.Fixed)
- Source: Codeunit7301.txt:199
- Table field references:
  - FromBinContent.Positive Adjmt. Qty. (Base) Put-away Quantity (Base): unresolved (field_not_found)
  - FromBinContent -> Table 7302 (Bin Content).Fixed [Field 37, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseEntry2."Qty. (Base)" + "Qty. (Base)" <> 0) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True
    - Unresolved incoming values: FromBinContent."Positive Adjmt. Qty. (Base)", FromBinContent."Put-away Quantity (Base)", FromBinContent.Fixed
  - Incoming path 2: IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseEntry2."Qty. (Base)" + "Qty. (Base)" <> 0) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True
    - Unresolved incoming values: FromBinContent."Positive Adjmt. Qty. (Base)", FromBinContent."Put-away Quantity (Base)", FromBinContent.Fixed
  - Incoming path 3: IF (WhseSNRequired) = False -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True -> IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseEntry2."Qty. (Base)" + "Qty. (Base)" <> 0) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = True
    - Unresolved incoming values: FromBinContent."Positive Adjmt. Qty. (Base)", FromBinContent."Put-away Quantity (Base)", FromBinContent.Fixed
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromBinContent."Quantity (Base)" + "Qty. (Base)" < 0
- Source: Codeunit7301.txt:205
- Table field references:
  - FromBinContent.Quantity (Base) Qty. (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = False
    - Unresolved incoming values: FromBinContent."Quantity (Base)"
  - Incoming path 2: IF (WhseLNRequired) = False -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = False
    - Unresolved incoming values: FromBinContent."Quantity (Base)"
  - Incoming path 3: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = False -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = False
    - Unresolved incoming values: FromBinContent."Quantity (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromBinContent.Quantity + Quantity = 0
- Source: Codeunit7301.txt:207
- Table field references:
  - FromBinContent -> Table 7302 (Bin Content).Quantity [Field 26, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = False -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" < 0) = True
    - Unresolved incoming values: FromBinContent.Quantity, Quantity
  - Incoming path 2: IF (WhseLNRequired) = False -> IF (WhseSNRequired) = True -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = False -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" < 0) = True
    - Unresolved incoming values: FromBinContent.Quantity, Quantity
  - Incoming path 3: IF (WhseLNRequired) = True -> IF (WhseSNRequired) = False -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" = 0) = False -> IF (FromBinContent."Quantity (Base)" + "Qty. (Base)" < 0) = True
    - Unresolved incoming values: FromBinContent.Quantity, Quantity
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.GetBin

IF condition: (Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)
- Source: Codeunit7301.txt:421
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit7301.txt:443
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.GetItemDescription

IF condition: Item.Description = Description2
- Source: Codeunit7301.txt:436
- Table field references:
  - Item -> Table 27 (Item).Description [Field 3, Text50]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item.Description, Description2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.GetLocation

IF condition: Location.Code <> LocationCode
- Source: Codeunit7301.txt:429
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.InitWhseEntry

IF condition: "Entry Type" <> "Entry Type"::Movement
- Source: Codeunit7301.txt:78
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sign >= 0
- Source: Codeunit7301.txt:79
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" <> "Entry Type"::Movement) = True
    - Unresolved incoming values: Sign
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7301.txt:99
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" <> "Entry Type"::Movement) = True -> IF (Sign >= 0) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Entry Type" <> "Entry Type"::Movement) = True -> IF (Sign >= 0) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF ("Entry Type" <> "Entry Type"::Movement) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OnMovement AND ("Entry Type" = "Entry Type"::Movement)
- Source: Codeunit7301.txt:127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" <> "Entry Type"::Movement) = True -> IF (Sign >= 0) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: OnMovement
  - Incoming path 2: IF ("Entry Type" <> "Entry Type"::Movement) = True -> IF (Sign >= 0) = False -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: OnMovement
  - Incoming path 3: IF ("Entry Type" <> "Entry Type"::Movement) = False -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: OnMovement
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "New Serial No." <> ''
- Source: Codeunit7301.txt:128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" <> "Entry Type"::Movement) = True -> IF (Sign >= 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True
  - Incoming path 2: IF ("Entry Type" <> "Entry Type"::Movement) = True -> IF (Sign >= 0) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True
  - Incoming path 3: IF ("Entry Type" <> "Entry Type"::Movement) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "New Lot No." <> ''
- Source: Codeunit7301.txt:130
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" <> "Entry Type"::Movement) = True -> IF (Sign >= 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True
  - Incoming path 2: IF ("Entry Type" <> "Entry Type"::Movement) = True -> IF (Sign >= 0) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True
  - Incoming path 3: IF ("Entry Type" <> "Entry Type"::Movement) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::Movement)
- Source: Codeunit7301.txt:132
- Table field references:
  - WhseEntry -> Table 7312 (Warehouse Entry).Entry Type [Field 55, Option]
- Option member: Entry Type::Movement - unverified; allowed values: Negative Adjmt., Positive Adjmt., Movemen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" <> "Entry Type"::Movement) = True -> IF (Sign >= 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True
    - Unresolved incoming values: WhseEntry."Entry Type"
  - Incoming path 2: IF ("Entry Type" <> "Entry Type"::Movement) = True -> IF (Sign >= 0) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True
    - Unresolved incoming values: WhseEntry."Entry Type"
  - Incoming path 3: IF ("Entry Type" <> "Entry Type"::Movement) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True
    - Unresolved incoming values: WhseEntry."Entry Type"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Sign > 0
- Source: Codeunit7301.txt:142
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Sign >= 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True
    - Unresolved incoming values: Sign
  - Incoming path 2: IF (Sign >= 0) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True
    - Unresolved incoming values: Sign
  - Incoming path 3: IF ("Entry Type" <> "Entry Type"::Movement) = False -> IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True
    - Unresolved incoming values: Sign
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinCode <> Location."Adjustment Bin Code"
- Source: Codeunit7301.txt:143
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = True
    - Unresolved incoming values: BinCode, Location."Adjustment Bin Code"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = True
    - Unresolved incoming values: BinCode, Location."Adjustment Bin Code"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = True
    - Unresolved incoming values: BinCode, Location."Adjustment Bin Code"
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ToBinContent.GET(                  "Location Code",BinCode,"Item No.","Variant Code","Unit of Measure Code")
- Source: Codeunit7301.txt:144
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = True -> IF (BinCode <> Location."Adjustment Bin Code") = True
    - Unresolved incoming values: BinCode
  - Incoming path 2: IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = True -> IF (BinCode <> Location."Adjustment Bin Code") = True
    - Unresolved incoming values: BinCode
  - Incoming path 3: IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = True -> IF (BinCode <> Location."Adjustment Bin Code") = True
    - Unresolved incoming values: BinCode
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Default Bin Selection" = Location."Default Bin Selection"::"Last-Used Bin"
- Source: Codeunit7301.txt:149
- Table field references:
  - Location -> Table 14 (Location).Default Bin Selection [Field 5734, Option]
- Option member: Default Bin Selection::Last-Used Bin - unverified; allowed values: [, Fixed Bin, Last-Used Bin]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = True -> IF (BinCode <> Location."Adjustment Bin Code") = True -> IF (NOT ToBinContent.GET(                  "Location Code",BinCode,"Item No.","Variant Code","Unit of M…) = False
    - Unresolved incoming values: Location."Default Bin Selection"
  - Incoming path 2: IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = True -> IF (BinCode <> Location."Adjustment Bin Code") = True -> IF (NOT ToBinContent.GET(                  "Location Code",BinCode,"Item No.","Variant Code","Unit of M…) = False
    - Unresolved incoming values: Location."Default Bin Selection"
  - Incoming path 3: IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = True -> IF (BinCode <> Location."Adjustment Bin Code") = True -> IF (NOT ToBinContent.GET(                  "Location Code",BinCode,"Item No.","Variant Code","Unit of M…) = False
    - Unresolved incoming values: Location."Default Bin Selection"
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinCode <> Location."Adjustment Bin Code"
- Source: Codeunit7301.txt:153
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = False
    - Unresolved incoming values: BinCode, Location."Adjustment Bin Code"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = False
    - Unresolved incoming values: BinCode, Location."Adjustment Bin Code"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OnMovement AND ("Entry Type" = "Entry Type"::Movement)) = True -> IF ("New Serial No." <> '') = True -> IF ("New Lot No." <> '') = True -> IF (("New Expiration Date" <> "Expiration Date") AND (WhseEntry."Entry Type" = WhseEntry."Entry Type"::…) = True -> IF (Sign > 0) = False
    - Unresolved incoming values: BinCode, Location."Adjustment Bin Code"
  - 51 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.InsertToBinContent

IF condition: WhseIntegrationMgt.IsOpenShopFloorBin("Location Code","Bin Code")
- Source: Codeunit7301.txt:324
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Directed Put-away and Pick"
- Source: Codeunit7301.txt:329
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseIntegrationMgt.IsOpenShopFloorBin("Location Code","Bin Code")) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (WhseIntegrationMgt.IsOpenShopFloorBin("Location Code","Bin Code")) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WMSMgt.CheckDefaultBin("Item No.","Variant Code","Location Code","Bin Code")
- Source: Codeunit7301.txt:330
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseIntegrationMgt.IsOpenShopFloorBin("Location Code","Bin Code")) = True -> IF (NOT Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (WhseIntegrationMgt.IsOpenShopFloorBin("Location Code","Bin Code")) = False -> IF (NOT Location."Directed Put-away and Pick") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Default Bin Selection" = Location."Default Bin Selection"::"Last-Used Bin"
- Source: Codeunit7301.txt:331
- Table field references:
  - Location -> Table 14 (Location).Default Bin Selection [Field 5734, Option]
- Option member: Default Bin Selection::Last-Used Bin - unverified; allowed values: [, Fixed Bin, Last-Used Bin]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseIntegrationMgt.IsOpenShopFloorBin("Location Code","Bin Code")) = True -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (WMSMgt.CheckDefaultBin("Item No.","Variant Code","Location Code","Bin Code")) = True
    - Unresolved incoming values: Location."Default Bin Selection"
  - Incoming path 2: IF (WhseIntegrationMgt.IsOpenShopFloorBin("Location Code","Bin Code")) = False -> IF (NOT Location."Directed Put-away and Pick") = True -> IF (WMSMgt.CheckDefaultBin("Item No.","Variant Code","Location Code","Bin Code")) = True
    - Unresolved incoming values: Location."Default Bin Selection"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.InsertWhseEntry

IF condition: ItemTrackingCode.GET(Item."Item Tracking Code")
- Source: Codeunit7301.txt:258
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND              (Quantity > 0) AND              ItemTrackingCode."SN Specific Tracking"
- Source: Codeunit7301.txt:259
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True
    - Unresolved incoming values: Location."Adjustment Bin Code", Quantity, ItemTrackingCode."SN Specific Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")
- Source: Codeunit7301.txt:264
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt.")            AND (ItemTrackingCode."Lot Warehouse Tracking" OR ItemTrackingCode."SN Warehouse Tracking")
- Source: Codeunit7301.txt:267
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Man. Expir. Date Entry Reqd. [Field 6, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Warehouse Tracking [Field 45, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Warehouse Tracking [Field 15, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = True
    - Unresolved incoming values: ItemTrackingCode."Man. Expir. Date Entry Reqd.", ItemTrackingCode."SN Warehouse Tracking"
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = False
    - Unresolved incoming values: ItemTrackingCode."Man. Expir. Date Entry Reqd.", ItemTrackingCode."SN Warehouse Tracking"
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = False
    - Unresolved incoming values: ItemTrackingCode."Man. Expir. Date Entry Reqd.", ItemTrackingCode."SN Warehouse Tracking"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)
- Source: Codeunit7301.txt:272
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True
    - ExistingExpDate := ExistingExpirationDate(ItemNo,VariantCode,LotNo,SerialNo,FALSE,EntriesExist) (source line 271)
      - Upstream ItemNo has no tracked assignment on this path
      - Upstream VariantCode has no tracked assignment on this path
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True
    - ExistingExpDate := ExistingExpirationDate(ItemNo,VariantCode,LotNo,SerialNo,FALSE,EntriesExist) (source line 271)
      - Upstream ItemNo has no tracked assignment on this path
      - Upstream VariantCode has no tracked assignment on this path
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True
    - ExistingExpDate := ExistingExpirationDate(ItemNo,VariantCode,LotNo,SerialNo,FALSE,EntriesExist) (source line 271)
      - Upstream ItemNo has no tracked assignment on this path
      - Upstream VariantCode has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity > 0
- Source: Codeunit7301.txt:278
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True
    - Unresolved incoming values: Quantity
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Bin.Empty
- Source: Codeunit7301.txt:279
- Table field references:
  - Bin -> Table 7354 (Bin).Empty [Field 30, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = True
    - Unresolved incoming values: Bin.Empty
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = True
    - Unresolved incoming values: Bin.Empty
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = True
    - Unresolved incoming values: Bin.Empty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseEntry2."Qty. (Base)" = 0
- Source: Codeunit7301.txt:288
- Table field references:
  - WhseEntry2 -> Table 7312 (Warehouse Entry).Qty. (Base) [Field 11, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = False
    - Unresolved incoming values: WhseEntry2."Qty. (Base)"
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = False
    - Unresolved incoming values: WhseEntry2."Qty. (Base)"
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = False
    - Unresolved incoming values: WhseEntry2."Qty. (Base)"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Bin.Empty
- Source: Codeunit7301.txt:289
- Table field references:
  - Bin -> Table 7354 (Bin).Empty [Field 30, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = False -> IF (WhseEntry2."Qty. (Base)" = 0) = True
    - Unresolved incoming values: Bin.Empty
  - Incoming path 2: IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = False -> IF (WhseEntry2."Qty. (Base)" = 0) = True
    - Unresolved incoming values: Bin.Empty
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = False -> IF (WhseEntry2."Qty. (Base)" = 0) = True
    - Unresolved incoming values: Bin.Empty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Bin.Empty
- Source: Codeunit7301.txt:294
- Table field references:
  - Bin -> Table 7354 (Bin).Empty [Field 30, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = True -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = False -> IF (WhseEntry2."Qty. (Base)" = 0) = False
    - Unresolved incoming values: Bin.Empty
  - Incoming path 2: IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = True -> IF (WMSMgt.SerialNoOnInventory("Location Code","Item No.","Variant Code","Serial No.")) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = False -> IF (WhseEntry2."Qty. (Base)" = 0) = False
    - Unresolved incoming values: Bin.Empty
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("Bin Code" <> Location."Adjustment Bin Code") AND           …) = False -> IF (ItemTrackingCode."Man. Expir. Date Entry Reqd." AND ("Entry Type" = "Entry Type"::"Positive Adjmt."…) = True -> IF ((ExistingExpDate <> 0D) AND ("Expiration Date" <> ExistingExpDate)) = True -> IF (Quantity > 0) = False -> IF (WhseEntry2."Qty. (Base)" = 0) = False
    - Unresolved incoming values: Bin.Empty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.InsertWhseReg

IF condition: WhseReg.FIND('+')
- Source: Codeunit7301.txt:396
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((WhseEntryNo < WhseReg."From Entry No.") AND (WhseEntryNo <> 0)) OR              ((WhseReg."From Entry No." = 0) AND (WhseEntryNo > 0))
- Source: Codeunit7301.txt:409
- Table field references:
  - WhseReg -> Table 7313 (Warehouse Register).From Entry No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseReg.FIND('+')) = True
    - WhseReg."From Entry No." := WhseEntryNo (source line 401)
      - Upstream WhseEntryNo has no tracked assignment on this path
    - Unresolved incoming values: WhseEntryNo
  - Incoming path 2: IF (WhseReg.FIND('+')) = False
    - WhseReg."From Entry No." := WhseEntryNo (source line 401)
      - Upstream WhseEntryNo has no tracked assignment on this path
    - Unresolved incoming values: WhseEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseEntryNo > WhseReg."To Entry No."
- Source: Codeunit7301.txt:413
- Table field references:
  - WhseReg -> Table 7313 (Warehouse Register).To Entry No. [Field 3, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseReg.FIND('+')) = True -> IF (((WhseEntryNo < WhseReg."From Entry No.") AND (WhseEntryNo <> 0)) OR              ((WhseReg."From E…) = True
    - WhseReg."To Entry No." := WhseEntryNo (source line 402)
      - Upstream WhseEntryNo has no tracked assignment on this path
    - Unresolved incoming values: WhseEntryNo
  - Incoming path 2: IF (WhseReg.FIND('+')) = False -> IF (((WhseEntryNo < WhseReg."From Entry No.") AND (WhseEntryNo <> 0)) OR              ((WhseReg."From E…) = True
    - WhseReg."To Entry No." := WhseEntryNo (source line 402)
      - Upstream WhseEntryNo has no tracked assignment on this path
    - Unresolved incoming values: WhseEntryNo
  - Incoming path 3: IF (WhseReg.FIND('+')) = True -> IF (((WhseEntryNo < WhseReg."From Entry No.") AND (WhseEntryNo <> 0)) OR              ((WhseReg."From E…) = False
    - WhseReg."To Entry No." := WhseEntryNo (source line 402)
      - Upstream WhseEntryNo has no tracked assignment on this path
    - Unresolved incoming values: WhseEntryNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.RegisterRoundResidual

IF condition: WhseEntry2."Qty. (Base)" > ABS("Qty. (Base)")
- Source: Codeunit7301.txt:230
- Table field references:
  - WhseEntry2.Qty. (Base) Qty. (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseEntry2."Qty. (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7301.UpdateDefaultBinContent

IF condition: BinContent.FINDFIRST
- Source: Codeunit7301.txt:359
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent."Bin Code" <> BinCode
- Source: Codeunit7301.txt:360
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Bin Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (BinContent.FINDFIRST) = True
    - Unresolved incoming values: BinContent."Bin Code", BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent."Bin Code" <> BinCode
- Source: Codeunit7301.txt:365
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Bin Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BinContent.FINDFIRST) = True -> IF (BinContent."Bin Code" <> BinCode) = True
    - Unresolved incoming values: BinContent."Bin Code", BinCode
  - Incoming path 2: IF (BinContent.FINDFIRST) = True -> IF (BinContent."Bin Code" <> BinCode) = False
    - Unresolved incoming values: BinContent."Bin Code", BinCode
  - Incoming path 3: IF (BinContent.FINDFIRST) = False
    - Unresolved incoming values: BinContent."Bin Code", BinCode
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

### Codeunit 7302.CheckDefaultBin

IF condition: BinContent.FINDFIRST
- Source: Codeunit7302.txt:855
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7317.IsOpenShopFloorBin

IF condition: BinCode = Location."Open Shop Floor Bin Code"
- Source: Codeunit7317.txt:174
- Table field references:
  - Location -> Table 14 (Location).Open Shop Floor Bin Code [Field 7313, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinCode, Location."Open Shop Floor Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WorkCenter.COUNT > 0
- Source: Codeunit7317.txt:179
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BinCode = Location."Open Shop Floor Bin Code") = True
    - Unresolved incoming values: WorkCenter.COUNT
  - Incoming path 2: IF (BinCode = Location."Open Shop Floor Bin Code") = False
    - Unresolved incoming values: WorkCenter.COUNT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MachineCenter.COUNT > 0
- Source: Codeunit7317.txt:184
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BinCode = Location."Open Shop Floor Bin Code") = True -> IF (WorkCenter.COUNT > 0) = True
    - Unresolved incoming values: MachineCenter.COUNT
  - Incoming path 2: IF (BinCode = Location."Open Shop Floor Bin Code") = False -> IF (WorkCenter.COUNT > 0) = True
    - Unresolved incoming values: MachineCenter.COUNT
  - Incoming path 3: IF (BinCode = Location."Open Shop Floor Bin Code") = True -> IF (WorkCenter.COUNT > 0) = False
    - Unresolved incoming values: MachineCenter.COUNT
  - 1 additional incoming paths omitted.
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

### Codeunit 7302.GetItem

IF condition: ItemNo = Item."No."
- Source: Codeunit7302.txt:1060
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit7302.txt:1064
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo = Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (ItemNo = Item."No.") = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetLocation

IF condition: LocationCode = ''
- Source: Codeunit7302.txt:1024
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Codeunit7302.txt:1027
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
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

### Codeunit 6520.SpecificTracking

IF condition: ((SerialNo <> '') AND ItemTrackingCode."SN Specific Tracking") OR          ((LotNo <> '') AND ItemTrackingCode."Lot Specific Tracking")
- Source: Codeunit6520.txt:812
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SerialNo, ItemTrackingCode."SN Specific Tracking", LotNo, ItemTrackingCode."Lot Specific Tracking"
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

### Codeunit 6520.GetItem

IF condition: ItemNo <> Item."No."
- Source: Codeunit6520.txt:782
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.GET(ItemNo)
- Source: Codeunit6520.txt:783
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> Item."No.") = True
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 6520 — Item Tracing Buffer | DELETE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 7302 — Bin Content | DELETE | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 2 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6520 — Item Tracing Buffer | DELETEALL | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 6 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6520 — Item Tracing Buffer | INSERT | 3 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 5 | 0 |
| Table 7302 — Bin Content | INSERT | 1 | 0 |
| Table 7313 — Warehouse Register | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | MODIFY | 5 | 0 |
| Table 37 — Sales Line | MODIFY | 3 | 1 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 7302 — Bin Content | MODIFY | 3 | 0 |
| Table 7313 — Warehouse Register | MODIFY | 1 | 0 |
| Table 7354 — Bin | MODIFY | 3 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
| Table 110 — Sales Shipment Header | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 112 — Sales Invoice Header | READ | 1 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 2 | 0 |
| Table 122 — Purch. Inv. Header | READ | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 1 | 0 |
| Table 14 — Location | READ | 6 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 2 | 0 |
| Table 23 — Vendor | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 17 | 1 |
| Table 32 — Item Ledger Entry | READ | 94 | 0 |
| Table 336 — Tracking Specification | READ | 35 | 0 |
| Table 337 — Reservation Entry | READ | 134 | 1 |
| Table 339 — Item Application Entry | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 6 | 1 |
| Table 37 — Sales Line | READ | 11 | 0 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 8 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5405 — Production Order | READ | 5 | 0 |
| Table 5406 — Prod. Order Line | READ | 3 | 0 |
| Table 5407 — Prod. Order Component | READ | 5 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 4 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 2 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 2 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 21 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 4 | 0 |
| Table 5902 — Service Line | READ | 5 | 0 |
| Table 5990 — Service Shipment Header | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5992 — Service Invoice Header | READ | 1 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 8 | 1 |
| Table 6504 — Serial No. Information | READ | 2 | 0 |
| Table 6505 — Lot No. Information | READ | 2 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6520 — Item Tracing Buffer | READ | 17 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 0 |
| Table 6660 — Return Receipt Header | READ | 2 | 0 |
| Table 7301 — Warehouse Employee | READ | 8 | 0 |
| Table 7302 — Bin Content | READ | 67 | 0 |
| Table 7303 — Bin Type | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 1 | 0 |
| Table 7312 — Warehouse Entry | READ | 14 | 0 |
| Table 7313 — Warehouse Register | READ | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 5 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 13 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 2 | 0 |
| Table 7354 — Bin | READ | 15 | 0 |
| Table 900 — Assembly Header | READ | 2 | 0 |
| Table 901 — Assembly Line | READ | 6 | 0 |
| Table 910 — Posted Assembly Header | READ | 1 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 99000754 — Work Center | READ | 7 | 0 |
| Table 99000758 — Machine Center | READ | 4 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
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
| Table 14 — Location | REF | 2 | 0 |
| Table 210 — Job Journal Line | REF | 2 | 0 |
| Table 32 — Item Ledger Entry | REF | 3 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 15 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 9 | 0 |
| Table 5405 — Production Order | REF | 3 | 0 |
| Table 5406 — Prod. Order Line | REF | 9 | 0 |
| Table 5407 — Prod. Order Component | REF | 23 | 0 |
| Table 5741 — Transfer Line | REF | 13 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 5 | 0 |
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
| Table 7316 — Warehouse Receipt Header | REF | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | REF | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7320 — Warehouse Shipment Header | REF | 1 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 6 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 7 | 0 |
| Table 900 — Assembly Header | REF | 5 | 0 |
| Table 901 — Assembly Line | REF | 10 | 0 |
| Table 910 — Posted Assembly Header | REF | 2 | 0 |
| Table 911 — Posted Assembly Line | REF | 3 | 0 |
| Table 99000754 — Work Center | REF | 3 | 0 |
| Table 99000758 — Machine Center | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | SOURCE | 1 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 13 | 0 |
| Table 37 — Sales Line | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 110 — Sales Shipment Header | VAR | 3 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 2 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 2 | 0 |
| Table 14 — Location | VAR | 15 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 3 | 0 |
| Table 23 — Vendor | VAR | 3 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 19 | 0 |
| Table 32 — Item Ledger Entry | VAR | 28 | 0 |
| Table 336 — Tracking Specification | VAR | 20 | 0 |
| Table 337 — Reservation Entry | VAR | 36 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 5 | 1 |
| Table 37 — Sales Line | VAR | 14 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 39 — Purchase Line | VAR | 5 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 4 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 2 | 0 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 4 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 3 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 3 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 9 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 4 | 0 |
| Table 5990 — Service Shipment Header | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 9 | 0 |
| Table 6504 — Serial No. Information | VAR | 3 | 0 |
| Table 6505 — Lot No. Information | VAR | 3 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6520 — Item Tracing Buffer | VAR | 34 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 3 | 0 |
| Table 7301 — Warehouse Employee | VAR | 4 | 0 |
| Table 7302 — Bin Content | VAR | 14 | 0 |
| Table 7303 — Bin Type | VAR | 3 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 11 | 0 |
| Table 7312 — Warehouse Entry | VAR | 12 | 0 |
| Table 7313 — Warehouse Register | VAR | 3 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 6 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 6 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 7 | 0 |
| Table 83 — Item Journal Line | VAR | 14 | 0 |
| Table 900 — Assembly Header | VAR | 2 | 0 |
| Table 901 — Assembly Line | VAR | 2 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 3 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 5 | 0 |
| Table 99000758 — Machine Center | VAR | 4 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 14 | 1 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6520 — Item Tracing Buffer | WRITE | 8 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7302 — Bin Content | WRITE | 5 | 0 |
| Table 7313 — Warehouse Register | WRITE | 2 | 0 |
| Table 7354 — Bin | WRITE | 3 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 6500.ExistingExpirationDate | MODIFIED_STANDARD | Codeunit 6520.SpecificTracking | STANDARD_UNCHANGED |
| Codeunit 7301.Code | MODIFIED_STANDARD | Codeunit 7301.InitWhseEntry | CHANGED |
| Codeunit 7301.InitWhseEntry | CHANGED | Codeunit 7301.Code | MODIFIED_STANDARD |
| Codeunit 7301.InitWhseEntry | CHANGED | Codeunit 7301.DeleteFromBinContent | MODIFIED_STANDARD |
| Codeunit 7301.InitWhseEntry | CHANGED | Codeunit 7301.GetBin | MODIFIED_STANDARD |
| Codeunit 7301.InitWhseEntry | CHANGED | Codeunit 7301.GetItemDescription | MODIFIED_STANDARD |
| Codeunit 7301.InitWhseEntry | CHANGED | Codeunit 7301.UpdateDefaultBinContent | MODIFIED_STANDARD |
| Codeunit 7301.InitWhseEntry | CHANGED | Codeunit 7302.GetBaseUOM | MODIFIED_STANDARD |
| Codeunit 7301.InsertToBinContent | CHANGED | Codeunit 7301.DeleteDefaultBinContent | MODIFIED_STANDARD |
| Codeunit 7301.InsertToBinContent | CHANGED | Codeunit 7301.GetBin | MODIFIED_STANDARD |
| Codeunit 7301.InsertToBinContent | CHANGED | Codeunit 7302.CheckDefaultBin | MODIFIED_STANDARD |
| Codeunit 7301.InsertToBinContent | CHANGED | Codeunit 7317.IsOpenShopFloorBin | STANDARD_UNCHANGED |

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

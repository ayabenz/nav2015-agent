# NAV Business Process: Report 50033

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50033`
- Maximum call depth: `5`
- Procedures discovered: `20`
- CALL edges: `22`
- Procedures with condition analysis: `20`
- Table metadata loaded: `86`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 20 |
| Call edges | 22 |
| Tables referenced | 85 |
| Unresolved call targets | 0 |
| Table usage DELETE | 3 |
| Table usage DELETEALL | 11 |
| Table usage INSERT | 19 |
| Table usage MODIFY | 14 |
| Table usage MODIFYALL | 1 |
| Table usage READ | 703 |
| Table usage REF | 140 |
| Table usage RELATION | 32 |
| Table usage SOURCE | 1 |
| Table usage VALIDATE | 20 |
| Table usage VAR | 302 |
| Table usage WRITE | 48 |
| Source effect error | 2 |
| Source effect exit | 20 |
| Source effect record_calculation | 2 |
| Source effect record_filter | 48 |
| Source effect record_lookup | 5 |
| Source effect record_validation | 3 |
| Source effect record_write | 3 |

## 3. Procedure call paths

### Report 50033.InitializeRequest

- Depth: 0
- Call path: Report 50033.InitializeRequest
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7308.InsertWhseWkshLine

- Depth: 1
- Call path: Report 50033 → Codeunit 7308.InsertWhseWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7326 | INSERT | 1 |
| Table 7326 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:196` — `TempWhseWkshLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:197` — `TempWhseWkshLine.SETFILTER(Quantity,'>0');`
- **record_write** — IF (TempWhseWkshLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:210` — `WhseWkshLine.INSERT;`
- **exit** — IF (TempWhseWkshLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:212` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:214` — `EXIT(FALSE);`

---

### Codeunit 7308.ReplenishBin

- Depth: 1
- Call path: Report 50033 → Codeunit 7308.ReplenishBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — IF (BinBlockedInbound("Location Code","Bin Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:39` — `Bin.FIELDERROR("Block Movement",STRSUBSTNO(Text000,Bin."Block Movement"));`
- **exit** — IF (NOT NeedToReplenish(0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:42` — `EXIT;`
- **exit** — IF (RemainQtyToReplenishBase <= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:46` — `EXIT;`

---

### Codeunit 7308.SetWhseWorksheet

- Depth: 1
- Call path: Report 50033 → Codeunit 7308.SetWhseWorksheet
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 7326 | READ | 4 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:258` — `TempWhseWkshLine.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:259` — `WhseWkshLine.SETRANGE("Worksheet Template Name",WhseWkshTemplateName2);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:260` — `WhseWkshLine.SETRANGE(Name,WhseWkshName2);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:261` — `WhseWkshLine.SETRANGE("Location Code",LocationCode2);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:270` — `Location.GET(LocationCode);`

---

### Codeunit 7308.BinBlockedInbound

- Depth: 2
- Call path: Report 50033 → Codeunit 7308.ReplenishBin → Codeunit 7308.BinBlockedInbound
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:222` — `EXIT(Blocked);`

---

### Codeunit 7308.FindReplenishmtBin

- Depth: 2
- Call path: Report 50033 → Codeunit 7308.ReplenishBin → Codeunit 7308.FindReplenishmtBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:59-60` — `WITH ToBinContent DO BEGIN
        FromBinContent.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:61-63` — `FromBinContent.SETCURRENTKEY(
          "Location Code","Item No.","Variant Code","Cross-Dock Bin",
          "Qty. per Unit of Measure","Bin Ranking");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:65` — `FromBinContent.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:66` — `FromBinContent.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:67` — `FromBinContent.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:68` — `FromBinContent.SETRANGE("Cross-Dock Bin",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:69` — `FromBinContent.SETRANGE("Qty. per Unit of Measure","Qty. per Unit of Measure");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:70` — `FromBinContent.SETFILTER("Bin Ranking",'<%1',"Bin Ranking");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:73-74` — `TempWhseWkshLine.SETCURRENTKEY(
            "Item No.","From Bin Code","Location Code","Variant Code","From Unit of Measure Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:75` — `TempWhseWkshLine.SETRANGE("Item No.",FromBinContent."Item No.");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:76` — `TempWhseWkshLine.SETRANGE("Location Code",FromBinContent."Location Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:77` — `TempWhseWkshLine.SETRANGE("Variant Code",FromBinContent."Variant Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:81` — `TempWhseWkshLine.SETRANGE("From Bin Code",FromBinContent."Bin Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:82` — `TempWhseWkshLine.SETRANGE("From Unit of Measure Code",FromBinContent."Unit of Measure Code");`
- **record_calculation** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:83` — `TempWhseWkshLine.CALCSUMS("Qty. (Base)");`

---

### Codeunit 7308.PickAccordingToFEFO

- Depth: 2
- Call path: Report 50033 → Codeunit 7308.InsertWhseWkshLine → Codeunit 7308.PickAccordingToFEFO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF (NOT Location."Pick According to FEFO") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:282` — `EXIT(FALSE);`
- **exit** — IF (NOT (SNRequired OR LNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:286` — `EXIT(FALSE);`
- **exit** — IF (ItemTrackingMgt.ExistingExpirationDate(ItemNo,VariantCode,'','',FALSE,EntriesExist) <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:289` — `EXIT(TRUE);`
- **exit** — IF (ItemTrackingMgt.WhseExistingExpirationDate(ItemNo,VariantCode,Location,'','',EntriesExist) <> 0D) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:292` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:294` — `EXIT(FALSE);`

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 3
- Call path: Report 50033 → Codeunit 7308.InsertWhseWkshLine → Codeunit 7308.PickAccordingToFEFO → Codeunit 6500.CheckWhseItemTrkgSetup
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

### Codeunit 6500.ExistingExpirationDate

- Depth: 3
- Call path: Report 50033 → Codeunit 7308.InsertWhseWkshLine → Codeunit 7308.PickAccordingToFEFO → Codeunit 6500.ExistingExpirationDate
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

- Depth: 3
- Call path: Report 50033 → Codeunit 7308.InsertWhseWkshLine → Codeunit 7308.PickAccordingToFEFO → Codeunit 6500.WhseExistingExpirationDate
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

### Codeunit 7308.CreateWhseWkshLine

- Depth: 3
- Call path: Report 50033 → Codeunit 7308.ReplenishBin → Codeunit 7308.FindReplenishmtBin → Codeunit 7308.CreateWhseWkshLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:176` — `TempWhseWkshLine.VALIDATE("Variant Code",ToBinContent."Variant Code");`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:177` — `TempWhseWkshLine.VALIDATE(Quantity,ROUND(MovementQtyBase / ToBinContent."Qty. per Unit of Measure",0.00001));`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:187` — `TempWhseWkshLine.INSERT;`

---

### Codeunit 7308.FindBreakbulkBin

- Depth: 3
- Call path: Report 50033 → Codeunit 7308.ReplenishBin → Codeunit 7308.FindReplenishmtBin → Codeunit 7308.FindBreakbulkBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 5 |
| Table 7302 | READ | 9 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:112` — `ItemUnitOfMeasure.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:113` — `ItemUnitOfMeasure.SETCURRENTKEY("Item No.","Qty. per Unit of Measure");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:114` — `ItemUnitOfMeasure.SETRANGE("Item No.",ToBinContent."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:115-116` — `ItemUnitOfMeasure.SETFILTER(
        "Qty. per Unit of Measure",'>%1',ToBinContent."Qty. per Unit of Measure");`
- **record_filter** — IF (ItemUnitOfMeasure.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:118-119` — `REPEAT
          FromBinContent.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:120-122` — `FromBinContent.SETCURRENTKEY(
            "Location Code","Item No.","Variant Code","Cross-Dock Bin",
            "Qty. per Unit of Measure","Bin Ranking");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:123` — `FromBinContent.SETRANGE("Location Code",ToBinContent."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:124` — `FromBinContent.SETRANGE("Item No.",ToBinContent."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:125` — `FromBinContent.SETRANGE("Variant Code",ToBinContent."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:126` — `FromBinContent.SETRANGE("Cross-Dock Bin",FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:127-128` — `FromBinContent.SETRANGE(
            "Qty. per Unit of Measure",ItemUnitOfMeasure."Qty. per Unit of Measure");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:129` — `FromBinContent.SETFILTER("Bin Ranking",'<%1',ToBinContent."Bin Ranking");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:133-134` — `TempWhseWkshLine.SETCURRENTKEY(
              "Item No.","From Bin Code","Location Code","Variant Code","From Unit of Measure Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:135` — `TempWhseWkshLine.SETRANGE("Item No.",FromBinContent."Item No.");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:136` — `TempWhseWkshLine.SETRANGE("Location Code",FromBinContent."Location Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:137` — `TempWhseWkshLine.SETRANGE("Variant Code",FromBinContent."Variant Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:141` — `TempWhseWkshLine.SETRANGE("From Bin Code",FromBinContent."Bin Code");`
- **record_filter** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:142` — `TempWhseWkshLine.SETRANGE("From Unit of Measure Code",FromBinContent."Unit of Measure Code");`
- **record_calculation** — IF (FromBinContent.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:143` — `TempWhseWkshLine.CALCSUMS("Qty. (Base)");`

---

### Codeunit 7308.GetBin

- Depth: 3
- Call path: Report 50033 → Codeunit 7308.ReplenishBin → Codeunit 7308.BinBlockedInbound → Codeunit 7308.GetBin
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
  - Evidence: `Codeunit7308.txt:251` — `Bin.GET(LocationCode,BinCode);`

---

### Codeunit 7308.UseForReplenishment

- Depth: 3
- Call path: Report 50033 → Codeunit 7308.ReplenishBin → Codeunit 7308.FindReplenishmtBin → Codeunit 7308.UseForReplenishment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (FromBinContent."Block Movement" IN
         [FromBinContent."Block Movement"::Outbound,
          FromBinContent."Block Movement"::All]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:231` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:234` — `EXIT(NOT (BinType.Receive OR BinType.Ship));`

---

### Table 7302.CalcQtyAvailToTake

- Depth: 3
- Call path: Report 50033 → Codeunit 7308.ReplenishBin → Codeunit 7308.FindReplenishmtBin → Table 7302.CalcQtyAvailToTake
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:441-443` — `EXIT(
        "Quantity (Base)" -
        (("Pick Quantity (Base)" + "ATO Components Pick Qty (Base)") - ExcludeQtyBase + "Negative Adjmt. Qty. (Base)"));`

---

### Codeunit 6500.GetLotSNDataSet

- Depth: 4
- Call path: Report 50033 → Codeunit 7308.InsertWhseWkshLine → Codeunit 7308.PickAccordingToFEFO → Codeunit 6500.ExistingExpirationDate → Codeunit 6500.GetLotSNDataSet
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

- Depth: 4
- Call path: Report 50033 → Codeunit 7308.InsertWhseWkshLine → Codeunit 7308.PickAccordingToFEFO → Codeunit 6500.ExistingExpirationDate → Codeunit 6520.SpecificTracking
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

### Codeunit 7308.GetBinType

- Depth: 4
- Call path: Report 50033 → Codeunit 7308.ReplenishBin → Codeunit 7308.FindReplenishmtBin → Codeunit 7308.UseForReplenishment → Codeunit 7308.GetBinType
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7303 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (BinTypeCode = '') ELSE → IF (BinType.Code <> BinTypeCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7308.txt:243` — `BinType.GET(BinTypeCode);`

---

### Table 7302.SetFilterOnUnitOfMeasure

- Depth: 4
- Call path: Report 50033 → Codeunit 7308.ReplenishBin → Codeunit 7308.FindReplenishmtBin → Table 7302.CalcQtyAvailToTake → Table 7302.SetFilterOnUnitOfMeasure
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

---

### Codeunit 6520.GetItemTrackingCode

- Depth: 5
- Call path: Report 50033 → Codeunit 7308.InsertWhseWkshLine → Codeunit 7308.PickAccordingToFEFO → Codeunit 6500.ExistingExpirationDate → Codeunit 6520.SpecificTracking → Codeunit 6520.GetItemTrackingCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6502 | READ | 1 |

---

## 4. Condition-to-data lineage

### Codeunit 7308.InsertWhseWkshLine

IF condition: TempWhseWkshLine.FIND('-')
- Source: Codeunit7308.txt:198
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DoNotFillQtytoHandle
- Source: Codeunit7308.txt:202
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseWkshLine.FIND('-')) = True
    - Unresolved incoming values: DoNotFillQtytoHandle
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PickAccordingToFEFO(TempWhseWkshLine."Item No.",TempWhseWkshLine."Variant Code")
- Source: Codeunit7308.txt:206
- Table field references:
  - TempWhseWkshLine -> Table 7326 (Whse. Worksheet Line).Item No. [Field 16, Code20]
  - TempWhseWkshLine -> Table 7326 (Whse. Worksheet Line).Variant Code [Field 31, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempWhseWkshLine.FIND('-')) = True -> IF (DoNotFillQtytoHandle) = True
    - Unresolved incoming values: TempWhseWkshLine."Item No.", TempWhseWkshLine."Variant Code"
  - Incoming path 2: IF (TempWhseWkshLine.FIND('-')) = True -> IF (DoNotFillQtytoHandle) = False
    - Unresolved incoming values: TempWhseWkshLine."Item No.", TempWhseWkshLine."Variant Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7308.ReplenishBin

IF condition: BinBlockedInbound("Location Code","Bin Code")
- Source: Codeunit7308.txt:38
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NeedToReplenish(0)
- Source: Codeunit7308.txt:41
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BinBlockedInbound("Location Code","Bin Code")) = True
  - Incoming path 2: IF (BinBlockedInbound("Location Code","Bin Code")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainQtyToReplenishBase <= 0
- Source: Codeunit7308.txt:45
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BinBlockedInbound("Location Code","Bin Code")) = True -> IF (NOT NeedToReplenish(0)) = True
    - RemainQtyToReplenishBase := CalcQtyToReplenish(0) (source line 44)
  - Incoming path 2: IF (BinBlockedInbound("Location Code","Bin Code")) = False -> IF (NOT NeedToReplenish(0)) = True
    - RemainQtyToReplenishBase := CalcQtyToReplenish(0) (source line 44)
  - Incoming path 3: IF (BinBlockedInbound("Location Code","Bin Code")) = True -> IF (NOT NeedToReplenish(0)) = False
    - RemainQtyToReplenishBase := CalcQtyToReplenish(0) (source line 44)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7308.SetWhseWorksheet

IF condition: WhseWkshLine.FINDLAST
- Source: Codeunit7308.txt:262
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseWkshLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7308.FindReplenishmtBin

IF condition: FromBinContent.FIND('-')
- Source: Codeunit7308.txt:71
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToTakeBase > 0
- Source: Codeunit7308.txt:86
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromBinContent.FIND('-')) = True
    - QtyAvailToTakeBase := QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" (source line 84)
      - Depends on QtyAvailToTakeBase assigned QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" at line 84
      - Upstream TempWhseWkshLine."Qty. (Base)" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToTakeBase < RemainQtyToReplenishBase
- Source: Codeunit7308.txt:87
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True
    - QtyAvailToTakeBase := QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" (source line 84)
      - Depends on QtyAvailToTakeBase assigned QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" at line 84
      - Upstream TempWhseWkshLine."Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: RemainQtyToReplenishBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllowBreakBulk
- Source: Codeunit7308.txt:100
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True -> IF (QtyAvailToTakeBase < RemainQtyToReplenishBase) = True
    - Unresolved incoming values: AllowBreakBulk
  - Incoming path 2: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True -> IF (QtyAvailToTakeBase < RemainQtyToReplenishBase) = False
    - Unresolved incoming values: AllowBreakBulk
  - Incoming path 3: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = False
    - Unresolved incoming values: AllowBreakBulk
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainQtyToReplenishBase > 0
- Source: Codeunit7308.txt:101
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True -> IF (QtyAvailToTakeBase < RemainQtyToReplenishBase) = True -> IF (AllowBreakBulk) = True
    - Unresolved incoming values: RemainQtyToReplenishBase
  - Incoming path 2: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True -> IF (QtyAvailToTakeBase < RemainQtyToReplenishBase) = False -> IF (AllowBreakBulk) = True
    - Unresolved incoming values: RemainQtyToReplenishBase
  - Incoming path 3: IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = False -> IF (AllowBreakBulk) = True
    - Unresolved incoming values: RemainQtyToReplenishBase
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7308.PickAccordingToFEFO

IF condition: NOT Location."Pick According to FEFO"
- Source: Codeunit7308.txt:281
- Table field references:
  - Location -> Table 14 (Location).Pick According to FEFO [Field 7307, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Pick According to FEFO"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (SNRequired OR LNRequired)
- Source: Codeunit7308.txt:285
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Pick According to FEFO") = True
    - SNRequired := FALSE (source line 284)
    - LNRequired := FALSE (source line 284)
  - Incoming path 2: IF (NOT Location."Pick According to FEFO") = False
    - SNRequired := FALSE (source line 284)
    - LNRequired := FALSE (source line 284)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.ExistingExpirationDate(ItemNo,VariantCode,'','',FALSE,EntriesExist) <> 0D
- Source: Codeunit7308.txt:288
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Pick According to FEFO") = True -> IF (NOT (SNRequired OR LNRequired)) = True
    - Unresolved incoming values: ItemNo, VariantCode, EntriesExist
  - Incoming path 2: IF (NOT Location."Pick According to FEFO") = False -> IF (NOT (SNRequired OR LNRequired)) = True
    - Unresolved incoming values: ItemNo, VariantCode, EntriesExist
  - Incoming path 3: IF (NOT Location."Pick According to FEFO") = True -> IF (NOT (SNRequired OR LNRequired)) = False
    - Unresolved incoming values: ItemNo, VariantCode, EntriesExist
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.WhseExistingExpirationDate(ItemNo,VariantCode,Location,'','',EntriesExist) <> 0D
- Source: Codeunit7308.txt:291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Pick According to FEFO") = True -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (ItemTrackingMgt.ExistingExpirationDate(ItemNo,VariantCode,'','',FALSE,EntriesExist) <> 0D) = True
    - Unresolved incoming values: ItemNo, VariantCode, Location, EntriesExist
  - Incoming path 2: IF (NOT Location."Pick According to FEFO") = False -> IF (NOT (SNRequired OR LNRequired)) = True -> IF (ItemTrackingMgt.ExistingExpirationDate(ItemNo,VariantCode,'','',FALSE,EntriesExist) <> 0D) = True
    - Unresolved incoming values: ItemNo, VariantCode, Location, EntriesExist
  - Incoming path 3: IF (NOT Location."Pick According to FEFO") = True -> IF (NOT (SNRequired OR LNRequired)) = False -> IF (ItemTrackingMgt.ExistingExpirationDate(ItemNo,VariantCode,'','',FALSE,EntriesExist) <> 0D) = True
    - Unresolved incoming values: ItemNo, VariantCode, Location, EntriesExist
  - 5 additional incoming paths omitted.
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

### Codeunit 7308.FindBreakbulkBin

IF condition: ItemUnitOfMeasure.FIND('-')
- Source: Codeunit7308.txt:117
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromBinContent.FIND('-')
- Source: Codeunit7308.txt:131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemUnitOfMeasure.FIND('-')) = True
  - Incoming path 2: IF (ItemUnitOfMeasure.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToTakeBase > 0
- Source: Codeunit7308.txt:146
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemUnitOfMeasure.FIND('-')) = True -> IF (FromBinContent.FIND('-')) = True
    - QtyAvailToTakeBase := QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" (source line 144)
      - Depends on QtyAvailToTakeBase assigned QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" at line 144
      - Upstream TempWhseWkshLine."Qty. (Base)" has no tracked assignment on this path
  - Incoming path 2: IF (ItemUnitOfMeasure.FIND('-')) = False -> IF (FromBinContent.FIND('-')) = True
    - QtyAvailToTakeBase := QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" (source line 144)
      - Depends on QtyAvailToTakeBase assigned QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" at line 144
      - Upstream TempWhseWkshLine."Qty. (Base)" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainQtyToReplenishBase < MovementQtyBase
- Source: Codeunit7308.txt:148
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemUnitOfMeasure.FIND('-')) = True -> IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True
    - MovementQtyBase := QtyAvailToTakeBase (source line 147)
      - Depends on QtyAvailToTakeBase assigned QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" at line 144
    - Unresolved incoming values: RemainQtyToReplenishBase
  - Incoming path 2: IF (ItemUnitOfMeasure.FIND('-')) = False -> IF (FromBinContent.FIND('-')) = True -> IF (QtyAvailToTakeBase > 0) = True
    - MovementQtyBase := QtyAvailToTakeBase (source line 147)
      - Depends on QtyAvailToTakeBase assigned QtyAvailToTakeBase - TempWhseWkshLine."Qty. (Base)" at line 144
    - Unresolved incoming values: RemainQtyToReplenishBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7308.GetBin

IF condition: (Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)
- Source: Codeunit7308.txt:248
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7308.UseForReplenishment

IF condition: FromBinContent."Block Movement" IN          [FromBinContent."Block Movement"::Outbound,           FromBinContent."Block Movement"::All]
- Source: Codeunit7308.txt:227
- Table field references:
  - FromBinContent -> Table 7302 (Bin Content).Block Movement [Field 12, Option]
- Option member: Block Movement::Outbound - resolved; allowed values: [, Inbound, Outbound, All]
- Option member: Block Movement::All - unverified; allowed values: [, Inbound, Outbound, All]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FromBinContent."Block Movement"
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

### Codeunit 7308.GetBinType

IF condition: BinTypeCode = ''
- Source: Codeunit7308.txt:239
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinTypeCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinType.Code <> BinTypeCode
- Source: Codeunit7308.txt:242
- Table field references:
  - BinType -> Table 7303 (Bin Type).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (BinTypeCode = '') = False
    - Unresolved incoming values: BinType.Code, BinTypeCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.SetFilterOnUnitOfMeasure

IF condition: Location.GET("Location Code")
- Source: Table7302.txt:957
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Table7302.txt:958
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location.GET("Location Code")) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 6520 — Item Tracing Buffer | DELETE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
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
| Table 7326 — Whse. Worksheet Line | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | MODIFY | 5 | 0 |
| Table 37 — Sales Line | MODIFY | 3 | 1 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 1 | 1 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 112 — Sales Invoice Header | READ | 1 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 122 — Purch. Inv. Header | READ | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 1 | 0 |
| Table 14 — Location | READ | 5 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 27 — Item | READ | 19 | 1 |
| Table 32 — Item Ledger Entry | READ | 94 | 0 |
| Table 336 — Tracking Specification | READ | 35 | 0 |
| Table 337 — Reservation Entry | READ | 108 | 1 |
| Table 339 — Item Application Entry | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 1 | 1 |
| Table 37 — Sales Line | READ | 7 | 0 |
| Table 39 — Purchase Line | READ | 5 | 0 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 5 | 0 |
| Table 5405 — Production Order | READ | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 25 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 4 | 0 |
| Table 5902 — Service Line | READ | 5 | 0 |
| Table 5990 — Service Shipment Header | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5992 — Service Invoice Header | READ | 1 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 5 | 1 |
| Table 6504 — Serial No. Information | READ | 10 | 0 |
| Table 6505 — Lot No. Information | READ | 10 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6520 — Item Tracing Buffer | READ | 17 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 4 | 0 |
| Table 7302 — Bin Content | READ | 28 | 0 |
| Table 7303 — Bin Type | READ | 1 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 7 | 0 |
| Table 7312 — Warehouse Entry | READ | 14 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 12 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7354 — Bin | READ | 2 | 0 |
| Table 910 — Posted Assembly Header | READ | 1 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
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
| Table 14 — Location | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 1 | 0 |
| Table 27 — Item | REF | 1 | 0 |
| Table 32 — Item Ledger Entry | REF | 3 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 9 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 6 | 0 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5405 — Production Order | REF | 2 | 0 |
| Table 5406 — Prod. Order Line | REF | 7 | 0 |
| Table 5407 — Prod. Order Component | REF | 18 | 0 |
| Table 5741 — Transfer Line | REF | 9 | 0 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 4 | 0 |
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
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 5 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 2 | 0 |
| Table 900 — Assembly Header | REF | 4 | 0 |
| Table 901 — Assembly Line | REF | 7 | 0 |
| Table 910 — Posted Assembly Header | REF | 2 | 0 |
| Table 911 — Posted Assembly Line | REF | 3 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 14 — Location | RELATION | 7 | 0 |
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
| Table 7354 — Bin | RELATION | 2 | 0 |
| Table 7302 — Bin Content | SOURCE | 1 | 1 |
| Table 337 — Reservation Entry | VALIDATE | 13 | 0 |
| Table 37 — Sales Line | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 110 — Sales Shipment Header | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 2 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 2 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 2 | 0 |
| Table 14 — Location | VAR | 8 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 27 — Item | VAR | 16 | 0 |
| Table 32 — Item Ledger Entry | VAR | 28 | 0 |
| Table 336 — Tracking Specification | VAR | 18 | 0 |
| Table 337 — Reservation Entry | VAR | 35 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 7 | 0 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 39 — Purchase Line | VAR | 4 | 0 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 6 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 3 | 0 |
| Table 5990 — Service Shipment Header | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 6 | 0 |
| Table 6504 — Serial No. Information | VAR | 4 | 0 |
| Table 6505 — Lot No. Information | VAR | 4 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6520 — Item Tracing Buffer | VAR | 34 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6650 — Return Shipment Header | VAR | 2 | 0 |
| Table 6660 — Return Receipt Header | VAR | 2 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 12 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 2 | 0 |
| Table 7312 — Warehouse Entry | VAR | 4 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 5 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 10 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 2 | 0 |
| Table 83 — Item Journal Line | VAR | 3 | 0 |
| Table 900 — Assembly Header | VAR | 1 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 3 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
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
| Table 7326 — Whse. Worksheet Line | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 6500.ExistingExpirationDate | MODIFIED_STANDARD | Codeunit 6520.SpecificTracking | STANDARD_UNCHANGED |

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

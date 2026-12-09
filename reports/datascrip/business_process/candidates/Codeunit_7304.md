# NAV Business Process: Codeunit 7304

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 7304`
- Maximum call depth: `2`
- Procedures discovered: `76`
- CALL edges: `93`
- Procedures with condition analysis: `76`
- Table metadata loaded: `133`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 76 |
| Call edges | 93 |
| Tables referenced | 131 |
| Unresolved call targets | 0 |
| Table usage READ | 1745 |
| Table usage REF | 347 |
| Table usage RELATION | 139 |
| Table usage SOURCE | 2 |
| Table usage VAR | 885 |
| Table usage WRITE | 139 |
| Source effect commit | 2 |
| Source effect error | 23 |
| Source effect exit | 76 |
| Source effect message | 1 |
| Source effect record_calculation | 6 |
| Source effect record_filter | 77 |
| Source effect record_lookup | 40 |
| Source effect record_validation | 38 |
| Source effect record_write | 34 |

## 3. Procedure call paths

### Codeunit 7304.CalcQtyOnWarehouseEntry

- Depth: 0
- Call path: Codeunit 7304.CalcQtyOnWarehouseEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:533` — `EXIT("Qty. (Base)");`

---

### Codeunit 7304.CalcRequiredQty

- Depth: 0
- Call path: Codeunit 7304.CalcRequiredQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7311 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:550` — `WhseJnlLine.SETCURRENTKEY("Location Code","Item No.","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:552` — `WhseJnlLine.SETRANGE("Item No.",TempSKU."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:553` — `WhseJnlLine.SETRANGE("Location Code",TempSKU."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:554` — `WhseJnlLine.SETRANGE("Variant Code",TempSKU."Variant Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:555` — `WhseJnlLine.FINDSET;`

---

### Codeunit 7304.CalcReservedQtyOnInventory

- Depth: 0
- Call path: Codeunit 7304.CalcReservedQtyOnInventory
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:518` — `EXIT("Reserved Qty. on Inventory")`

---

### Codeunit 7304.CheckBin

- Depth: 0
- Call path: Codeunit 7304.CheckBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:380-381` — `REPEAT
            Bin.GET("Location Code","Bin Code");`

---

### Codeunit 7304.CheckItemAvailability

- Depth: 0
- Call path: Codeunit 7304.CheckItemAvailability
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7311 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (WhseJnlLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:488-490` — `REPEAT
          IF NOT TempSKU.GET(WhseJnlLine."Location Code",WhseJnlLine."Item No.",WhseJnlLine."Variant Code") THEN
            InsertTempSKU(TempSKU,WhseJnlLine);`
- **error** — IF (WhseJnlLineQty < 0) THEN → IF ((ReservedQtyOnInventory > 0) AND ((QtyOnWarehouseEntries - ReservedQtyOnInventory) < ABS(WhseJnlLineQty))) THEN → IF (NOT CONFIRM(
                   Text007,FALSE,TempSKU.FIELDCAPTION("Item No."),TempSKU."Item No.",TempSKU.FIELDCAPTION("Location Code"),
                   TempSKU."Location Code",TempSKU.FIELDCAPTION("Variant Code"),TempSKU."Variant Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:504` — `ERROR('');`

---

### Codeunit 7304.Code

- Depth: 0
- Call path: Codeunit 7304.Code
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7309 | READ | 1 |
| Table 7310 | READ | 1 |
| Table 7311 | READ | 8 |
| Table 7312 | READ | 1 |
| Table 7313 | READ | 2 |
| Table 7311 | REF | 1 |
| Table 7310 | WRITE | 2 |
| Table 7311 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:75` — `WhseJnlTemplate.GET("Journal Template Name");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:76` — `WhseJnlBatch.GET("Journal Template Name","Journal Batch Name","Location Code");`
- **record_validation** — IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:78-82` — `WhseJnlBatch.FIELDERROR(
            Name,
            STRSUBSTNO(
              Text000,
              MAXSTRLEN(WhseJnlBatch.Name)));`
- **commit** — IF (NOT FIND('=><')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:86` — `COMMIT;`
- **exit** — IF (NOT FIND('=><')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:87` — `EXIT;`
- **error** — IF ("Registering No. Series" = '') ELSE → IF (NOT EmptyLine) THEN → IF ("Whse. Document No." = LastDocNo) ELSE → IF (NOT NoSeries.GET("Registering No. Series")) THEN → IF (NoOfRegisteringNoSeries > ARRAYLEN(NoSeriesMgt2)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:168-170` — `ERROR(
                      Text004,
                      ARRAYLEN(NoSeriesMgt2));`
- **record_write** — IF ("Registering No. Series" = '') ELSE → IF (NOT EmptyLine) THEN → IF ("Whse. Document No." = LastDocNo) ELSE → IF (NOT NoSeries.GET("Registering No. Series")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:173` — `NoSeries.INSERT;`
- **record_filter** — IF (WhseRegNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:221` — `WhseJnlLine2.SETFILTER("Item No.",'<>%1','');`
- **record_filter** — IF (WhseRegNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:233` — `WhseJnlLine3.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — IF (WhseRegNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:234` — `WhseJnlLine3.SETRANGE("Journal Batch Name","Journal Batch Name");`
- **record_filter** — IF (WhseRegNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:235` — `WhseJnlLine3.SETRANGE("Location Code","Location Code");`
- **record_write** — IF (WhseRegNo <> 0) THEN → IF (NOT WhseJnlLine3.FINDLAST) THEN → IF (INCSTR("Journal Batch Name") <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:238` — `WhseJnlBatch.DELETE;`
- **record_filter** — IF (WhseRegNo <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:244` — `WhseJnlLine3.SETRANGE("Journal Batch Name","Journal Batch Name");`
- **record_write** — IF (WhseRegNo <> 0) THEN → IF ((WhseJnlBatch."No. Series" = '') AND NOT WhseJnlLine3.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:251` — `WhseJnlLine3.INSERT;`
- **record_write** — IF (WhseRegNo <> 0) THEN → IF ((WhseJnlBatch."No. Series" = '') AND NOT WhseJnlLine3.FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:253` — `WhseJnlLine3.MODIFY;`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:268` — `COMMIT;`

---

### Codeunit 7304.CreateItemJnlLine

- Depth: 0
- Call path: Codeunit 7304.CreateItemJnlLine
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6550 | READ | 8 |
| Table 7311 | REF | 1 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:400-402` — `WhseItemTrkgLine.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype","Source Batch Name",
        "Source Prod. Order Line","Source Ref. No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:403` — `WhseItemTrkgLine.SETRANGE("Source Type",DATABASE::"Warehouse Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:404` — `WhseItemTrkgLine.SETRANGE("Source ID",WhseJnlLine2."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:405` — `WhseItemTrkgLine.SETRANGE("Source Batch Name",WhseJnlLine2."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:406` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.",WhseJnlLine2."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:407` — `WhseItemTrkgLine.SETRANGE("Location Code",WhseJnlLine2."Location Code");`
- **record_validation** — IF (WhseItemTrkgLine.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:412` — `ItemJnlLine.VALIDATE("Entry Type",ItemJnlLine."Entry Type"::Transfer);`
- **record_validation** — IF (QtyToHandleBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:449` — `ItemJnlLine.VALIDATE("Posting Date","Registering Date");`
- **record_validation** — IF (QtyToHandleBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:450` — `ItemJnlLine.VALIDATE("Item No.","Item No.");`
- **record_validation** — IF (QtyToHandleBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:451` — `ItemJnlLine.VALIDATE("Variant Code","Variant Code");`
- **record_validation** — IF (QtyToHandleBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:452` — `ItemJnlLine.VALIDATE("Location Code","Location Code");`
- **record_validation** — IF (QtyToHandleBase <> 0) THEN → IF (Owner <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:455` — `ItemJnlLine.VALIDATE(Owner, Owner);`
- **record_validation** — IF (QtyToHandleBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:457` — `ItemJnlLine.VALIDATE("Unit of Measure Code","Unit of Measure Code");`
- **record_validation** — IF (QtyToHandleBase <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:458` — `ItemJnlLine.VALIDATE(Quantity,ROUND(QtyToHandleBase / "Qty. per Unit of Measure",0.00001));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:469` — `EXIT(QtyToHandleBase <> 0);`

---

### Codeunit 7304.CreateTrackingSpecification

- Depth: 0
- Call path: Codeunit 7304.CreateTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 6550 | READ | 13 |
| Table 7302 | READ | 7 |
| Table 7311 | REF | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR
         (WhseJnlLine.Quantity < 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:285-286` — `BinContent.GET(WhseJnlLine."Location Code",WhseJnlLine."From Bin Code",WhseJnlLine."Item No.",
          WhseJnlLine."Variant Code",WhseJnlLine."Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:288-290` — `WhseItemTrkgLine.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype","Source Batch Name",
        "Source Prod. Order Line","Source Ref. No.","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:291` — `WhseItemTrkgLine.SETRANGE("Source Type",DATABASE::"Warehouse Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:292` — `WhseItemTrkgLine.SETRANGE("Source ID",WhseJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:293` — `WhseItemTrkgLine.SETRANGE("Source Batch Name",WhseJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:294` — `WhseItemTrkgLine.SETRANGE("Source Ref. No.",WhseJnlLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:295` — `WhseItemTrkgLine.SETRANGE("Location Code",WhseJnlLine."Location Code");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:296` — `WhseItemTrkgLine.CALCSUMS("Qty. to Handle (Base)");`
- **error** — IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:299` — `ERROR(Text005);`
- **record_validation** — IF (WhseSNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:305` — `WhseItemTrkgLine.TESTFIELD("Serial No.");`
- **record_validation** — IF (WhseLNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:307` — `WhseItemTrkgLine.TESTFIELD("Lot No.");`
- **record_filter** — IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR
         (WhseJnlLine.Quantity < 0)) THEN → IF (WhseItemTrkgLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:314-315` — `REPEAT
            BinContent.SETRANGE("Lot No. Filter",WhseItemTrkgLine."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:316` — `BinContent.SETRANGE("Serial No. Filter",WhseItemTrkgLine."Serial No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:317` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **error** — IF (WhseItemTrkgLine."Quantity (Base)" > BinContent."Quantity (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:319` — `ERROR(Text006);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:327` — `TempHandlingSpecification.INSERT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:329-330` — `WITH WhseJnlLine DO BEGIN
            Location.GET("Location Code");`
- **record_lookup** — IF (("From Bin Code" <> '') AND
               ("From Bin Code" <> Location."Adjustment Bin Code") AND
               Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:335-337` — `BinContent.GET(
                "Location Code","From Bin Code",
                "Item No.","Variant Code","Unit of Measure Code");`
- **record_filter** — IF (("From Bin Code" <> '') AND
               ("From Bin Code" <> Location."Adjustment Bin Code") AND
               Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:338` — `BinContent.SETFILTER("Lot No. Filter",TempHandlingSpecification."Lot No.");`
- **record_filter** — IF (("From Bin Code" <> '') AND
               ("From Bin Code" <> Location."Adjustment Bin Code") AND
               Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:339` — `BinContent.SETFILTER("Serial No. Filter",TempHandlingSpecification."Serial No.");`

---

### Codeunit 7304.GetWhseRegNo

- Depth: 0
- Call path: Codeunit 7304.GetWhseRegNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:390` — `EXIT(WhseRegNo);`

---

### Codeunit 7304.InsertTempSKU

- Depth: 0
- Call path: Codeunit 7304.InsertTempSKU
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7304.IsPhysInvtCount

- Depth: 0
- Call path: Codeunit 7304.IsPhysInvtCount
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:474-477` — `EXIT(
        (WhseJnlTemplate2.Type = WhseJnlTemplate2.Type::"Physical Inventory") AND
        (PhysInvtCountingPeriodType <> PhysInvtCountingPeriodType::" ") AND
        (PhysInvtCountingPeriodCode <> ''));`

---

### Codeunit 7304.UpdateTempBinContentBuffer

- Depth: 0
- Call path: Codeunit 7304.UpdateTempBinContentBuffer
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:349-353` — `WITH WhseJnlLine DO BEGIN
        IF NOT TempBinContentBuffer.GET(
             "Location Code",BinCode,'','','','','')
        THEN BEGIN
          TempBinContentBuffer.INIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:356` — `TempBinContentBuffer.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7304.txt:369` — `TempBinContentBuffer.MODIFY;`

---

### Codeunit 22.RunWithCheck

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 22.RunWithCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 396.GetNextNo

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 396.GetNextNo
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:234` — `EXIT(GetNextNo3(NoSeriesCode,SeriesDate,ModifySeries,FALSE));`

---

### Codeunit 396.SaveNoSeries

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 396.SaveNoSeries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 309 | WRITE | 1 |

**Source-level effects by branch**

- **record_write** — IF (LastNoSeriesLine."Series Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:336` — `LastNoSeriesLine.MODIFY;`

---

### Codeunit 6500.CheckItemTrkgInfBeforePost

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 6500.CheckItemTrkgInfBeforePost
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

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 6500.CheckWhseItemTrkgSetup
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

### Codeunit 6500.CollectItemTrkgInfWhseJnlLine

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 6500.CollectItemTrkgInfWhseJnlLine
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

### Codeunit 6500.DeleteWhseItemTrkgLines

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 6500.DeleteWhseItemTrkgLines
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | REF | 1 |

---

### Codeunit 6500.InitCollectItemTrkgInformation

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 6500.InitCollectItemTrkgInformation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:3501` — `TempGlobalWhseItemTrkgLine.DELETEALL;`

---

### Codeunit 6500.SplitWhseJnlLine

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 6500.SplitWhseJnlLine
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

### Codeunit 7302.CalcCubageAndWeight

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 7302.CalcCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7302.CheckWhseJnlLine

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 7302.CheckWhseJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6502 | READ | 1 |
| Table 7302 | READ | 5 |

**Source-level effects by branch**

- **error** — IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:391-395` — `ERROR(
                Text006,
                FIELDCAPTION("Zone Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF ("To Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:397-401` — `ERROR(
                Text006,
                FIELDCAPTION("Bin Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF (Location."Directed Put-away and Pick" AND ("From Zone Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:411-415` — `ERROR(
                Text006,
                FIELDCAPTION("Zone Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF ("From Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:417-421` — `ERROR(
                Text006,
                FIELDCAPTION("Bin Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::" ",SourceJnl::ItemJnl → IF (("From Bin Code" <> '') AND
                 ("From Bin Code" <> Location."Adjustment Bin Code") AND
                 Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:437-439` — `BinContent.GET(
                  "Location Code","From Bin Code",
                  "Item No.","Variant Code","Unit of Measure Code");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::OutputJnl,SourceJnl::ConsumpJnl → IF (("From Bin Code" <> '') AND
                 Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:471-473` — `BinContent.GET(
                  "Location Code","From Bin Code",
                  "Item No.","Variant Code","Unit of Measure Code");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::WhseJnl → IF (("From Bin Code" <> '') AND
                 ("From Bin Code" <> Location."Adjustment Bin Code") AND
                 Location."Directed Put-away and Pick") THEN → IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:500-502` — `BinContent.GET(
                    "Location Code","From Bin Code",
                    "Item No.","Variant Code","Unit of Measure Code");`

---

### Codeunit 7380.AddToTempItemSKUList

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 7380.AddToTempItemSKUList
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7380.InitTempItemSKUList

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 7380.InitTempItemSKUList
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:510` — `TempItem.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:511` — `TempSKU.DELETEALL;`

---

### Codeunit 7380.UpdateItemSKUListPhysInvtCount

- Depth: 1
- Call path: Codeunit 7304.Code → Codeunit 7380.UpdateItemSKUListPhysInvtCount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 5700 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:451-454` — `WITH TempItem DO BEGIN
        IF FINDSET THEN
          REPEAT
            Item.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:455` — `Item.GET("No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:460-463` — `WITH TempSKU DO BEGIN
        IF FINDSET THEN
          REPEAT
            SKU.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:464` — `SKU.GET("Location Code","Item No.","Variant Code");`

---

### Codeunit 99000830.CreateEntry

- Depth: 1
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.CreateEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:39` — `TempTrkgSpec1.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:40` — `TempTrkgSpec2.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:41` — `TempTrkgSpec1.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:42` — `TempTrkgSpec2.DELETEALL;`
- **exit** — IF (Status < Status::Surplus) THEN → IF (InsertReservEntry."Quantity (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:48` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:50` — `InsertReservEntry.TESTFIELD("Source Type");`
- **record_validation** — IF (Status < Status::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:72` — `InsertReservEntry2.TESTFIELD("Source Type");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:124` — `ReservEntry.INSERT;`
- **record_write** — IF (Status < Status::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:128` — `ReservEntry2.INSERT;`

---

### Codeunit 99000830.CreateReservEntryFor

- Depth: 1
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.CreateReservEntryFor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:162` — `InsertReservEntry.TESTFIELD("Qty. per Unit of Measure");`

---

### Codeunit 99000830.SetDates

- Depth: 1
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.SetDates
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetNewExpirationDate

- Depth: 1
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.SetNewExpirationDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SetNewSerialLotNo

- Depth: 1
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.SetNewSerialLotNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7302.CheckDecreaseBinContent

- Depth: 1
- Call path: Codeunit 7304.CreateTrackingSpecification → Table 7302.CheckDecreaseBinContent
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
  - Evidence: `Table7302.txt:610` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:612-615` — `WhseActivLine.SETCURRENTKEY(
        "Item No.","Bin Code","Location Code","Action Type",
        "Variant Code","Unit of Measure Code","Breakbulk No.",
        "Activity Type","Lot No.","Serial No.","Original Breakbulk");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:616` — `WhseActivLine.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:617` — `WhseActivLine.SETRANGE("Bin Code","Bin Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:618` — `WhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:619` — `WhseActivLine.SETRANGE("Unit of Measure Code","Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:620` — `WhseActivLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:623` — `WhseActivLine.SETRANGE("Action Type",WhseActivLine."Action Type"::Take);`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:624` — `WhseActivLine.SETRANGE("Original Breakbulk",TRUE);`
- **record_filter** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:625` — `WhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_calculation** — IF (Location."Allow Breakbulk") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:626` — `WhseActivLine.CALCSUMS("Qty. (Base)");`

---

### Table 7311.SetUpNewLine

- Depth: 1
- Call path: Codeunit 7304.Code → Table 7311.SetUpNewLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7309 | READ | 1 |
| Table 7310 | READ | 2 |
| Table 7311 | READ | 4 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7311.txt:507` — `WhseJnlTemplate.GET("Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7311.txt:508` — `WhseJnlLine.SETRANGE("Journal Template Name","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7311.txt:509` — `WhseJnlLine.SETRANGE("Journal Batch Name","Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7311.txt:510` — `WhseJnlLine.SETRANGE("Location Code","Location Code");`
- **record_lookup** — IF (WhseJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7311.txt:512-513` — `WhseJnlBatch.GET(
          "Journal Template Name","Journal Batch Name",LastWhseJnlLine."Location Code");`
- **record_lookup** — IF (WhseJnlLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7311.txt:520` — `WhseJnlBatch.GET("Journal Template Name","Journal Batch Name","Location Code");`

---

### Table 7354.CheckIncreaseBin

- Depth: 1
- Call path: Codeunit 7304.CheckBin → Table 7354.CheckIncreaseBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Code = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7354.txt:504` — `EXIT;`
- **exit** — IF (ItemNo <> '') THEN → IF (NOT CheckWhseClass(ItemNo,IgnoreError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7354.txt:508` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:533` — `EXIT(TRUE);`

---

### Codeunit 22.Code

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 22.RunWithCheck → Codeunit 22.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 252 | READ | 1 |
| Table 32 | READ | 1 |
| Table 5802 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:150-153` — `WITH ItemJnlLine DO BEGIN
        IF EmptyLine AND NOT Correction AND NOT Adjustment THEN
          IF NOT IsValueEntryForDeletedItem THEN
            EXIT;`
- **record_lookup** — IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR
           ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:239` — `GenPostingSetup.GET("Gen. Bus. Posting Group","Gen. Prod. Posting Group");`

---

### Codeunit 22.CorrectOutputValuationDate

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 22.RunWithCheck → Codeunit 22.CorrectOutputValuationDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5405 | READ | 1 |
| Table 5802 | READ | 6 |

**Source-level effects by branch**

- **exit** — IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."Entry Type"::Output])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4596` — `EXIT;`
- **exit** — IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4599` — `EXIT;`
- **exit** — IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4602` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4606` — `ValueEntry.SETCURRENTKEY("Order Type","Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4607` — `ValueEntry.SETFILTER("Valuation Date",'<%1',ValuationDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4608` — `ValueEntry.SETRANGE("Order No.",ItemLedgerEntry."Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4609` — `ValueEntry.SETRANGE("Item Ledger Entry Type",ValueEntry."Item Ledger Entry Type"::Output);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4613` — `TempValueEntry.INSERT;`

---

### Codeunit 22.IsNotInternalWhseMovement

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 22.RunWithCheck → Codeunit 22.IsNotInternalWhseMovement
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4006-4013` — `WITH ItemJnlLine DO BEGIN
        IF ("Entry Type" = "Entry Type"::Transfer) AND
           ("Location Code" = "New Location Code") AND
           ("Dimension Set ID" = "New Dimension Set ID") AND
           ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND
           NOT Adjustment
        THEN
          EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4014` — `EXIT(TRUE)`

---

### Codeunit 22.RedoApplications

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 22.RunWithCheck → Codeunit 22.RedoApplications
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4363` — `TouchedItemLedgerEntries.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive,"Location Code","Posting Date");`
- **record_lookup** — IF (TouchedItemLedgerEntries.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4367` — `Count := TouchedItemLedgerEntries.COUNT;`
- **record_lookup** — IF (TouchedItemLedgerEntries.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4373` — `TouchedItemLedgEntry.GET(TouchedItemLedgerEntries."Entry No.");`
- **record_lookup** — IF (TouchedItemLedgerEntries.FIND('-')) THEN → IF (TouchedItemLedgEntry."Remaining Quantity" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4376` — `TouchedItemLedgEntry.GET(TouchedItemLedgerEntries."Entry No.");`
- **record_write** — IF (TouchedItemLedgerEntries.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4381` — `TouchedItemLedgerEntries.DELETEALL;`

---

### Codeunit 22.SetupSplitJnlLine

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 22.RunWithCheck → Codeunit 22.SetupSplitJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3385` — `TempSplitItemJnlLine.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3386` — `TempSplitItemJnlLine.DELETEALL;`
- **record_validation** — IF (Item.GET(ItemJnlLine2."Item No.")) THEN → IF (NOT CalledFromAdjustment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3393` — `Item.TESTFIELD(Blocked,FALSE);`
- **record_validation** — IF (Item."Costing Method" = Item."Costing Method"::Specific) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3405` — `Item.TESTFIELD("Item Tracking Code");`
- **record_validation** — IF (Item."Costing Method" = Item."Costing Method"::Specific) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3406` — `ItemTrackingCode.TESTFIELD("SN Specific Tracking",TRUE);`
- **error** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) THEN → IF (NOT TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3424` — `ERROR(Text021,ItemJnlLine2.FIELDCAPTION("Operation No."),ItemJnlLine2."Operation No.");`
- **error** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE → IF (TempTrackingSpecification.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3427` — `ERROR(Text100);`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3428` — `ItemJnlLine2.TESTFIELD("Serial No.",'');`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3429` — `ItemJnlLine2.TESTFIELD("Lot No.",'');`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3430` — `ItemJnlLine2.TESTFIELD("New Serial No.",'');`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3431` — `ItemJnlLine2.TESTFIELD("New Lot No.",'');`
- **record_calculation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3442-3443` — `TempTrackingSpecification.CALCSUMS(
            "Qty. to Handle (Base)","Qty. to Invoice (Base)","Qty. to Handle","Qty. to Invoice");`
- **record_lookup** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3456` — `TempTrackingSpecification.FINDSET;`
- **record_validation** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3457-3459` — `REPEAT
            IF ItemTrackingCode."Man. Warranty Date Entry Reqd." THEN
              TempTrackingSpecification.TESTFIELD("Warranty Date");`
- **record_write** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) THEN → IF (DisableItemTracking) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3467` — `TempTrackingSpecification.MODIFY;`
- **record_write** — IF (NOT ItemJnlLine2.Correction AND
         (ItemJnlLine2."Quantity (Base)" <> 0) AND
         ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3475` — `TempSplitItemJnlLine.INSERT;`

---

### Codeunit 22.SplitJnlLine

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 22.RunWithCheck → Codeunit 22.SplitJnlLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Source-level effects by branch**

- **record_filter** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3500` — `TempTrackingSpecification.SETRANGE("Serial No.",ItemJnlLine2."Serial No.");`
- **record_filter** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3501` — `TempTrackingSpecification.SETRANGE("Lot No.",ItemJnlLine2."Lot No.");`
- **record_write** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3504` — `TempTrackingSpecification.DELETE;`
- **record_validation** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3505` — `ItemJnlLine2.TESTFIELD("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_validation** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3506` — `ItemJnlLine2.TESTFIELD("Lot No.",TempTrackingSpecification."Lot No.");`
- **error** — IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND
         ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))) THEN → IF (TempTrackingSpecification.FINDFIRST) ELSE → IF ((ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')) THEN → IF (NOT ItemJnlLine2.Correction) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3525` — `ERROR(Text011);`
- **record_write** — IF (TempSplitItemJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3532` — `TempSplitItemJnlLine.DELETE;`
- **exit** — IF (TempSplitItemJnlLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3533` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:3537` — `EXIT(FALSE);`

---

### Codeunit 396.GetNextNo3

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 396.GetNextNo → Codeunit 396.GetNextNo3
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
  - Evidence: `Codeunit396.txt:247` — `NoSeries.GET(NoSeriesCode);`
- **exit** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:251` — `EXIT('');`
- **record_filter** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:252` — `NoSeriesLine.SETRANGE("Starting Date");`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN → IF (NOT NoSeriesLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:254-256` — `ERROR(
              Text004,
              NoSeriesCode,SeriesDate);`
- **error** — IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) THEN → IF (NOT NoSeriesLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:257-259` — `ERROR(
            Text005,
            NoSeriesCode);`
- **exit** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:266` — `EXIT('');`
- **error** — IF (NoSeries."Date Order" AND (SeriesDate < NoSeriesLine."Last Date Used")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:267-269` — `ERROR(
          Text006,
          NoSeries.Code,NoSeriesLine."Last Date Used");`
- **exit** — IF (NoSeriesLine."Last No. Used" = '') THEN → IF (NoErrorsOrWarnings AND (NoSeriesLine."Starting No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:274` — `EXIT('');`
- **record_validation** — IF (NoSeriesLine."Last No. Used" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:275` — `NoSeriesLine.TESTFIELD("Starting No.");`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:286` — `EXIT('');`
- **error** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Last No. Used" > NoSeriesLine."Ending No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:287-289` — `ERROR(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **exit** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN → IF (NoErrorsOrWarnings) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:298` — `EXIT('');`
- **message** — IF ((NoSeriesLine."Ending No." <> '') AND
         (NoSeriesLine."Warning No." <> '') AND
         (NoSeriesLine."Last No. Used" >= NoSeriesLine."Warning No.") AND
         (NoSeriesCode <> WarningNoSeriesCode) AND
         (TryNoSeriesCode = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:300-302` — `MESSAGE(
          Text007,
          NoSeriesLine."Ending No.",NoSeriesCode);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:304` — `NoSeriesLine.VALIDATE(Open);`
- **record_write** — IF (ModifySeries) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:307` — `NoSeriesLine.MODIFY`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:310` — `EXIT(NoSeriesLine."Last No. Used");`

---

### Codeunit 396.TryGetNextNo

- Depth: 2
- Call path: Codeunit 7304.Code → Table 7311.SetUpNewLine → Codeunit 396.TryGetNextNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NoSeriesMgt.RUN) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit396.txt:319` — `EXIT(NoSeriesMgt.GetNextNo2);`

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 2
- Call path: Codeunit 7304.CreateTrackingSpecification → Table 7302.CheckDecreaseBinContent → Codeunit 5402.GetQtyPerUnitOfMeasure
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

### Codeunit 6500.RemoveItemTrkgFromReservEntry

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 6500.DeleteWhseItemTrkgLines → Codeunit 6500.RemoveItemTrkgFromReservEntry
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

### Codeunit 6500.SetWhseSerialLotNo

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 6500.SplitWhseJnlLine → Codeunit 6500.SetWhseSerialLotNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7302.CalcReservEntryQuantity

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CalcReservEntryQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 12 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1676-1679` — `WITH WhseJnlLine DO BEGIN
        ReservEntry.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1680` — `ReservEntry.SETRANGE("Source ID","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1681` — `ReservEntry.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1682` — `ReservEntry.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1683` — `ReservEntry.SETRANGE("Source Batch Name","Journal Batch Name");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1685` — `ReservEntry.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1686` — `ReservEntry.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1688` — `ReservEntry.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1689` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1691` — `ReservEntry.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1692` — `ReservEntry.SETRANGE("Lot No.","Lot No.");`
- **exit** — IF (ReservEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1694` — `EXIT(ReservEntry."Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1695` — `EXIT("Qty. (Base)");`

---

### Codeunit 7302.CheckAdjBinCode

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckAdjBinCode
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7309 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:527-529` — `WITH WhseJnlLine DO BEGIN
        IF "Entry Type" = "Entry Type"::Movement THEN
          EXIT;`
- **exit** — IF (NOT Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:533` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:535` — `WarehouseJournalTemplate.GET("Journal Template Name");`
- **exit** — IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:537` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:539` — `Location.TESTFIELD("Adjustment Bin Code");`
- **error** — IF (FieldCapTxt <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:549-554` — `ERROR(
            Text006,
            STRSUBSTNO('%1 = ''%2''',FieldCapTxt,Location."Adjustment Bin Code"),
            "Whse. Document Type",
            FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
            FIELDCAPTION("Line No."),"Line No.");`

---

### Codeunit 7302.CheckLotNo

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckLotNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1464` — `BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UOMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1465` — `BinContent.SETRANGE("Lot No. Filter",LotNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1466` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **record_validation** — IF (BinContent."Quantity (Base)" < ABS(QuantityBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1468-1469` — `BinContent.FIELDERROR(
          "Quantity (Base)",STRSUBSTNO(Text000,BinContent."Quantity (Base)" - ABS(QuantityBase)));`

---

### Codeunit 7302.CheckPutAwayAvailability

- Depth: 2
- Call path: Codeunit 7304.CheckBin → Table 7354.CheckIncreaseBin → Codeunit 7302.CheckPutAwayAvailability
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (ValueToPutAway <= ValueAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:939` — `EXIT;`
- **error** — IF (Prohibit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:941-944` — `ERROR(
          STRSUBSTNO(
            Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,
            CheckTableCaption,BinCode));`
- **error** — IF (NOT CONFIRM(
           STRSUBSTNO(
             Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,
             CheckTableCaption,BinCode) + STRSUBSTNO(Text002,CheckTableCaption),FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:951` — `ERROR(Text007);`

---

### Codeunit 7302.CheckSerialNo

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.CheckSerialNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1452` — `BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UOMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1453` — `BinContent.SETRANGE("Serial No. Filter",SerialNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1454` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **record_validation** — IF (BinContent."Quantity (Base)" < ABS(QuantityBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1456-1457` — `BinContent.FIELDERROR(
          "Quantity (Base)",STRSUBSTNO(Text000,ABS(QuantityBase) - 1));`

---

### Codeunit 7302.GetBin

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((Bin."Location Code" <> LocationCode) OR
         (Bin.Code <> BinCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1036` — `Bin.GET(LocationCode,BinCode);`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:1040` — `Bin.TESTFIELD("Zone Code");`

---

### Codeunit 7302.GetItem

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetItem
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

### Codeunit 7302.GetItemUnitOfMeasure

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7302.CalcCubageAndWeight → Codeunit 7302.GetItemUnitOfMeasure
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

---

### Codeunit 7302.GetLocation

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7302.CheckWhseJnlLine → Codeunit 7302.GetLocation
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

### Codeunit 7380.InsertTempItem

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7380.AddToTempItemSKUList → Codeunit 7380.InsertTempItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:482-484` — `WITH TempItem DO BEGIN
        IF GET(ItemNo) THEN
          EXIT;`

---

### Codeunit 7380.InsertTempSKU

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7380.AddToTempItemSKUList → Codeunit 7380.InsertTempSKU
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:494-496` — `WITH TempSKU DO BEGIN
        IF GET(LocationCode,ItemNo,VariantCode) THEN
          EXIT;`

---

### Codeunit 7380.SetHideValidationDialog

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7380.InitTempItemSKUList → Codeunit 7380.SetHideValidationDialog
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7380.UpdateItemPhysInvtCount

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7380.UpdateItemSKUListPhysInvtCount → Codeunit 7380.UpdateItemPhysInvtCount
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

### Codeunit 7380.UpdateSKUPhysInvtCount

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7380.UpdateItemSKUListPhysInvtCount → Codeunit 7380.UpdateSKUPhysInvtCount
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (NOT HideValidationDialog) THEN → IF (NOT CONFIRM(Text001,FALSE,TABLECAPTION)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:403` — `ERROR(Text002);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7380.txt:408` — `PhysInvtCount.TESTFIELD("Count Frequency per Year");`

---

### Codeunit 99000830.AdjustDateIfItemLedgerEntry

- Depth: 2
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.CreateEntry → Codeunit 99000830.AdjustDateIfItemLedgerEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | REF | 1 |

---

### Codeunit 99000830.CheckValidity

- Depth: 2
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.CreateEntry → Codeunit 99000830.CheckValidity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:483` — `EXIT;`
- **error** — IF (IsError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:511` — `ERROR(Text000);`

---

### Codeunit 99000830.SetupSplitReservEntry

- Depth: 2
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.CreateEntry → Codeunit 99000830.SetupSplitReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | REF | 2 |

**Source-level effects by branch**

- **record_validation** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:555` — `TempTrkgSpec1.VALIDATE("Quantity (Base)",NonReleasedQty);`
- **record_write** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:560` — `TempTrkgSpec1.INSERT;`
- **exit** — IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:564` — `EXIT;`
- **record_validation** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:575` — `TempTrkgSpec2.VALIDATE("Quantity (Base)",NonReleasedQty);`
- **record_write** — IF (NonReleasedQty <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:580` — `TempTrkgSpec2.INSERT;`

---

### Codeunit 99000830.SignFactor

- Depth: 2
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.CreateReservEntryFor → Codeunit 99000830.SignFactor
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

### Codeunit 99000830.SplitReservEntry

- Depth: 2
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.CreateEntry → Codeunit 99000830.SplitReservEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT TrackingSpecificationExists) THEN → IF (NOT FirstSplit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:723` — `EXIT(FALSE)`
- **exit** — IF (NOT TrackingSpecificationExists) THEN → IF (NOT FirstSplit) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:726` — `EXIT(TRUE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:729` — `SalesSetup.GET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:730` — `TempTrkgSpec1.RESET;`
- **exit** — IF (NOT TempTrkgSpec1.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:732` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:739` — `ReservEntry.VALIDATE("Quantity (Base)",TempTrkgSpec1."Quantity (Base)");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:742` — `TempTrkgSpec1.DELETE;`
- **record_lookup** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:745` — `TempTrkgSpec2.GET(TempTrkgSpec1."Entry No.");`
- **record_validation** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:751` — `ReservEntry2.VALIDATE("Quantity (Base)",TempTrkgSpec2."Quantity (Base)");`
- **record_write** — IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:756` — `TempTrkgSpec2.DELETE;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000830.txt:759` — `EXIT(TRUE);`

---

### Codeunit 99000845.CollectTrackingSpecification

- Depth: 2
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.CreateEntry → Codeunit 99000845.CollectTrackingSpecification
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2767` — `TempTrackingSpecification.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2768` — `TargetTrackingSpecification.RESET;`
- **exit** — IF (NOT TempTrackingSpecification.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2771` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2775` — `TargetTrackingSpecification.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2778` — `TempTrackingSpecification.DELETEALL;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2780` — `EXIT(TRUE);`

---

### Codeunit 99000845.MakeRoomForReservation

- Depth: 2
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.CreateEntry → Codeunit 99000845.MakeRoomForReservation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.ClearApplFromToItemEntry

- Depth: 2
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.CreateEntry → Table 337.ClearApplFromToItemEntry
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.UpdateItemTracking

- Depth: 2
- Call path: Codeunit 7304.CreateItemJnlLine → Codeunit 99000830.CreateEntry → Table 337.UpdateItemTracking
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7302.CalcQtyAvailToTake

- Depth: 2
- Call path: Codeunit 7304.CreateTrackingSpecification → Table 7302.CheckDecreaseBinContent → Table 7302.CalcQtyAvailToTake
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

### Table 7302.CheckIncreaseBinContent

- Depth: 2
- Call path: Codeunit 7304.Code → Codeunit 7302.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ("Bin Code" = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:655` — `EXIT;`
- **exit** — IF (NOT CheckWhseClass(IgnoreError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:658` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7302.txt:693` — `EXIT(TRUE);`

---

### Table 7302.GetItem

- Depth: 2
- Call path: Codeunit 7304.CreateTrackingSpecification → Table 7302.CheckDecreaseBinContent → Table 7302.GetItem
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
  - Evidence: `Table7302.txt:745` — `EXIT;`
- **record_lookup** — IF (ItemNo = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7302.txt:750` — `Item.GET(ItemNo);`

---

### Table 7302.GetLocation

- Depth: 2
- Call path: Codeunit 7304.CreateTrackingSpecification → Table 7302.CheckDecreaseBinContent → Table 7302.GetLocation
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
  - Evidence: `Table7302.txt:728` — `Location.GET(LocationCode);`

---

### Table 7311.SetUpAdjustmentBin

- Depth: 2
- Call path: Codeunit 7304.Code → Table 7311.SetUpNewLine → Table 7311.SetUpAdjustmentBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 7309 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7311.txt:548` — `WhseJnlTemplate.GET("Journal Template Name");`
- **exit** — IF (WhseJnlTemplate.Type <> WhseJnlTemplate.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table7311.txt:550` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7311.txt:552` — `Location.GET("Location Code");`

---

### Table 7354.CalcCubageAndWeight

- Depth: 2
- Call path: Codeunit 7304.CheckBin → Table 7354.CheckIncreaseBin → Table 7354.CalcCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7354.CheckWhseClass

- Depth: 2
- Call path: Codeunit 7304.CheckBin → Table 7354.CheckIncreaseBin → Table 7354.CheckWhseClass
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
  - Evidence: `Table7354.txt:422` — `EXIT("Warehouse Class Code" = ProductGroup."Warehouse Class Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table7354.txt:424` — `EXIT(TRUE);`

---

### Table 7354.GetLocation

- Depth: 2
- Call path: Codeunit 7304.CheckBin → Table 7354.CheckIncreaseBin → Table 7354.GetLocation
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
  - Evidence: `Table7354.txt:539` — `Location.GET(LocationCode);`

---

## 4. Condition-to-data lineage

### Codeunit 7304.CheckBin

IF condition: FIND('-')
- Source: Codeunit7304.txt:379
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7304.CheckItemAvailability

IF condition: WhseJnlLine.FINDSET
- Source: Codeunit7304.txt:487
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseJnlLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSKU.FINDSET
- Source: Codeunit7304.txt:493
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseJnlLine.FINDSET) = True
    - Unresolved incoming values: TempSKU.FINDSET
  - Incoming path 2: IF (WhseJnlLine.FINDSET) = False
    - Unresolved incoming values: TempSKU.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseJnlLineQty < 0
- Source: Codeunit7304.txt:496
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseJnlLine.FINDSET) = True -> IF (TempSKU.FINDSET) = True
    - Unresolved incoming values: WhseJnlLineQty
  - Incoming path 2: IF (WhseJnlLine.FINDSET) = False -> IF (TempSKU.FINDSET) = True
    - Unresolved incoming values: WhseJnlLineQty
  - Incoming path 3: IF (WhseJnlLine.FINDSET) = True -> IF (TempSKU.FINDSET) = False
    - Unresolved incoming values: WhseJnlLineQty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservedQtyOnInventory > 0) AND ((QtyOnWarehouseEntries - ReservedQtyOnInventory) < ABS(WhseJnlLineQty))
- Source: Codeunit7304.txt:499
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseJnlLine.FINDSET) = True -> IF (TempSKU.FINDSET) = True -> IF (WhseJnlLineQty < 0) = True
    - QtyOnWarehouseEntries := CalcQtyOnWarehouseEntry(TempSKU."Item No.",TempSKU."Location Code",TempSKU."Variant Code") (source line 498)
      - Upstream TempSKU."Item No." has no tracked assignment on this path
      - Upstream TempSKU."Location Code" has no tracked assignment on this path
    - Unresolved incoming values: ReservedQtyOnInventory, WhseJnlLineQty
  - Incoming path 2: IF (WhseJnlLine.FINDSET) = False -> IF (TempSKU.FINDSET) = True -> IF (WhseJnlLineQty < 0) = True
    - QtyOnWarehouseEntries := CalcQtyOnWarehouseEntry(TempSKU."Item No.",TempSKU."Location Code",TempSKU."Variant Code") (source line 498)
      - Upstream TempSKU."Item No." has no tracked assignment on this path
      - Upstream TempSKU."Location Code" has no tracked assignment on this path
    - Unresolved incoming values: ReservedQtyOnInventory, WhseJnlLineQty
  - Incoming path 3: IF (WhseJnlLine.FINDSET) = True -> IF (TempSKU.FINDSET) = False -> IF (WhseJnlLineQty < 0) = True
    - QtyOnWarehouseEntries := CalcQtyOnWarehouseEntry(TempSKU."Item No.",TempSKU."Location Code",TempSKU."Variant Code") (source line 498)
      - Upstream TempSKU."Item No." has no tracked assignment on this path
      - Upstream TempSKU."Location Code" has no tracked assignment on this path
    - Unresolved incoming values: ReservedQtyOnInventory, WhseJnlLineQty
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(                    Text007,FALSE,TempSKU.FIELDCAPTION("Item No."),TempSKU."Item No.",TempSKU.FIELDCAPTION("Location Code"),                    TempSKU."Location Code",TempSKU.FIELDCAPTION("Variant Code"),TempSKU."Variant Code")
- Source: Codeunit7304.txt:500
- Table field references:
  - TempSKU -> Table 5700 (Stockkeeping Unit).Item No. [Field 1, Code20]
  - TempSKU -> Table 5700 (Stockkeeping Unit).Location Code [Field 3, Code10]
  - TempSKU -> Table 5700 (Stockkeeping Unit).Variant Code [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseJnlLine.FINDSET) = True -> IF (TempSKU.FINDSET) = True -> IF (WhseJnlLineQty < 0) = True -> IF ((ReservedQtyOnInventory > 0) AND ((QtyOnWarehouseEntries - ReservedQtyOnInventory) < ABS(WhseJnlLin…) = True
    - Unresolved incoming values: Text007, TempSKU."Location Code", TempSKU."Variant Code"
  - Incoming path 2: IF (WhseJnlLine.FINDSET) = False -> IF (TempSKU.FINDSET) = True -> IF (WhseJnlLineQty < 0) = True -> IF ((ReservedQtyOnInventory > 0) AND ((QtyOnWarehouseEntries - ReservedQtyOnInventory) < ABS(WhseJnlLin…) = True
    - Unresolved incoming values: Text007, TempSKU."Location Code", TempSKU."Variant Code"
  - Incoming path 3: IF (WhseJnlLine.FINDSET) = True -> IF (TempSKU.FINDSET) = False -> IF (WhseJnlLineQty < 0) = True -> IF ((ReservedQtyOnInventory > 0) AND ((QtyOnWarehouseEntries - ReservedQtyOnInventory) < ABS(WhseJnlLin…) = True
    - Unresolved incoming values: Text007, TempSKU."Location Code", TempSKU."Variant Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7304.Code

IF condition: STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)
- Source: Codeunit7304.txt:77
- Table field references:
  - WhseJnlBatch -> Table 7310 (Warehouse Journal Batch).Name [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseJnlBatch.Name
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FIND('=><')
- Source: Codeunit7304.txt:84
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = True
  - Incoming path 2: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]
- Source: Codeunit7304.txt:106
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = True -> IF (NOT FIND('=><')) = True
  - Incoming path 2: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = False -> IF (NOT FIND('=><')) = True
  - Incoming path 3: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = True -> IF (NOT FIND('=><')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]
- Source: Codeunit7304.txt:108
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = True -> IF (NOT FIND('=><')) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
  - Incoming path 2: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = False -> IF (NOT FIND('=><')) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
  - Incoming path 3: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = True -> IF (NOT FIND('=><')) = False -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired OR WhseLNRequired
- Source: Codeunit7304.txt:112
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = True -> IF (NOT FIND('=><')) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - WhseSNRequired := FALSE (source line 111)
    - WhseLNRequired := FALSE (source line 111)
  - Incoming path 2: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = False -> IF (NOT FIND('=><')) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - WhseSNRequired := FALSE (source line 111)
    - WhseLNRequired := FALSE (source line 111)
  - Incoming path 3: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = True -> IF (NOT FIND('=><')) = False -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - WhseSNRequired := FALSE (source line 111)
    - WhseLNRequired := FALSE (source line 111)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: Codeunit7304.txt:113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = True -> IF (NOT FIND('=><')) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True
    - WhseSNRequired := FALSE (source line 111)
  - Incoming path 2: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = False -> IF (NOT FIND('=><')) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True
    - WhseSNRequired := FALSE (source line 111)
  - Incoming path 3: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = True -> IF (NOT FIND('=><')) = False -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True
    - WhseSNRequired := FALSE (source line 111)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseJnlTemplate.Type <> WhseJnlTemplate.Type::"Physical Inventory"
- Source: Codeunit7304.txt:115
- Table field references:
  - WhseJnlTemplate -> Table 7309 (Warehouse Journal Template).Type [Field 9, Option]
- Option member: Type::Physical Inventory - resolved; allowed values: Item, Physical Inventory, Reclassification
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = True -> IF (NOT FIND('=><')) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseJnlTemplate.Type
  - Incoming path 2: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = False -> IF (NOT FIND('=><')) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseJnlTemplate.Type
  - Incoming path 3: IF (STRLEN(INCSTR(WhseJnlBatch.Name)) > MAXSTRLEN(WhseJnlBatch.Name)) = True -> IF (NOT FIND('=><')) = False -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseJnlTemplate.Type
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: Codeunit7304.txt:118
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FIND('=><')) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseJnlTemplate.Type <> WhseJnlTemplate.Type::"Physical Inventory") = False
    - Unresolved incoming values: WhseSNRequired
  - Incoming path 2: IF (NOT FIND('=><')) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseJnlTemplate.Type <> WhseJnlTemplate.Type::"Physical Inventory") = False
    - Unresolved incoming values: WhseSNRequired
  - Incoming path 3: IF (NOT FIND('=><')) = False -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseJnlTemplate.Type <> WhseJnlTemplate.Type::"Physical Inventory") = False
    - Unresolved incoming values: WhseSNRequired
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLNRequired
- Source: Codeunit7304.txt:120
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseJnlTemplate.Type <> WhseJnlTemplate.Type::"Physical Inventory") = False -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseLNRequired
  - Incoming path 2: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseJnlTemplate.Type <> WhseJnlTemplate.Type::"Physical Inventory") = False -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseLNRequired
  - Incoming path 3: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (WhseSNRequired OR WhseLNRequired) = True -> IF (WhseSNRequired) = True -> IF (WhseJnlTemplate.Type <> WhseJnlTemplate.Type::"Physical Inventory") = False -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseLNRequired
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NEXT = 0
- Source: Codeunit7304.txt:125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: NEXT
  - Incoming path 2: CASE 
    - Unresolved incoming values: NEXT
  - Incoming path 3: CASE 
    - Unresolved incoming values: NEXT
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseEntry.FINDLAST
- Source: Codeunit7304.txt:134
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NEXT = 0) = True -> CASE 
    - Unresolved incoming values: WhseEntry.FINDLAST
  - Incoming path 2: CASE  -> IF (NEXT = 0) = True -> CASE 
    - Unresolved incoming values: WhseEntry.FINDLAST
  - Incoming path 3: CASE  -> IF (NEXT = 0) = True -> CASE 
    - Unresolved incoming values: WhseEntry.FINDLAST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseReg.FINDLAST
- Source: Codeunit7304.txt:136
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NEXT = 0) = True -> CASE  -> IF (WhseEntry.FINDLAST) = True -> CASE 
    - Unresolved incoming values: WhseReg.FINDLAST
  - Incoming path 2: CASE  -> IF (NEXT = 0) = True -> CASE  -> IF (WhseEntry.FINDLAST) = True -> CASE 
    - Unresolved incoming values: WhseReg.FINDLAST
  - Incoming path 3: CASE  -> IF (NEXT = 0) = True -> CASE  -> IF (WhseEntry.FINDLAST) = True -> CASE 
    - Unresolved incoming values: WhseReg.FINDLAST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EmptyLine
- Source: Codeunit7304.txt:156
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NEXT = 0) = True -> CASE  -> IF (WhseEntry.FINDLAST) = True -> CASE  -> IF (WhseReg.FINDLAST) = True -> CASE 
    - Unresolved incoming values: EmptyLine
  - Incoming path 2: IF (NEXT = 0) = True -> CASE  -> IF (WhseEntry.FINDLAST) = True -> CASE  -> IF (WhseReg.FINDLAST) = True -> CASE 
    - Unresolved incoming values: EmptyLine
  - Incoming path 3: IF (NEXT = 0) = True -> CASE  -> IF (WhseEntry.FINDLAST) = True -> CASE  -> IF (WhseReg.FINDLAST) = True -> CASE 
    - Unresolved incoming values: EmptyLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Registering No. Series" = ''
- Source: Codeunit7304.txt:158
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseEntry.FINDLAST) = True -> CASE  -> IF (WhseReg.FINDLAST) = True -> CASE  -> IF (NOT EmptyLine) = True -> CASE 
  - Incoming path 2: IF (WhseEntry.FINDLAST) = True -> CASE  -> IF (WhseReg.FINDLAST) = True -> CASE  -> IF (NOT EmptyLine) = True -> CASE 
  - Incoming path 3: IF (WhseEntry.FINDLAST) = True -> CASE  -> IF (WhseReg.FINDLAST) = True -> CASE  -> IF (NOT EmptyLine) = True -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT EmptyLine
- Source: Codeunit7304.txt:161
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (WhseReg.FINDLAST) = True -> CASE  -> IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False
    - Unresolved incoming values: EmptyLine
  - Incoming path 2: CASE  -> IF (WhseReg.FINDLAST) = True -> CASE  -> IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False
    - Unresolved incoming values: EmptyLine
  - Incoming path 3: CASE  -> IF (WhseReg.FINDLAST) = True -> CASE  -> IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False
    - Unresolved incoming values: EmptyLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Whse. Document No." = LastDocNo
- Source: Codeunit7304.txt:162
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseReg.FINDLAST) = True -> CASE  -> IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False -> IF (NOT EmptyLine) = True
    - Unresolved incoming values: LastDocNo
  - Incoming path 2: IF (WhseReg.FINDLAST) = True -> CASE  -> IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False -> IF (NOT EmptyLine) = True
    - Unresolved incoming values: LastDocNo
  - Incoming path 3: IF (WhseReg.FINDLAST) = True -> CASE  -> IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False -> IF (NOT EmptyLine) = True
    - Unresolved incoming values: LastDocNo
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeries.GET("Registering No. Series")
- Source: Codeunit7304.txt:165
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False -> IF (NOT EmptyLine) = True -> IF ("Whse. Document No." = LastDocNo) = False
  - Incoming path 2: CASE  -> IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False -> IF (NOT EmptyLine) = True -> IF ("Whse. Document No." = LastDocNo) = False
  - Incoming path 3: CASE  -> IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False -> IF (NOT EmptyLine) = True -> IF ("Whse. Document No." = LastDocNo) = False
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoOfRegisteringNoSeries > ARRAYLEN(NoSeriesMgt2)
- Source: Codeunit7304.txt:167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False -> IF (NOT EmptyLine) = True -> IF ("Whse. Document No." = LastDocNo) = False -> IF (NOT NoSeries.GET("Registering No. Series")) = True
    - NoOfRegisteringNoSeries := NoOfRegisteringNoSeries + 1 (source line 166)
      - Depends on NoOfRegisteringNoSeries assigned NoOfRegisteringNoSeries + 1 at line 166
    - Unresolved incoming values: NoSeriesMgt2
  - Incoming path 2: IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False -> IF (NOT EmptyLine) = True -> IF ("Whse. Document No." = LastDocNo) = False -> IF (NOT NoSeries.GET("Registering No. Series")) = True
    - NoOfRegisteringNoSeries := NoOfRegisteringNoSeries + 1 (source line 166)
      - Depends on NoOfRegisteringNoSeries assigned NoOfRegisteringNoSeries + 1 at line 166
    - Unresolved incoming values: NoSeriesMgt2
  - Incoming path 3: IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = False -> IF (NOT EmptyLine) = True -> IF ("Whse. Document No." = LastDocNo) = False -> IF (NOT NoSeries.GET("Registering No. Series")) = True
    - NoOfRegisteringNoSeries := NoOfRegisteringNoSeries + 1 (source line 166)
      - Depends on NoOfRegisteringNoSeries assigned NoOfRegisteringNoSeries + 1 at line 166
    - Unresolved incoming values: NoSeriesMgt2
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity < 0
- Source: Codeunit7304.txt:187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseReg.FINDLAST) = True -> CASE  -> IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = True -> CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (WhseReg.FINDLAST) = True -> CASE  -> IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = True -> CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Quantity
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempWhseJnlLine2.FIND('-')
- Source: Codeunit7304.txt:192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT EmptyLine) = True -> CASE  -> IF ("Registering No. Series" = '') = True -> CASE  -> IF (Quantity < 0) = True -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsReclass("Journal Template Name")
- Source: Codeunit7304.txt:197
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE  -> IF (TempWhseJnlLine2.FIND('-')) = True -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CreateItemJnlLine(WhseJnlLine,ItemJnlLine)
- Source: Codeunit7304.txt:198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (IsReclass("Journal Template Name")) = True
    - Unresolved incoming values: WhseJnlLine, ItemJnlLine
  - Incoming path 2: CASE  -> CASE  -> IF (IsReclass("Journal Template Name")) = True
    - Unresolved incoming values: WhseJnlLine, ItemJnlLine
  - Incoming path 3: CASE  -> CASE  -> IF (TempWhseJnlLine2.FIND('-')) = True -> CASE  -> IF (IsReclass("Journal Template Name")) = True
    - Unresolved incoming values: WhseJnlLine, ItemJnlLine
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsPhysInvtCount(WhseJnlTemplate,"Phys Invt Counting Period Code","Phys Invt Counting Period Type")
- Source: Codeunit7304.txt:201
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: WhseJnlTemplate
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: WhseJnlTemplate
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: WhseJnlTemplate
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT PhysInvtCount
- Source: Codeunit7304.txt:202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (IsPhysInvtCount(WhseJnlTemplate,"Phys Invt Counting Period Code","Phys Invt Counting Period Type")) = True
    - Unresolved incoming values: PhysInvtCount
  - Incoming path 2: CASE  -> CASE  -> IF (IsPhysInvtCount(WhseJnlTemplate,"Phys Invt Counting Period Code","Phys Invt Counting Period Type")) = True
    - Unresolved incoming values: PhysInvtCount
  - Incoming path 3: CASE  -> CASE  -> CASE  -> IF (IsPhysInvtCount(WhseJnlTemplate,"Phys Invt Counting Period Code","Phys Invt Counting Period Type")) = True
    - Unresolved incoming values: PhysInvtCount
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseReg.FINDLAST OR (WhseReg."No." <> WhseRegNo)
- Source: Codeunit7304.txt:211
- Table field references:
  - WhseReg -> Table 7313 (Warehouse Register).No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: WhseReg."No.", WhseRegNo
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: WhseReg."No.", WhseRegNo
  - Incoming path 3: CASE  -> CASE  -> CASE 
    - Unresolved incoming values: WhseReg."No.", WhseRegNo
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseRegNo <> 0
- Source: Codeunit7304.txt:218
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT WhseReg.FINDLAST OR (WhseReg."No." <> WhseRegNo)) = True -> CASE 
    - WhseRegNo := 0 (source line 212)
  - Incoming path 2: CASE  -> CASE 
    - WhseRegNo := 0 (source line 212)
  - Incoming path 3: CASE  -> CASE 
    - WhseRegNo := 0 (source line 212)
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseJnlLine2.FINDLAST
- Source: Codeunit7304.txt:222
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT WhseReg.FINDLAST OR (WhseReg."No." <> WhseRegNo)) = True -> CASE  -> IF (WhseRegNo <> 0) = True
    - Unresolved incoming values: WhseJnlLine2.FINDLAST
  - Incoming path 2: CASE  -> CASE  -> IF (WhseRegNo <> 0) = True
    - Unresolved incoming values: WhseJnlLine2.FINDLAST
  - Incoming path 3: CASE  -> CASE  -> IF (WhseRegNo <> 0) = True
    - Unresolved incoming values: WhseJnlLine2.FINDLAST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FIND('-')
- Source: Codeunit7304.txt:224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE  -> IF (WhseRegNo <> 0) = True -> IF (WhseJnlLine2.FINDLAST) = True -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseJnlLine3.FINDLAST
- Source: Codeunit7304.txt:236
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (FIND('-')) = True -> CASE 
    - Unresolved incoming values: WhseJnlLine3.FINDLAST
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: WhseJnlLine3.FINDLAST
  - Incoming path 3: CASE  -> CASE  -> IF (FIND('-')) = True -> CASE 
    - Unresolved incoming values: WhseJnlLine3.FINDLAST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: INCSTR("Journal Batch Name") <> ''
- Source: Codeunit7304.txt:237
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (FIND('-')) = True -> CASE  -> IF (NOT WhseJnlLine3.FINDLAST) = True
  - Incoming path 2: CASE  -> CASE  -> IF (NOT WhseJnlLine3.FINDLAST) = True
  - Incoming path 3: CASE  -> CASE  -> IF (FIND('-')) = True -> CASE  -> IF (NOT WhseJnlLine3.FINDLAST) = True
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseJnlBatch.INSERT
- Source: Codeunit7304.txt:240
- Table field references:
  - WhseJnlBatch.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (FIND('-')) = True -> CASE  -> IF (NOT WhseJnlLine3.FINDLAST) = True -> IF (INCSTR("Journal Batch Name") <> '') = True
    - Unresolved incoming values: WhseJnlBatch.INSERT
  - Incoming path 2: CASE  -> CASE  -> IF (NOT WhseJnlLine3.FINDLAST) = True -> IF (INCSTR("Journal Batch Name") <> '') = True
    - Unresolved incoming values: WhseJnlBatch.INSERT
  - Incoming path 3: CASE  -> CASE  -> IF (FIND('-')) = True -> CASE  -> IF (NOT WhseJnlLine3.FINDLAST) = True -> IF (INCSTR("Journal Batch Name") <> '') = True
    - Unresolved incoming values: WhseJnlBatch.INSERT
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseJnlBatch."No. Series" = '') AND NOT WhseJnlLine3.FINDLAST
- Source: Codeunit7304.txt:245
- Table field references:
  - WhseJnlBatch -> Table 7310 (Warehouse Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: WhseJnlBatch."No. Series", WhseJnlLine3.FINDLAST
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: WhseJnlBatch."No. Series", WhseJnlLine3.FINDLAST
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: WhseJnlBatch."No. Series", WhseJnlLine3.FINDLAST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseJnlBatch."No. Series" <> ''
- Source: Codeunit7304.txt:256
- Table field references:
  - WhseJnlBatch -> Table 7310 (Warehouse Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: WhseJnlBatch."No. Series"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: WhseJnlBatch."No. Series"
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: WhseJnlBatch."No. Series"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoSeries.FIND('-')
- Source: Codeunit7304.txt:258
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PhysInvtCount
- Source: Codeunit7304.txt:264
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: PhysInvtCount
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: PhysInvtCount
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: PhysInvtCount
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7304.CreateItemJnlLine

IF condition: WhseItemTrkgLine.FINDSET
- Source: Codeunit7304.txt:409
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseItemTrkgLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToHandleBase <> 0
- Source: Codeunit7304.txt:447
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLine.FINDSET) = True
    - Unresolved incoming values: QtyToHandleBase
  - Incoming path 2: IF (WhseItemTrkgLine.FINDSET) = False
    - Unresolved incoming values: QtyToHandleBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Owner <> ''
- Source: Codeunit7304.txt:454
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLine.FINDSET) = True -> IF (QtyToHandleBase <> 0) = True
    - Unresolved incoming values: Owner
  - Incoming path 2: IF (WhseItemTrkgLine.FINDSET) = False -> IF (QtyToHandleBase <> 0) = True
    - Unresolved incoming values: Owner
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7304.CreateTrackingSpecification

IF condition: (WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity < 0)
- Source: Codeunit7304.txt:282
- Table field references:
  - WhseJnlLine -> Table 7311 (Warehouse Journal Line).Entry Type [Field 55, Option]
  - WhseJnlLine -> Table 7311 (Warehouse Journal Line).Quantity [Field 10, Decimal]
- Option member: Entry Type::Movement - unverified; allowed values: Negative Adjmt., Positive Adjmt., Movemen
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseJnlLine."Entry Type", WhseJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")
- Source: Codeunit7304.txt:298
- Table field references:
  - WhseItemTrkgLine.Qty. to Handle (Base) Qty. (Absolute, Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True
    - Unresolved incoming values: WhseItemTrkgLine."Qty. to Handle (Base)", WhseJnlLine."Qty. (Absolute, Base)"
  - Incoming path 2: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = False
    - Unresolved incoming values: WhseItemTrkgLine."Qty. to Handle (Base)", WhseJnlLine."Qty. (Absolute, Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FIND('-')
- Source: Codeunit7304.txt:301
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True
  - Incoming path 2: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = False -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True
  - Incoming path 3: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: Codeunit7304.txt:304
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True -> IF (WhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: WhseSNRequired
  - Incoming path 2: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = False -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True -> IF (WhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: WhseSNRequired
  - Incoming path 3: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = False -> IF (WhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: WhseSNRequired
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLNRequired
- Source: Codeunit7304.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseLNRequired
  - Incoming path 2: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = False -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseLNRequired
  - Incoming path 3: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = False -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True
    - Unresolved incoming values: WhseLNRequired
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity < 0)
- Source: Codeunit7304.txt:310
- Table field references:
  - WhseJnlLine -> Table 7311 (Warehouse Journal Line).Entry Type [Field 55, Option]
  - WhseJnlLine -> Table 7311 (Warehouse Journal Line).Quantity [Field 10, Decimal]
- Option member: Entry Type::Movement - unverified; allowed values: Negative Adjmt., Positive Adjmt., Movemen
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True -> IF (WhseLNRequired) = True
    - Unresolved incoming values: WhseJnlLine."Entry Type", WhseJnlLine.Quantity
  - Incoming path 2: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = False -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True -> IF (WhseLNRequired) = True
    - Unresolved incoming values: WhseJnlLine."Entry Type", WhseJnlLine.Quantity
  - Incoming path 3: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = False -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True -> IF (WhseLNRequired) = True
    - Unresolved incoming values: WhseJnlLine."Entry Type", WhseJnlLine.Quantity
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FIND('-')
- Source: Codeunit7304.txt:313
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True -> IF (WhseLNRequired) = True -> IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True
  - Incoming path 2: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = False -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True -> IF (WhseLNRequired) = True -> IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True
  - Incoming path 3: IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = False -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True -> IF (WhseLNRequired) = True -> IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine."Quantity (Base)" > BinContent."Quantity (Base)"
- Source: Codeunit7304.txt:318
- Table field references:
  - WhseItemTrkgLine.Quantity (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True -> IF (WhseLNRequired) = True -> IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", BinContent."Quantity (Base)"
  - Incoming path 2: IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = True -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True -> IF (WhseLNRequired) = True -> IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", BinContent."Quantity (Base)"
  - Incoming path 3: IF (WhseItemTrkgLine."Qty. to Handle (Base)" <> ABS(WhseJnlLine."Qty. (Absolute, Base)")) = False -> IF (WhseItemTrkgLine.FIND('-')) = True -> IF (WhseSNRequired) = True -> IF (WhseLNRequired) = True -> IF ((WhseJnlLine."Entry Type" = WhseJnlLine."Entry Type"::Movement) OR          (WhseJnlLine.Quantity <…) = True -> IF (WhseItemTrkgLine.FIND('-')) = True
    - Unresolved incoming values: WhseItemTrkgLine."Quantity (Base)", BinContent."Quantity (Base)"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseItemTrkgLine.FIND('-')
- Source: Codeunit7304.txt:322
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                ("From Bin Code" <> Location."Adjustment Bin Code") AND                Location."Directed Put-away and Pick"
- Source: Codeunit7304.txt:331
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (WhseItemTrkgLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> IF (WhseItemTrkgLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 3: CASE  -> IF (WhseItemTrkgLine.FIND('-')) = True -> CASE 
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7304.UpdateTempBinContentBuffer

IF condition: Increase
- Source: Codeunit7304.txt:358
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Increase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.RunWithCheck

IF condition: NOT PostItemJnlLine
- Source: Codeunit22.txt:137
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostItemJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.SaveNoSeries

IF condition: LastNoSeriesLine."Series Code" <> ''
- Source: Codeunit396.txt:335
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LastNoSeriesLine."Series Code"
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

### Codeunit 7302.CalcCubageAndWeight

IF condition: ItemNo <> ''
- Source: Codeunit7302.txt:806
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckWhseJnlLine

IF condition: SourceJnl = SourceJnl::WhseJnl
- Source: Codeunit7302.txt:357
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.GET(Item."Item Tracking Code")
- Source: Codeunit7302.txt:360
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN Specific Tracking" AND              ("From Bin Code" <> Location."Adjustment Bin Code") AND              (((Location."Adjustment Bin Code" …
- Source: Codeunit7302.txt:361
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot Specific Tracking" AND              ("From Bin Code" <> Location."Adjustment Bin Code") AND              (((Location."Adjustment Bin Code" <>…
- Source: Codeunit7302.txt:374
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False
    - Unresolved incoming values: ItemTrackingCode."Lot Specific Tracking", Location."Adjustment Bin Code"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]
- Source: Codeunit7302.txt:388
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceJnl = SourceJnl::" "
- Source: Codeunit7302.txt:389
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick" AND ("To Zone Code" = '')
- Source: Codeunit7302.txt:390
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "To Bin Code" = ''
- Source: Codeunit7302.txt:396
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Movement) OR ToTransfer
- Source: Codeunit7302.txt:403
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:404
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]
- Source: Codeunit7302.txt:408
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - Incoming path 2: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - Incoming path 3: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceJnl = SourceJnl::" "
- Source: Codeunit7302.txt:409
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 2: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - Incoming path 3: IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True
    - Unresolved incoming values: SourceJnl
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick" AND ("From Zone Code" = '')
- Source: Codeunit7302.txt:410
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Bin Code" = ''
- Source: Codeunit7302.txt:416
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer
- Source: Codeunit7302.txt:423
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False
    - Unresolved incoming values: ToTransfer
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:424
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True -> IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = False -> IF (("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceJnl
- Source: Codeunit7302.txt:430
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:433
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl)
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:443
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(                      "Location Code","To Bin Code",                      "Item No.","Variant Code","Unit of Measure Code")
- Source: Codeunit7302.txt:447
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Reference Document" = "Reference Document"::"Posted Rcpt.") OR                      ("Reference Document" = "Reference Document"::"Posted Rtrn. Rcpt.") OR                      ("Reference Document" = "Reference Document"::"Posted T. Rece…
- Source: Codeunit7302.txt:451
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True -> IF (BinContent.GET(                      "Location Code","To Bin Code",                      "Item No."…) = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True -> IF (BinContent.GET(                      "Location Code","To Bin Code",                      "Item No."…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:468
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl)
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:477
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(                      "Location Code","To Bin Code",                      "Item No.","Variant Code","Unit of Measure Code")
- Source: Codeunit7302.txt:480
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True -> IF (("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = False -> IF (("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:494
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl)
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: Codeunit7302.txt:499
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True
    - WhseSNRequired := FALSE (source line 498)
    - WhseLNRequired := FALSE (source line 498)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:506
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
  - Incoming path 3: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAbsBase <> "Qty. (Absolute, Base)"
- Source: Codeunit7302.txt:515
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - Incoming path 2: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - Incoming path 3: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7380.AddToTempItemSKUList

CASE condition: PhysInvtCountingPeriodType
- Source: Codeunit7380.txt:472
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.CreateEntry

IF condition: Status < Status::Surplus
- Source: Codeunit99000830.txt:46
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InsertReservEntry."Quantity (Base)" = 0
- Source: Codeunit99000830.txt:47
- Table field references:
  - InsertReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True
    - Unresolved incoming values: InsertReservEntry."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)
- Source: Codeunit99000830.txt:64
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
  - ReservEntry -> Table 337 (Reservation Entry).Quantity [Field 30, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)", ReservEntry.Quantity
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False
    - Unresolved incoming values: ReservEntry."Quantity (Base)", ReservEntry.Quantity
  - Incoming path 3: IF (Status < Status::Surplus) = False
    - Unresolved incoming values: ReservEntry."Quantity (Base)", ReservEntry.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT QtyToHandleAndInvoiceIsSet
- Source: Codeunit99000830.txt:66
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status < Status::Surplus
- Source: Codeunit99000830.txt:71
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT QtyToHandleAndInvoiceIsSet
- Source: Codeunit99000830.txt:89
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True
    - Unresolved incoming values: QtyToHandleAndInvoiceIsSet
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Reservation
- Source: Codeunit99000830.txt:96
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF (Status < Status::Surplus) = True -> IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True
    - Unresolved incoming values: Status
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferredFromEntryNo = 0
- Source: Codeunit99000830.txt:97
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InsertReservEntry."Quantity (Base)" = 0) = True -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 2: IF (InsertReservEntry."Quantity (Base)" = 0) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 3: IF (Status < Status::Surplus) = False -> IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status = Status::Reservation
- Source: Codeunit99000830.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True
    - Unresolved incoming values: Status
  - Incoming path 2: IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True
    - Unresolved incoming values: Status
  - Incoming path 3: IF ((ReservEntry."Quantity (Base)" <> 0) AND (ReservEntry.Quantity = 0)) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True
    - Unresolved incoming values: Status
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferredFromEntryNo = 0
- Source: Codeunit99000830.txt:111
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 2: IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - Incoming path 3: IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status < Status::Surplus) = True -> IF (NOT QtyToHandleAndInvoiceIsSet) = True -> IF (Status = Status::Reservation) = True -> IF (TransferredFromEntryNo = 0) = True -> IF (Status = Status::Reservation) = True
    - Unresolved incoming values: TransferredFromEntryNo
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecificationExists
- Source: Codeunit99000830.txt:117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - Incoming path 2: CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - Incoming path 3: CASE  -> CASE 
    - TrackingSpecificationExists := TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) (source line 113)
      - Depends on TrackingSpecificationExists assigned TrackingSpecificationExists OR             ReservMgt.CollectTrackingSpecification(TempTrkgSpec1) at line 113
      - Upstream TempTrkgSpec1 has no tracked assignment on this path
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Status < Status::Surplus
- Source: Codeunit99000830.txt:125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TrackingSpecificationExists) = True -> CASE 
    - Unresolved incoming values: Status
  - Incoming path 2: CASE 
    - Unresolved incoming values: Status
  - Incoming path 3: CASE 
    - Unresolved incoming values: Status
  - 81 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.CheckDecreaseBinContent

IF condition: "Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]
- Source: Table7302.txt:605
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = Location."Adjustment Bin Code"
- Source: Table7302.txt:609
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Allow Breakbulk"
- Source: Table7302.txt:622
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
- Source: Table7302.txt:631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 630)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 630)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False -> IF (Location."Allow Breakbulk") = True
    - QtyAvailToPickBase := CalcQtyAvailToTake(DecreaseQtyBase) (source line 630)
      - Upstream DecreaseQtyBase has no tracked assignment on this path
    - Unresolved incoming values: QtyBase
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyAvailToPick = Qty
- Source: Table7302.txt:634
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 633)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 633)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Outbound,"Block Movement"::All]) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = False -> IF (Location."Allow Breakbulk") = True -> IF (QtyAvailToPickBase < QtyBase) = True
    - QtyAvailToPick := ROUND(QtyAvailToPickBase / UOMMgt.GetQtyPerUnitOfMeasure(Item,"Unit of Measure Code"),0.00001) (source line 633)
      - Upstream QtyAvailToPickBase has no tracked assignment on this path
      - Upstream Item has no tracked assignment on this path
    - Unresolved incoming values: Qty
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7311.SetUpNewLine

IF condition: WhseJnlLine.FINDFIRST
- Source: Table7311.txt:511
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseJnlLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseJnlBatch."No. Series" <> ''
- Source: Table7311.txt:521
- Table field references:
  - WhseJnlBatch -> Table 7310 (Warehouse Journal Batch).No. Series [Field 5, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WhseJnlLine.FINDFIRST) = False
    - Unresolved incoming values: WhseJnlBatch."No. Series"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseJnlTemplate.Type = WhseJnlTemplate.Type::"Physical Inventory"
- Source: Table7311.txt:527
- Table field references:
  - WhseJnlTemplate -> Table 7309 (Warehouse Journal Template).Type [Field 9, Option]
- Option member: Type::Physical Inventory - resolved; allowed values: Item, Physical Inventory, Reclassification
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseJnlLine.FINDFIRST) = True
    - Unresolved incoming values: WhseJnlTemplate.Type
  - Incoming path 2: IF (WhseJnlLine.FINDFIRST) = False -> IF (WhseJnlBatch."No. Series" <> '') = True
    - Unresolved incoming values: WhseJnlTemplate.Type
  - Incoming path 3: IF (WhseJnlLine.FINDFIRST) = False -> IF (WhseJnlBatch."No. Series" <> '') = False
    - Unresolved incoming values: WhseJnlTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseJnlTemplate.Type <> WhseJnlTemplate.Type::Reclassification
- Source: Table7311.txt:534
- Table field references:
  - WhseJnlTemplate -> Table 7309 (Warehouse Journal Template).Type [Field 9, Option]
- Option member: Type::Reclassification - resolved; allowed values: Item, Physical Inventory, Reclassification
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseJnlLine.FINDFIRST) = True -> IF (WhseJnlTemplate.Type = WhseJnlTemplate.Type::"Physical Inventory") = True
    - Unresolved incoming values: WhseJnlTemplate.Type
  - Incoming path 2: IF (WhseJnlLine.FINDFIRST) = False -> IF (WhseJnlBatch."No. Series" <> '') = True -> IF (WhseJnlTemplate.Type = WhseJnlTemplate.Type::"Physical Inventory") = True
    - Unresolved incoming values: WhseJnlTemplate.Type
  - Incoming path 3: IF (WhseJnlLine.FINDFIRST) = False -> IF (WhseJnlBatch."No. Series" <> '') = False -> IF (WhseJnlTemplate.Type = WhseJnlTemplate.Type::"Physical Inventory") = True
    - Unresolved incoming values: WhseJnlTemplate.Type
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity >= 0
- Source: Table7311.txt:535
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WhseJnlLine.FINDFIRST) = True -> IF (WhseJnlTemplate.Type = WhseJnlTemplate.Type::"Physical Inventory") = True -> IF (WhseJnlTemplate.Type <> WhseJnlTemplate.Type::Reclassification) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (WhseJnlLine.FINDFIRST) = False -> IF (WhseJnlBatch."No. Series" <> '') = True -> IF (WhseJnlTemplate.Type = WhseJnlTemplate.Type::"Physical Inventory") = True -> IF (WhseJnlTemplate.Type <> WhseJnlTemplate.Type::Reclassification) = True
    - Unresolved incoming values: Quantity
  - Incoming path 3: IF (WhseJnlLine.FINDFIRST) = False -> IF (WhseJnlBatch."No. Series" <> '') = False -> IF (WhseJnlTemplate.Type = WhseJnlTemplate.Type::"Physical Inventory") = True -> IF (WhseJnlTemplate.Type <> WhseJnlTemplate.Type::Reclassification) = True
    - Unresolved incoming values: Quantity
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CheckIncreaseBin

IF condition: "Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]
- Source: Table7354.txt:499
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Code = Location."Adjustment Bin Code"
- Source: Table7354.txt:503
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True
    - Unresolved incoming values: Code, Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Code, Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo <> ''
- Source: Table7354.txt:506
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
- Source: Table7354.txt:507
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
- Source: Table7354.txt:510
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
- Source: Table7354.txt:511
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
- Source: Table7354.txt:516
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
- Source: Table7354.txt:521
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 517)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 517
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - Incoming path 2: IF (Code = Location."Adjustment Bin Code") = True -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 517)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 517
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - Incoming path 3: IF (Code = Location."Adjustment Bin Code") = False -> IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 517)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 517
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: PutawayCubage
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Maximum Weight" <> 0) AND (PutawayWeight > AvailableWeight)
- Source: Table7354.txt:527
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - Incoming path 2: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - Incoming path 3: IF (ItemNo <> '') = True -> IF (NOT CheckWhseClass(ItemNo,IgnoreError)) = True -> IF ((Qty <> 0) AND (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0))) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF (NOT CalledbyPosting) = True -> IF (("Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: PutawayWeight, AvailableWeight
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.Code

IF condition: "Document Date" = 0D
- Source: Codeunit22.txt:160
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntryNo = 0
- Source: Codeunit22.txt:163
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True
    - Unresolved incoming values: ItemLedgEntryNo
  - Incoming path 2: IF ("Document Date" = 0D) = False
    - Unresolved incoming values: ItemLedgEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalItemLedgEntry.FINDLAST
- Source: Codeunit22.txt:165
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry.FINDLAST
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True
    - Unresolved incoming values: GlobalItemLedgEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)
- Source: Codeunit22.txt:179
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])
- Source: Codeunit22.txt:187
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Type" = "Document Type"::"Transfer Receipt"
- Source: Codeunit22.txt:189
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntryNo = 0
- Source: Codeunit22.txt:199
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True
    - Unresolved incoming values: ValueEntryNo
  - Incoming path 2: IF ("Document Date" = 0D) = False -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True
    - Unresolved incoming values: ValueEntryNo
  - Incoming path 3: IF ("Document Date" = 0D) = True -> IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True
    - Unresolved incoming values: ValueEntryNo
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GlobalValueEntry.FINDLAST
- Source: Codeunit22.txt:201
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True
    - Unresolved incoming values: GlobalValueEntry.FINDLAST
  - Incoming path 2: IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True
    - Unresolved incoming values: GlobalValueEntry.FINDLAST
  - Incoming path 3: IF (ItemLedgEntryNo = 0) = True -> IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True
    - Unresolved incoming values: GlobalValueEntry.FINDLAST
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: Codeunit22.txt:205
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True -> IF (GlobalValueEntry.FINDLAST) = True
    - Unresolved incoming values: CalledFromAdjustment
  - Incoming path 2: IF (GlobalItemLedgEntry.FINDLAST) = True -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True -> IF (GlobalValueEntry.FINDLAST) = True
    - Unresolved incoming values: CalledFromAdjustment
  - Incoming path 3: IF (GlobalItemLedgEntry.FINDLAST) = False -> IF (NOT ("Value Entry Type" = "Value Entry Type"::Revaluation)) = True -> IF (NOT ("Source Code" IN ['RECLASSJNL','WHRCLSSJNL'])) = True -> IF ("Document Type" = "Document Type"::"Transfer Receipt") = True -> IF (ValueEntryNo = 0) = True -> IF (GlobalValueEntry.FINDLAST) = True
    - Unresolved incoming values: CalledFromAdjustment
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND            NOT DisableItemTracking AND NOT Adjustment AND            NOT Subcontracting AND NOT IsAssembly…
- Source: Codeunit22.txt:208
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: SNRequired, LotRequired, DisableItemTracking, Adjustment, Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 2: CASE 
    - Unresolved incoming values: SNRequired, LotRequired, DisableItemTracking, Adjustment, Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 3: CASE 
    - Unresolved incoming values: SNRequired, LotRequired, DisableItemTracking, Adjustment, Subcontracting, IsAssemblyResourceConsumpLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Correction
- Source: Codeunit22.txt:215
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE 
    - Unresolved incoming values: Correction
  - Incoming path 2: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE 
    - Unresolved incoming values: Correction
  - Incoming path 3: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE 
    - Unresolved incoming values: Correction
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembly Consumption","Entry Type"::"Assembly Output"]) AND            NOT ("Value Entry Type" = "Value Entry Type"::Revaluation) AND            NO…
- Source: Codeunit22.txt:218
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - Incoming path 2: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - Incoming path 3: CASE  -> IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: Codeunit22.txt:223
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsAssemblyOutputLine
- Source: Codeunit22.txt:230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE 
    - Unresolved incoming values: IsAssemblyOutputLine
  - Incoming path 2: IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE 
    - Unresolved incoming values: IsAssemblyOutputLine
  - Incoming path 3: IF ((SNRequired OR LotRequired) AND ("Quantity (Base)" <> 0) AND            ("Value Entry Type" = "Valu…) = True -> CASE  -> IF (Correction) = True -> CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE 
    - Unresolved incoming values: IsAssemblyOutputLine
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod. Posting Group" <> GenPostingSetup."Gen. Prod. Posting Group")
- Source: Codeunit22.txt:236
- Table field references:
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Bus. Posting Group [Field 1, Code10]
  - GenPostingSetup -> Table 252 (General Posting Setup).Gen. Prod. Posting Group [Field 2, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE 
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 2: CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE 
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - Incoming path 3: CASE  -> IF (("Entry Type" IN             ["Entry Type"::Consumption,"Entry Type"::Output,"Entry Type"::"Assembl…) = True -> CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE 
    - Unresolved incoming values: GenPostingSetup."Gen. Bus. Posting Group", GenPostingSetup."Gen. Prod. Posting Group"
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Unit of Measure" = 0
- Source: Codeunit22.txt:241
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE 
  - Incoming path 2: CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE 
  - Incoming path 3: CASE  -> IF (IsAssemblyOutputLine) = True -> CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Cap. Unit of Measure" = 0
- Source: Codeunit22.txt:243
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE  -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE  -> IF (("Gen. Bus. Posting Group" <> GenPostingSetup."Gen. Bus. Posting Group") OR            ("Gen. Prod.…) = True -> CASE  -> IF ("Qty. per Unit of Measure" = 0) = True -> CASE 
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Subcontracting AND            (("Entry Type" = "Entry Type"::Output) OR             IsAssemblyResourceConsumpLine)
- Source: Codeunit22.txt:254
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting, IsAssemblyResourceConsumpLine
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting, IsAssemblyResourceConsumpLine
  - 87 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TRUE
- Source: Codeunit22.txt:276
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subcontracting
- Source: Codeunit22.txt:293
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT Subcontracting AND            (("Entry Type" = "Entry Type"::Output) OR             IsAssemblyR…) = True -> CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 2: CASE  -> CASE  -> IF (NOT Subcontracting AND            (("Entry Type" = "Entry Type"::Output) OR             IsAssemblyR…) = True -> CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.CorrectOutputValuationDate

IF condition: NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."Entry Type"::Output])
- Source: Codeunit22.txt:4595
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Entry Type [Field 4, Option]
- Option member: Entry Type::Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Output - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgerEntry."Entry Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")
- Source: Codeunit22.txt:4598
- Table field references:
  - ProductionOrder -> Table 5405 (Production Order).Status [Field 1, Option]
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Order No. [Field 91, Code20]
- Option member: Status::Released - resolved; allowed values: Simulated, Planned, Firm Planned, Released, Finished
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True
    - Unresolved incoming values: ProductionOrder.Status, ItemLedgerEntry."Order No."
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = False
    - Unresolved incoming values: ProductionOrder.Status, ItemLedgerEntry."Order No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")
- Source: Codeunit22.txt:4601
- Table field references:
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Order No. [Field 91, Code20]
  - ItemLedgerEntry -> Table 32 (Item Ledger Entry).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Order No.", ItemLedgerEntry."Item No."
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = False -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True
    - Unresolved incoming values: ItemLedgerEntry."Order No.", ItemLedgerEntry."Item No."
  - Incoming path 3: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = False
    - Unresolved incoming values: ItemLedgerEntry."Order No.", ItemLedgerEntry."Item No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ValueEntry.FINDSET
- Source: Codeunit22.txt:4610
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True -> IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 2: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = False -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = True -> IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - Incoming path 3: IF (NOT (ItemLedgerEntry."Entry Type" IN [ItemLedgerEntry."Entry Type"::Consumption,ItemLedgerEntry."En…) = True -> IF (ProductionOrder.GET(ProductionOrder.Status::Released,ItemLedgerEntry."Order No.")) = False -> IF (NOT ItemUsedInConsumptionAndOutput(ItemLedgerEntry."Order No.",ItemLedgerEntry."Item No.")) = True
    - Unresolved incoming values: ValueEntry.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.RedoApplications

IF condition: TouchedItemLedgerEntries.FIND('-')
- Source: Codeunit22.txt:4364
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TouchedItemLedgEntry."Remaining Quantity" <> 0
- Source: Codeunit22.txt:4374
- Table field references:
  - TouchedItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TouchedItemLedgerEntries.FIND('-')) = True
    - Unresolved incoming values: TouchedItemLedgEntry."Remaining Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AnyTouchedEntries
- Source: Codeunit22.txt:4379
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TouchedItemLedgerEntries.FIND('-')) = True -> IF (TouchedItemLedgEntry."Remaining Quantity" <> 0) = True
    - Unresolved incoming values: AnyTouchedEntries
  - Incoming path 2: IF (TouchedItemLedgerEntries.FIND('-')) = True -> IF (TouchedItemLedgEntry."Remaining Quantity" <> 0) = False
    - Unresolved incoming values: AnyTouchedEntries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.SetupSplitJnlLine

IF condition: Item.GET(ItemJnlLine2."Item No.")
- Source: Codeunit22.txt:3391
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine2."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromAdjustment
- Source: Codeunit22.txt:3392
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True
    - Unresolved incoming values: CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::Specific
- Source: Codeunit22.txt:3404
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::Specific - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False
    - Unresolved incoming values: Item."Costing Method"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationHandling
- Source: Codeunit22.txt:3411
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTrackingMgt.RetrieveItemTracking(ItemJnlLine2,TempTrackingSpecification)
- Source: Codeunit22.txt:3418
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Quantity (Base) [Field 5413, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2, TempTrackingSpecification
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2, TempTrackingSpecification
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2, TempTrackingSpecification
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DisableItemTracking
- Source: Codeunit22.txt:3422
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True
    - Unresolved incoming values: DisableItemTracking
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True
    - Unresolved incoming values: DisableItemTracking
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True
    - Unresolved incoming values: DisableItemTracking
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrackingSpecification.ISEMPTY
- Source: Codeunit22.txt:3423
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = True
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.ISEMPTY
- Source: Codeunit22.txt:3426
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 2: IF (Item.GET(ItemJnlLine2."Item No.")) = True -> IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False
    - Unresolved incoming values: TempTrackingSpecification.ISEMPTY
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT(ItemTrackingCode."Warranty Date Formula") <> ''
- Source: Codeunit22.txt:3433
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Warranty Date Formula [Field 3, DateFormula]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CalledFromAdjustment) = True -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingCode."Warranty Date Formula"
  - Incoming path 2: IF (NOT CalledFromAdjustment) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingCode."Warranty Date Formula"
  - Incoming path 3: IF (Item.GET(ItemJnlLine2."Item No.")) = False -> IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingCode."Warranty Date Formula"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT(Item."Expiration Calculation") <> ''
- Source: Codeunit22.txt:3435
- Table field references:
  - Item -> Table 27 (Item).Expiration Calculation [Field 6502, DateFormula]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True
    - Unresolved incoming values: Item."Expiration Calculation"
  - Incoming path 2: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True
    - Unresolved incoming values: Item."Expiration Calculation"
  - Incoming path 3: IF (Item."Costing Method" = Item."Costing Method"::Specific) = True -> IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True
    - Unresolved incoming values: Item."Expiration Calculation"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SignFactor * ItemJnlLine2.Quantity < 0
- Source: Codeunit22.txt:3438
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - Incoming path 2: IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - Incoming path 3: IF ((ItemJnlLine2."Entry Type" = ItemJnlLine2."Entry Type"::Transfer) AND          PostponeReservationH…) = True -> IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True
    - Unresolved incoming values: SignFactor, ItemJnlLine2.Quantity
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Specific Tracking" OR ItemTrackingCode."Lot Specific Tracking"
- Source: Codeunit22.txt:3439
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Specific Tracking [Field 41, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True -> IF (SignFactor * ItemJnlLine2.Quantity < 0) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 2: IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True -> IF (SignFactor * ItemJnlLine2.Quantity < 0) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - Incoming path 3: IF (NOT ItemJnlLine2.Correction AND          (ItemJnlLine2."Quantity (Base)" <> 0) AND          ItemTra…) = True -> IF (DisableItemTracking) = False -> IF (TempTrackingSpecification.ISEMPTY) = True -> IF (FORMAT(ItemTrackingCode."Warranty Date Formula") <> '') = True -> IF (FORMAT(Item."Expiration Calculation") <> '') = True -> IF (SignFactor * ItemJnlLine2.Quantity < 0) = True
    - Unresolved incoming values: ItemTrackingCode."SN Specific Tracking", ItemTrackingCode."Lot Specific Tracking"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Invoice
- Source: Codeunit22.txt:3447
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: Invoice
  - Incoming path 2: CASE 
    - Unresolved incoming values: Invoice
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Invoice
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."Warranty Date" = 0D
- Source: Codeunit22.txt:3464
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Warranty Date [Field 40, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Invoice) = True -> CASE 
    - Unresolved incoming values: TempTrackingSpecification."Warranty Date"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempTrackingSpecification."Warranty Date"
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempTrackingSpecification."Warranty Date"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 22.SplitJnlLine

IF condition: (ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLine2."Lot No." <> ''))
- Source: Codeunit22.txt:3485
- Table field references:
  - ItemJnlLine2.Quantity (Base) Serial No.: unresolved (field_not_found)
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Lot No. [Field 6501, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine2."Quantity (Base)", ItemJnlLine2."Serial No.", ItemJnlLine2."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLine2."Entry Type"::"Negative Adjmt.",              ItemJnlLine2."Entry Type"::Consumption,              ItemJnlLine2."Entry Type"::"Assembly C…
- Source: Codeunit22.txt:3488
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Option member: Entry Type::Sale - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Negative Adjmt. - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Assembly Consumption - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Option member: Entry Type::Transfer - resolved; allowed values: Purchase, Sale, Positive Adjmt., Negative Adjmt., Transfer, Consumption, Output, , Assembly Consumption, Assembly Outpu
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True
    - Unresolved incoming values: ItemJnlLine2."Entry Type", PostponeReservationHandling
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FINDFIRST
- Source: Codeunit22.txt:3502
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True
    - Unresolved incoming values: TempTrackingSpecification.FINDFIRST
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False
    - Unresolved incoming values: TempTrackingSpecification.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostItemJnlLine
- Source: Codeunit22.txt:3519
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True
    - Unresolved incoming values: PostItemJnlLine
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = True
    - Unresolved incoming values: PostItemJnlLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')
- Source: Codeunit22.txt:3523
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Item Charge No. [Field 5801, Code20]
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Job No. [Field 1000, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ItemJnlLine2."Item Charge No.", ItemJnlLine2."Job No."
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ItemJnlLine2."Item Charge No.", ItemJnlLine2."Job No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemJnlLine2.Correction
- Source: Codeunit22.txt:3524
- Table field references:
  - ItemJnlLine2 -> Table 83 (Item Journal Line).Correction [Field 5817, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = False -> IF ((ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')) = True
    - Unresolved incoming values: ItemJnlLine2.Correction
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = False -> IF ((ItemJnlLine2."Item Charge No." = '') AND (ItemJnlLine2."Job No." = '')) = True
    - Unresolved incoming values: ItemJnlLine2.Correction
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempSplitItemJnlLine.FINDFIRST
- Source: Codeunit22.txt:3528
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True
    - Unresolved incoming values: TempSplitItemJnlLine.FINDFIRST
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True
    - Unresolved incoming values: TempSplitItemJnlLine.FINDFIRST
  - Incoming path 3: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = False
    - Unresolved incoming values: TempSplitItemJnlLine.FINDFIRST
  - 8 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Phys. Inventory"
- Source: Codeunit22.txt:3535
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Phys. Inventory [Field 56, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True -> IF (TempSplitItemJnlLine.FINDFIRST) = True
    - Unresolved incoming values: ItemJnlLine."Phys. Inventory"
  - Incoming path 2: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = False -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = True -> IF (TempSplitItemJnlLine.FINDFIRST) = True
    - Unresolved incoming values: ItemJnlLine."Phys. Inventory"
  - Incoming path 3: IF ((ItemJnlLine2."Quantity (Base)" <> 0) AND          ((ItemJnlLine2."Serial No." <> '') OR (ItemJnlLi…) = True -> IF ((ItemJnlLine2."Entry Type" IN             [ItemJnlLine2."Entry Type"::Sale,              ItemJnlLin…) = True -> IF (TempTrackingSpecification.FINDFIRST) = True -> IF (PostItemJnlLine) = False -> IF (TempSplitItemJnlLine.FINDFIRST) = True
    - Unresolved incoming values: ItemJnlLine."Phys. Inventory"
  - 19 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.GetNextNo3

IF condition: SeriesDate = 0D
- Source: Codeunit396.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SeriesDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries OR (LastNoSeriesLine."Series Code" = '')
- Source: Codeunit396.txt:244
- Table field references:
  - LastNoSeriesLine -> Table 309 (No. Series Line).Series Code [Field 1, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
  - Incoming path 2: IF (SeriesDate = 0D) = False
    - Unresolved incoming values: ModifySeries, LastNoSeriesLine."Series Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ModifySeries
- Source: Codeunit396.txt:245
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SeriesDate = 0D) = True -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: IF (SeriesDate = 0D) = False -> IF (ModifySeries OR (LastNoSeriesLine."Series Code" = '')) = True
    - Unresolved incoming values: ModifySeries
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT NoSeriesLine.FINDFIRST
- Source: Codeunit396.txt:249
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
- Source: Codeunit396.txt:250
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
- Source: Codeunit396.txt:253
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
- Source: Codeunit396.txt:264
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
- Source: Codeunit396.txt:265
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
- Source: Codeunit396.txt:272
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
- Source: Codeunit396.txt:273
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
- Source: Codeunit396.txt:278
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
- Source: Codeunit396.txt:282
- Table field references:
  - NoSeriesLine -> Table 309 (No. Series Line).Ending No. [Field 5, Code20]
  - NoSeriesLine -> Table 309 (No. Series Line).Last No. Used [Field 8, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 2: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - Incoming path 3: CASE  -> CASE 
    - NoSeriesLine."Last No. Used" := NoSeriesLine."Starting No." (source line 276)
      - Upstream NoSeriesLine."Starting No." has no tracked assignment on this path
    - Unresolved incoming values: NoSeriesLine."Ending No."
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NoErrorsOrWarnings
- Source: Codeunit396.txt:285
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
- Source: Codeunit396.txt:291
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
- Source: Codeunit396.txt:297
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
- Source: Codeunit396.txt:306
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 2: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - Incoming path 3: CASE  -> CASE  -> IF ((NoSeriesLine."Ending No." <> '') AND          (NoSeriesLine."Warning No." <> '') AND          (NoS…) = True -> IF (NoErrorsOrWarnings) = True -> CASE  -> CASE 
    - Unresolved incoming values: ModifySeries
  - 63 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 396.TryGetNextNo

IF condition: NoSeriesMgt.RUN
- Source: Codeunit396.txt:318
- Table field references:
  - NoSeriesMgt.RUN: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoSeriesMgt.RUN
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

### Codeunit 6500.SetWhseSerialLotNo

IF condition: NoRequired
- Source: Codeunit6500.txt:3636
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NoRequired
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CalcReservEntryQuantity

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: Codeunit7302.txt:1684
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDFIRST
- Source: Codeunit7302.txt:1693
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: ReservEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckAdjBinCode

IF condition: NOT Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:532
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item
- Source: Codeunit7302.txt:536
- Table field references:
  - WarehouseJournalTemplate -> Table 7309 (Warehouse Journal Template).Type [Field 9, Option]
- Option member: Type::Item - resolved; allowed values: Item, Physical Inventory, Reclassification
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: WarehouseJournalTemplate.Type
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: WarehouseJournalTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: Codeunit7302.txt:540
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Bin Code" <> Location."Adjustment Bin Code"
- Source: Codeunit7302.txt:542
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = False -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = False -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.")
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "To Bin Code" <> Location."Adjustment Bin Code"
- Source: Codeunit7302.txt:545
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = False -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = False -> CASE "Entry Type" IN ("Entry Type"::"Negative Adjmt.")
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldCapTxt <> ''
- Source: Codeunit7302.txt:548
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.") -> IF ("From Bin Code" <> Location."Adjustment Bin Code") = True
    - FieldCapTxt := FIELDCAPTION("From Bin Code") (source line 543)
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.") -> IF ("From Bin Code" <> Location."Adjustment Bin Code") = False
    - Unresolved incoming values: FieldCapTxt
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Negative Adjmt.") -> IF ("To Bin Code" <> Location."Adjustment Bin Code") = True
    - FieldCapTxt := FIELDCAPTION("To Bin Code") (source line 546)
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckLotNo

IF condition: BinContent."Quantity (Base)" < ABS(QuantityBase)
- Source: Codeunit7302.txt:1467
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Quantity (Base) [Field 50, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent."Quantity (Base)", QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckPutAwayAvailability

IF condition: ValueToPutAway <= ValueAvailable
- Source: Codeunit7302.txt:938
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueToPutAway, ValueAvailable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Prohibit
- Source: Codeunit7302.txt:940
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueToPutAway <= ValueAvailable) = True
    - Unresolved incoming values: Prohibit
  - Incoming path 2: IF (ValueToPutAway <= ValueAvailable) = False
    - Unresolved incoming values: Prohibit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(            STRSUBSTNO(              Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,              CheckTableCaption,BinCode) + STRSUBSTNO(Text002,CheckTableCaption),FALSE)
- Source: Codeunit7302.txt:946
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueToPutAway <= ValueAvailable) = True -> IF (Prohibit) = True
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - Incoming path 2: IF (ValueToPutAway <= ValueAvailable) = False -> IF (Prohibit) = True
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - Incoming path 3: IF (ValueToPutAway <= ValueAvailable) = True -> IF (Prohibit) = False
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckSerialNo

IF condition: BinContent."Quantity (Base)" < ABS(QuantityBase)
- Source: Codeunit7302.txt:1455
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Quantity (Base) [Field 50, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent."Quantity (Base)", QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.GetBin

IF condition: (Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)
- Source: Codeunit7302.txt:1033
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7302.txt:1039
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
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

### Codeunit 7302.GetItemUnitOfMeasure

IF condition: (ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)
- Source: Codeunit7302.txt:1045
- Table field references:
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemUnitOfMeasure."Item No.", ItemNo, ItemUnitOfMeasure.Code, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode)
- Source: Codeunit7302.txt:1048
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)) = True
    - Unresolved incoming values: ItemNo, UOMCode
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

### Codeunit 7380.UpdateSKUPhysInvtCount

IF condition: NOT HideValidationDialog
- Source: Codeunit7380.txt:401
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HideValidationDialog
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(Text001,FALSE,TABLECAPTION)
- Source: Codeunit7380.txt:402
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT HideValidationDialog) = True
    - Unresolved incoming values: Text001, TABLECAPTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.AdjustDateIfItemLedgerEntry

IF condition: ReservEntry."Source Type" = DATABASE::"Item Ledger Entry"
- Source: Codeunit99000830.txt:532
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Quantity (Base)" > 0
- Source: Codeunit99000830.txt:533
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Source Type" = DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.CheckValidity

IF condition: ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation
- Source: Codeunit99000830.txt:482
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Reservation - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Reservation Status"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReservEntry."Source Type"
- Source: Codeunit99000830.txt:485
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsError
- Source: Codeunit99000830.txt:510
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - IsError := NOT (ReservEntry."Source Subtype" IN [1,5]) (source line 487)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
  - Incoming path 2: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - IsError := NOT (ReservEntry."Source Subtype" IN [1,5]) (source line 489)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
  - Incoming path 3: IF (ReservEntry."Reservation Status" <> ReservEntry."Reservation Status"::Reservation) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Prod. Order Line",         DATABASE::"Prod. Order Componen…
    - IsError := (ReservEntry."Source Subtype" = 4) OR             ((ReservEntry."Source Subtype" = 1) AND (ReservEntry.Binding = ReservEntry.Binding::" ")) (source line 492)
      - Upstream ReservEntry."Source Subtype" has no tracked assignment on this path
      - Upstream ReservEntry.Binding has no tracked assignment on this path
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000830.SetupSplitReservEntry

IF condition: TempTrkgSpec1.FINDSET
- Source: Codeunit99000830.txt:547
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrkgSpec1.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NonReleasedQty <> 0
- Source: Codeunit99000830.txt:552
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False
    - NonReleasedQty := ReservEntry."Quantity (Base)" (source line 546)
      - Upstream ReservEntry."Quantity (Base)" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: Codeunit99000830.txt:556
- Table field references:
  - TempTrkgSpec1 -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec1."Source Type", DATABASE
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec1."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)
- Source: Codeunit99000830.txt:563
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2.FINDSET
- Source: Codeunit99000830.txt:567
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDSET
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDSET
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True
    - Unresolved incoming values: TempTrkgSpec2.FINDSET
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NonReleasedQty <> 0
- Source: Codeunit99000830.txt:572
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True
    - Unresolved incoming values: NonReleasedQty
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrkgSpec2."Source Type" <> DATABASE::"Item Ledger Entry"
- Source: Codeunit99000830.txt:576
- Table field references:
  - TempTrkgSpec2 -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec2."Source Type", DATABASE
  - Incoming path 2: IF (TempTrkgSpec1.FINDSET) = False -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = True -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec2."Source Type", DATABASE
  - Incoming path 3: IF (TempTrkgSpec1.FINDSET) = True -> IF (NonReleasedQty <> 0) = True -> IF (TempTrkgSpec1."Source Type" <> DATABASE::"Item Ledger Entry") = False -> IF (NOT (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus)) = True -> IF (TempTrkgSpec2.FINDSET) = True -> IF (NonReleasedQty <> 0) = True
    - Unresolved incoming values: TempTrkgSpec2."Source Type", DATABASE
  - 21 additional incoming paths omitted.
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

### Codeunit 99000830.SplitReservEntry

IF condition: NOT TrackingSpecificationExists
- Source: Codeunit99000830.txt:721
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecificationExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FirstSplit
- Source: Codeunit99000830.txt:722
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True
    - Unresolved incoming values: FirstSplit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempTrkgSpec1.FINDFIRST
- Source: Codeunit99000830.txt:731
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False
    - Unresolved incoming values: TempTrkgSpec1.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001
- Source: Codeunit99000830.txt:740
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Quantity [Field 30, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry.Quantity, OldReservEntryQty
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry.Quantity, OldReservEntryQty
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True
    - Unresolved incoming values: ReservEntry.Quantity, OldReservEntryQty
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus
- Source: Codeunit99000830.txt:744
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Reservation Status [Field 5, Option]
- Option member: Reservation Status::Surplus - resolved; allowed values: Reservation, Tracking, Surplus, Prospec
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry."Reservation Status"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001
- Source: Codeunit99000830.txt:752
- Table field references:
  - ReservEntry2 -> Table 337 (Reservation Entry).Quantity [Field 30, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: ReservEntry2.Quantity, OldReservEntryQty
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: ReservEntry2.Quantity, OldReservEntryQty
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True
    - Unresolved incoming values: ReservEntry2.Quantity, OldReservEntryQty
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.Positive AND SalesSetup."Exact Cost Reversing Mandatory"
- Source: Codeunit99000830.txt:754
- Table field references:
  - ReservEntry2.Positive AND SalesSetup: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = True -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True -> IF (ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry2.Positive AND NAVFIELDREF0
  - Incoming path 2: IF (NOT TrackingSpecificationExists) = True -> IF (NOT FirstSplit) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True -> IF (ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry2.Positive AND NAVFIELDREF0
  - Incoming path 3: IF (NOT TrackingSpecificationExists) = False -> IF (NOT TempTrkgSpec1.FINDFIRST) = True -> IF (ABS(ReservEntry.Quantity - OldReservEntryQty) <= 0.00001) = True -> IF (ReservEntry."Reservation Status" < ReservEntry."Reservation Status"::Surplus) = True -> IF (ABS(ReservEntry2.Quantity - OldReservEntryQty) <= 0.00001) = True
    - Unresolved incoming values: ReservEntry2.Positive AND NAVFIELDREF0
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CollectTrackingSpecification

IF condition: NOT TempTrackingSpecification.FINDSET
- Source: Codeunit99000845.txt:2770
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.ClearApplFromToItemEntry

IF condition: Positive
- Source: Table337.txt:332
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.CheckIncreaseBinContent

IF condition: "Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]
- Source: Table7302.txt:649
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT StockProposal
- Source: Table7302.txt:650
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True
    - Unresolved incoming values: StockProposal
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = Location."Adjustment Bin Code"
- Source: Table7302.txt:654
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CheckWhseClass(IgnoreError)
- Source: Table7302.txt:657
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True
    - Unresolved incoming values: IgnoreError
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyBase <> 0
- Source: Table7302.txt:660
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True
    - Unresolved incoming values: QtyBase
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max. Capacity",             Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap."]
- Source: Table7302.txt:661
- Table field references:
  - Location -> Table 14 (Location).Bin Capacity Policy [Field 7309, Option]
- Option member: Bin Capacity Policy::Allow More Than Max. Capacity - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Option member: Bin Capacity Policy::Prohibit More Than Max. Cap. - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Max. Qty." <> 0
- Source: Table7302.txt:665
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)
- Source: Table7302.txt:673
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Cubage [Field 22, Decimal]
  - Bin -> Table 7354 (Bin).Maximum Weight [Field 23, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - Incoming path 2: IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False
    - Unresolved incoming values: Bin."Maximum Cubage", Bin."Maximum Weight"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledbyPosting
- Source: Table7302.txt:675
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 2: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - Incoming path 3: IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)
- Source: Table7302.txt:680
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Cubage [Field 22, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 676)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 676
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - Incoming path 2: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 676)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 676
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - Incoming path 3: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 676)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 676
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Weight" <> 0) AND (PutawayWeight > AvailableWeight)
- Source: Table7302.txt:686
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Weight [Field 23, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - Incoming path 2: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - Incoming path 3: IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ((Bin."Maximum Cubage" <> 0) AND (PutawayCubage > AvailableCubage)) = True
    - Unresolved incoming values: Bin."Maximum Weight", PutawayWeight, AvailableWeight
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.GetItem

IF condition: Item."No." = ItemNo
- Source: Table7302.txt:744
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemNo = ''
- Source: Table7302.txt:747
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." = ItemNo) = True
    - Unresolved incoming values: ItemNo
  - Incoming path 2: IF (Item."No." = ItemNo) = False
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.GetLocation

IF condition: Location.Code <> LocationCode
- Source: Table7302.txt:727
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7311.SetUpAdjustmentBin

IF condition: WhseJnlTemplate.Type <> WhseJnlTemplate.Type::Item
- Source: Table7311.txt:549
- Table field references:
  - WhseJnlTemplate -> Table 7309 (Warehouse Journal Template).Type [Field 9, Option]
- Option member: Type::Item - resolved; allowed values: Item, Physical Inventory, Reclassification
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseJnlTemplate.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Entry Type"
- Source: Table7311.txt:554
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CalcCubageAndWeight

IF condition: ("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)
- Source: Table7354.txt:272
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledbyPosting
- Source: Table7354.txt:274
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True
    - Unresolved incoming values: CalledbyPosting
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Maximum Cubage" <> 0
- Source: Table7354.txt:281
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
  - Incoming path 2: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Maximum Weight" <> 0
- Source: Table7354.txt:287
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ("Maximum Cubage" <> 0) = True
  - Incoming path 2: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = False -> IF ("Maximum Cubage" <> 0) = True
  - Incoming path 3: IF (("Maximum Cubage" <> 0) OR ("Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True -> IF ("Maximum Cubage" <> 0) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.CheckWhseClass

IF condition: ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")
- Source: Table7354.txt:420
- Table field references:
  - Item -> Table 27 (Item).Item Category Code [Field 5702, Code10]
  - Item -> Table 27 (Item).Product Group Code [Field 5704, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Category Code", Item."Product Group Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IgnoreError
- Source: Table7354.txt:421
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 2: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = False
    - Unresolved incoming values: IgnoreError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7354.GetLocation

IF condition: Location.Code <> LocationCode
- Source: Table7354.txt:538
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 25 | 0 |
| Table 110 — Sales Shipment Header | READ | 2 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 21 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 3 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 246 — Requisition Line | READ | 22 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 44 | 1 |
| Table 281 — Phys. Inventory Ledger Entry | READ | 1 | 0 |
| Table 308 — No. Series | READ | 13 | 1 |
| Table 309 — No. Series Line | READ | 12 | 1 |
| Table 310 — No. Series Relationship | READ | 8 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 2 | 1 |
| Table 312 — Purchases & Payables Setup | READ | 1 | 1 |
| Table 313 — Inventory Setup | READ | 3 | 1 |
| Table 32 — Item Ledger Entry | READ | 124 | 1 |
| Table 336 — Tracking Specification | READ | 44 | 0 |
| Table 337 — Reservation Entry | READ | 311 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 339 — Item Application Entry | READ | 30 | 0 |
| Table 343 — Item Application Entry History | READ | 2 | 0 |
| Table 36 — Sales Header | READ | 8 | 1 |
| Table 37 — Sales Line | READ | 37 | 0 |
| Table 38 — Purchase Header | READ | 6 | 0 |
| Table 39 — Purchase Line | READ | 31 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 46 — Item Register | READ | 1 | 0 |
| Table 50035 — Ownership Ledger Entry | READ | 7 | 1 |
| Table 5401 — Item Variant | READ | 2 | 0 |
| Table 5404 — Item Unit of Measure | READ | 4 | 0 |
| Table 5405 — Production Order | READ | 6 | 0 |
| Table 5406 — Prod. Order Line | READ | 25 | 0 |
| Table 5407 — Prod. Order Component | READ | 26 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 8 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 13 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 3 | 0 |
| Table 5723 — Product Group | READ | 2 | 0 |
| Table 5740 — Transfer Header | READ | 3 | 0 |
| Table 5741 — Transfer Line | READ | 31 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5748 — Inventory Comment Line | READ | 4 | 1 |
| Table 5767 — Warehouse Activity Line | READ | 68 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 1 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 59 | 0 |
| Table 5832 — Capacity Ledger Entry | READ | 2 | 0 |
| Table 5900 — Service Header | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 26 | 0 |
| Table 5911 — Service Mgt. Setup | READ | 1 | 1 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 7 | 1 |
| Table 6504 — Serial No. Information | READ | 14 | 0 |
| Table 6505 — Lot No. Information | READ | 14 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 93 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 19 | 1 |
| Table 7302 — Bin Content | READ | 83 | 0 |
| Table 7303 — Bin Type | READ | 1 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 11 | 0 |
| Table 7310 — Warehouse Journal Batch | READ | 13 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 64 | 0 |
| Table 7312 — Warehouse Entry | READ | 31 | 1 |
| Table 7313 — Warehouse Register | READ | 2 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 10 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 5 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 21 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 6 | 0 |
| Table 7354 — Bin | READ | 16 | 0 |
| Table 7381 — Phys. Invt. Counting Period | READ | 1 | 0 |
| Table 83 — Item Journal Line | READ | 21 | 0 |
| Table 900 — Assembly Header | READ | 24 | 0 |
| Table 901 — Assembly Line | READ | 27 | 0 |
| Table 91 — User Setup | READ | 2 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 98 — General Ledger Setup | READ | 1 | 0 |
| Table 99000754 — Work Center | READ | 2 | 0 |
| Table 99000758 — Machine Center | READ | 2 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 2 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 14 | 0 |
| Table 99000849 — Action Message Entry | READ | 20 | 0 |
| Table 1003 — Job Planning Line | REF | 10 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 14 — Location | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 8 | 0 |
| Table 246 — Requisition Line | REF | 14 | 0 |
| Table 27 — Item | REF | 1 | 0 |
| Table 32 — Item Ledger Entry | REF | 21 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 33 | 0 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 27 | 0 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 26 | 0 |
| Table 5407 — Prod. Order Component | REF | 37 | 0 |
| Table 5741 — Transfer Line | REF | 25 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 17 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 8 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 6 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 19 | 0 |
| Table 900 — Assembly Header | REF | 18 | 0 |
| Table 901 — Assembly Line | REF | 22 | 0 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000829 — Planning Component | REF | 12 | 0 |
| Table 14 — Location | RELATION | 40 | 0 |
| Table 2000000120 — User | RELATION | 3 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 28 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 1 | 0 |
| Table 337 — Reservation Entry | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 2 | 1 |
| Table 349 — Dimension Value | RELATION | 2 | 1 |
| Table 5401 — Item Variant | RELATION | 3 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 3 | 0 |
| Table 5700 — Stockkeeping Unit | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 1 |
| Table 5723 — Product Group | RELATION | 1 | 1 |
| Table 7300 — Zone | RELATION | 29 | 0 |
| Table 7302 — Bin Content | RELATION | 4 | 0 |
| Table 7303 — Bin Type | RELATION | 3 | 0 |
| Table 7304 — Warehouse Class | RELATION | 2 | 0 |
| Table 7305 — Special Equipment | RELATION | 1 | 0 |
| Table 7309 — Warehouse Journal Template | RELATION | 1 | 0 |
| Table 7310 — Warehouse Journal Batch | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 8 | 0 |
| Table 7381 — Phys. Invt. Counting Period | RELATION | 1 | 0 |
| Table 7311 — Warehouse Journal Line | SOURCE | 1 | 0 |
| Table 83 — Item Journal Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 7 | 0 |
| Table 110 — Sales Shipment Header | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 14 — Location | VAR | 21 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 5 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 246 — Requisition Line | VAR | 9 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 34 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | VAR | 1 | 0 |
| Table 308 — No. Series | VAR | 1 | 0 |
| Table 309 — No. Series Line | VAR | 6 | 0 |
| Table 310 — No. Series Relationship | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 2 | 1 |
| Table 312 — Purchases & Payables Setup | VAR | 1 | 1 |
| Table 313 — Inventory Setup | VAR | 3 | 1 |
| Table 32 — Item Ledger Entry | VAR | 93 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 27 | 0 |
| Table 337 — Reservation Entry | VAR | 140 | 0 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 339 — Item Application Entry | VAR | 13 | 0 |
| Table 343 — Item Application Entry History | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 6 | 1 |
| Table 37 — Sales Line | VAR | 22 | 0 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 4 | 0 |
| Table 39 — Purchase Line | VAR | 12 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 46 — Item Register | VAR | 1 | 0 |
| Table 50035 — Ownership Ledger Entry | VAR | 2 | 1 |
| Table 5401 — Item Variant | VAR | 2 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 3 | 0 |
| Table 5405 — Production Order | VAR | 7 | 0 |
| Table 5406 — Prod. Order Line | VAR | 13 | 0 |
| Table 5407 — Prod. Order Component | VAR | 14 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 5 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 6 | 0 |
| Table 5723 — Product Group | VAR | 2 | 0 |
| Table 5740 — Transfer Header | VAR | 4 | 0 |
| Table 5741 — Transfer Line | VAR | 10 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 2 | 1 |
| Table 5766 — Warehouse Activity Header | VAR | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 21 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 1 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 59 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | VAR | 2 | 0 |
| Table 5811 — Post Value Entry to G/L | VAR | 1 | 0 |
| Table 5814 — Inventory Period | VAR | 3 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 4 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 10 | 0 |
| Table 5911 — Service Mgt. Setup | VAR | 1 | 1 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 9 | 0 |
| Table 6504 — Serial No. Information | VAR | 5 | 0 |
| Table 6505 — Lot No. Information | VAR | 5 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 16 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 9 | 1 |
| Table 7302 — Bin Content | VAR | 16 | 0 |
| Table 7303 — Bin Type | VAR | 1 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 6 | 0 |
| Table 7310 — Warehouse Journal Batch | VAR | 7 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 34 | 0 |
| Table 7312 — Warehouse Entry | VAR | 10 | 0 |
| Table 7313 — Warehouse Register | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 3 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 6 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 9 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 9 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 2 | 0 |
| Table 7354 — Bin | VAR | 6 | 0 |
| Table 7381 — Phys. Invt. Counting Period | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 40 | 0 |
| Table 900 — Assembly Header | VAR | 11 | 0 |
| Table 901 — Assembly Line | VAR | 9 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 91 — User Setup | VAR | 1 | 1 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 2 | 0 |
| Table 99000758 — Machine Center | VAR | 2 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 2 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000829 — Planning Component | VAR | 6 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 4 | 0 |
| Table 27 — Item | WRITE | 1 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | WRITE | 1 | 0 |
| Table 309 — No. Series Line | WRITE | 3 | 1 |
| Table 32 — Item Ledger Entry | WRITE | 13 | 0 |
| Table 336 — Tracking Specification | WRITE | 3 | 0 |
| Table 337 — Reservation Entry | WRITE | 40 | 1 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 339 — Item Application Entry | WRITE | 3 | 0 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 46 — Item Register | WRITE | 2 | 0 |
| Table 50035 — Ownership Ledger Entry | WRITE | 1 | 1 |
| Table 5407 — Prod. Order Component | WRITE | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | WRITE | 1 | 0 |
| Table 5410 — Prod. Order Capacity Need | WRITE | 3 | 0 |
| Table 5748 — Inventory Comment Line | WRITE | 1 | 1 |
| Table 5767 — Warehouse Activity Line | WRITE | 1 | 0 |
| Table 5802 — Value Entry | WRITE | 10 | 0 |
| Table 5811 — Post Value Entry to G/L | WRITE | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | WRITE | 2 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7302 — Bin Content | WRITE | 8 | 0 |
| Table 7309 — Warehouse Journal Template | WRITE | 1 | 0 |
| Table 7310 — Warehouse Journal Batch | WRITE | 3 | 0 |
| Table 7311 — Warehouse Journal Line | WRITE | 2 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 11 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 22.RunWithCheck | MODIFIED_STANDARD | Codeunit 22.Code | CHANGED |
| Codeunit 396.GetNextNo | CHANGED | Codeunit 396.GetNextNo3 | MODIFIED_STANDARD |
| Codeunit 7304.Code | MODIFIED_STANDARD | Codeunit 396.GetNextNo | CHANGED |
| Codeunit 7304.Code | MODIFIED_STANDARD | Codeunit 7304.CreateItemJnlLine | CHANGED |
| Codeunit 7304.Code | MODIFIED_STANDARD | Codeunit 7380.AddToTempItemSKUList | STANDARD_UNCHANGED |
| Codeunit 7304.Code | MODIFIED_STANDARD | Codeunit 7380.InitTempItemSKUList | STANDARD_UNCHANGED |
| Codeunit 7304.Code | MODIFIED_STANDARD | Codeunit 7380.UpdateItemSKUListPhysInvtCount | STANDARD_UNCHANGED |
| Codeunit 7304.CreateItemJnlLine | CHANGED | Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED |
| Codeunit 7304.CreateItemJnlLine | CHANGED | Codeunit 99000830.CreateReservEntryFor | STANDARD_UNCHANGED |
| Codeunit 7304.CreateItemJnlLine | CHANGED | Codeunit 99000830.SetDates | STANDARD_UNCHANGED |
| Codeunit 7304.CreateItemJnlLine | CHANGED | Codeunit 99000830.SetNewExpirationDate | STANDARD_UNCHANGED |
| Codeunit 7304.CreateItemJnlLine | CHANGED | Codeunit 99000830.SetNewSerialLotNo | STANDARD_UNCHANGED |
| Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED | Table 337.ClearApplFromToItemEntry | MODIFIED_STANDARD |
| Codeunit 99000830.CreateEntry | STANDARD_UNCHANGED | Table 337.UpdateItemTracking | MODIFIED_STANDARD |
| Table 7302.CheckDecreaseBinContent | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |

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

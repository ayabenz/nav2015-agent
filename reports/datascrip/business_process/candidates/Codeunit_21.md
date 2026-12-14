# NAV Business Process: Codeunit 21

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 21`
- Maximum call depth: `5`
- Procedures discovered: `33`
- CALL edges: `35`
- Procedures with condition analysis: `33`
- Table metadata loaded: `163`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 33 |
| Call edges | 35 |
| Tables referenced | 147 |
| Unresolved call targets | 0 |
| Table usage DELETE | 19 |
| Table usage DELETEALL | 12 |
| Table usage INSERT | 24 |
| Table usage MODIFY | 42 |
| Table usage MODIFYALL | 4 |
| Table usage READ | 838 |
| Table usage REF | 197 |
| Table usage RELATION | 134 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 19 |
| Table usage VAR | 610 |
| Table usage WRITE | 101 |
| Source effect error | 12 |
| Source effect exit | 56 |
| Source effect record_filter | 51 |
| Source effect record_lookup | 12 |
| Source effect record_validation | 8 |
| Source effect record_write | 3 |

## 3. Procedure call paths

### Codeunit 21.CheckAllowedPostingDate

- Depth: 0
- Call path: Codeunit 21.CheckAllowedPostingDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 313 | READ | 1 |
| Table 91 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:319-321` — `WITH ItemJnlLine DO BEGIN
        IF (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D) THEN BEGIN
          InvtSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:322` — `GLSetup.GET;`

---

### Codeunit 21.CheckBins

- Depth: 0
- Call path: Codeunit 21.CheckBins
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:349-351` — `WITH ItemJnlLine DO BEGIN
        IF ("Item Charge No." <> '') OR ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR (Quantity = 0) THEN
          EXIT;`
- **exit** — IF ("Drop Shipment" OR OnlyStopTime OR ("Quantity (Base)" = 0) OR Adjustment OR CalledFromAdjustment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:360` — `EXIT;`
- **exit** — IF (NOT Location."Bin Mandatory" OR Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:364` — `EXIT;`
- **exit** — IF (("Entry Type" = "Entry Type"::Output) AND NOT LastOutputOperation(ItemJnlLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:367` — `EXIT;`

---

### Codeunit 21.CheckDimensions

- Depth: 0
- Call path: Codeunit 21.CheckDimensions
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | REF | 1 |
| Table 27 | REF | 1 |
| Table 99000754 | REF | 1 |

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:379-382` — `WITH ItemJnlLine DO
        IF NOT IsValueEntryForDeletedItem AND NOT Correction AND NOT CalledFromAdjustment THEN BEGIN
          IF NOT DimMgt.CheckDimIDComb("Dimension Set ID") THEN
            ERROR(DimCombBlockedErr,"Journal Template Name","Journal Batch Name","Line No.",DimMgt.GetDimCombErr);`
- **error** — IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) THEN → IF ("Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:392` — `ERROR(DimCausedErr,"Journal Template Name","Journal Batch Name","Line No.",DimMgt.GetDimValuePostingErr);`
- **error** — IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:393` — `ERROR(DimMgt.GetDimValuePostingErr);`
- **error** — IF (("Entry Type" = "Entry Type"::Transfer) AND
             ("Value Entry Type" <> "Value Entry Type"::Revaluation)) THEN → IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) THEN → IF ("Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:400` — `ERROR(DimCausedErr,"Journal Template Name","Journal Batch Name","Line No.",DimMgt.GetDimValuePostingErr);`
- **error** — IF (("Entry Type" = "Entry Type"::Transfer) AND
             ("Value Entry Type" <> "Value Entry Type"::Revaluation)) THEN → IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:401` — `ERROR(DimMgt.GetDimValuePostingErr);`

---

### Codeunit 21.CheckFindProdOrderLine

- Depth: 0
- Call path: Codeunit 21.CheckFindProdOrderLine
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:205` — `EXIT(FINDFIRST);`

---

### Codeunit 21.CheckPhysInventory

- Depth: 0
- Call path: Codeunit 21.CheckPhysInventory
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 21.CheckWarehouse

- Depth: 0
- Call path: Codeunit 21.CheckWarehouse
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 4 |
| Table 5407 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF ((ItemJnlLine.Quantity = 0) OR
         (ItemJnlLine."Item Charge No." <> '') OR
         (ItemJnlLine."Value Entry Type" IN
          [ItemJnlLine."Value Entry Type"::Revaluation,ItemJnlLine."Value Entry Type"::Rounding]) OR
         ItemJnlLine.Adjustment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:229` — `EXIT;`
- **exit** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:233` — `EXIT;`
- **record_filter** — CASE (ItemJnlLine."Entry Type") = ItemJnlLine."Entry Type"::Output → IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) THEN → IF (ItemJnlLine."Applies-to Entry" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:241` — `ReservationEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (ItemJnlLine."Entry Type") = ItemJnlLine."Entry Type"::Output → IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) THEN → IF (ItemJnlLine."Applies-to Entry" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:242` — `ReservationEntry.SETRANGE("Lot No.");`
- **error** — IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:275-282` — `ERROR(
          Text012,
          ItemJnlLine.FIELDCAPTION("Entry Type"),
          ItemJnlLine."Entry Type",
          ItemJnlLine.FIELDCAPTION("Order No."),
          ItemJnlLine."Order No.",
          ItemJnlLine.FIELDCAPTION("Order Line No."),
          ItemJnlLine."Order Line No.");`

---

### Codeunit 21.GetLocation

- Depth: 0
- Call path: Codeunit 21.GetLocation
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
  - Evidence: `Codeunit21.txt:196` — `Location.GET(LocationCode);`

---

### Codeunit 21.RunCheck

- Depth: 0
- Call path: Codeunit 21.RunCheck
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 27 | READ | 1 |
| Table 32 | READ | 1 |
| Table 99000754 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:55-58` — `WITH ItemJnlLine DO BEGIN
        IF EmptyLine THEN BEGIN
          IF NOT IsValueEntryForDeletedItem THEN
            EXIT;`
- **record_validation** — IF (Item.GET("Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:64` — `Item.TESTFIELD("Base Unit of Measure");`
- **record_lookup** — IF (InvtSetup."Location Mandatory" AND
           ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND
           (Quantity <> 0) AND
           NOT Adjustment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:91` — `Rec_Location.GET("Location Code");`
- **error** — IF (InvtSetup."Location Mandatory" AND
           ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND
           (Quantity <> 0) AND
           NOT Adjustment) THEN → IF ((Rec_Location.Ownership) AND (Owner = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:93` — `ERROR('Location %1 harus isi Owner.', "Location Code");`
- **error** — IF (Location.IsInTransit("Location Code") AND
           (("Entry Type" <> "Entry Type"::Transfer) OR
            ("Order Type" <> "Order Type"::Transfer))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:106` — `ERROR(UseInTransitLocationErr,"Location Code");`
- **error** — IF (NOT "Phys. Inventory") THEN → IF ("Entry Type" = "Entry Type"::Output) THEN → IF (("Output Quantity (Base)" = 0) AND ("Scrap Quantity (Base)" = 0) AND
               TimeIsEmpty AND ("Invoiced Qty. (Base)" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:131` — `ERROR(Text007)`
- **error** — IF (NOT "Phys. Inventory") THEN → IF ("Entry Type" = "Entry Type"::Output) ELSE → IF (("Quantity (Base)" = 0) AND ("Invoiced Qty. (Base)" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:134` — `ERROR(Text007);`
- **record_lookup** — IF ("Applies-from Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:150` — `ItemLedgEntry.GET("Applies-from Entry");`
- **record_validation** — IF ("Applies-from Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:151` — `ItemLedgEntry.TESTFIELD("Item No.","Item No.");`
- **record_validation** — IF ("Applies-from Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:152` — `ItemLedgEntry.TESTFIELD("Variant Code","Variant Code");`
- **record_validation** — IF ("Applies-from Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:153` — `ItemLedgEntry.TESTFIELD(Positive,FALSE);`
- **error** — IF ("Applies-from Entry" <> 0) THEN → IF ("Applies-to Entry" = "Applies-from Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:155-158` — `ERROR(
              Text011,
              FIELDCAPTION("Applies-to Entry"),
              FIELDCAPTION("Applies-from Entry"));`
- **record_lookup** — IF (("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND
           NOT ("Value Entry Type" = "Value Entry Type"::Revaluation) AND
           NOT OnlyStopTime) THEN → IF (Subcontracting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:172` — `WorkCenter.GET("Work Center No.");`
- **record_validation** — IF (("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND
           NOT ("Value Entry Type" = "Value Entry Type"::Revaluation) AND
           NOT OnlyStopTime) THEN → IF (Subcontracting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:173` — `WorkCenter.TESTFIELD("Subcontractor No.");`

---

### Codeunit 21.SetCalledFromAdjustment

- Depth: 0
- Call path: Codeunit 21.SetCalledFromAdjustment
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 21.SetCalledFromInvtPutawayPick

- Depth: 0
- Call path: Codeunit 21.SetCalledFromInvtPutawayPick
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 21.WhseOrderHandlingReqd

- Depth: 0
- Call path: Codeunit 21.WhseOrderHandlingReqd
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF (InvtPutAwayLocation) THEN → CASE (ItemJnlLine."Entry Type") = ItemJnlLine."Entry Type"::Output → IF (ItemJnlLine.Quantity >= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:295` — `EXIT(TRUE);`
- **exit** — IF (InvtPutAwayLocation) THEN → CASE (ItemJnlLine."Entry Type") = ItemJnlLine."Entry Type"::Consumption,
          ItemJnlLine."Entry Type"::"Assembly Consumption" → IF (ItemJnlLine.Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:299` — `EXIT(TRUE);`
- **exit** — IF (InvtPickLocation) THEN → CASE (ItemJnlLine."Entry Type") = ItemJnlLine."Entry Type"::Output → IF (ItemJnlLine.Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:307` — `EXIT(TRUE);`
- **exit** — IF (InvtPickLocation) THEN → CASE (ItemJnlLine."Entry Type") = ItemJnlLine."Entry Type"::Consumption,
          ItemJnlLine."Entry Type"::"Assembly Consumption" → IF (ItemJnlLine.Quantity >= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:311` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit21.txt:314` — `EXIT(FALSE);`

---

### Codeunit 408.CheckDimIDComb

- Depth: 1
- Call path: Codeunit 21.CheckDimensions → Codeunit 408.CheckDimIDComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |
| Table 360 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:260` — `TempDimBuf1.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:261` — `TempDimBuf1.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:262` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:263` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:271` — `TempDimBuf1.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:274` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:275` — `EXIT(CheckDimComb);`

---

### Codeunit 408.CheckDimValuePosting

- Depth: 1
- Call path: Codeunit 21.CheckDimensions → Codeunit 408.CheckDimValuePosting
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 352 | READ | 5 |
| Table 480 | READ | 7 |

**Source-level effects by branch**

- **exit** — IF (NOT CheckBlockedDimAndValues(DimSetID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:286` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:287` — `DefaultDim.SETFILTER("Value Posting",'<>%1',DefaultDim."Value Posting"::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:288` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:289` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:291-293` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:295-296` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:298-299` — `REPEAT
                DimSetEntry.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:319` — `EXIT(FALSE);`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:323` — `DimVal.SETRANGE(DimVal."Dimension Code",DefaultDim."Dimension Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:325` — `DimVal.SETFILTER(DimVal.Code,DefaultDim."Prohibit Dimension Value Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:327` — `DimVal.SETRANGE(DimVal.Code,DimSetEntry."Dimension Value Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN → IF (DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:332` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') THEN → IF (NOT DimSetEntry.FINDFIRST OR
                           (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:362` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') ELSE → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:379` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"No Code" → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:399` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:407` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:408` — `EXIT(TRUE);`

---

### Codeunit 408.GetDimCombErr

- Depth: 1
- Call path: Codeunit 21.CheckDimensions → Codeunit 408.GetDimCombErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:551` — `EXIT(DimCombErr);`

---

### Codeunit 408.GetDimValuePostingErr

- Depth: 1
- Call path: Codeunit 21.CheckDimensions → Codeunit 408.GetDimValuePostingErr
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1011` — `EXIT(DimValuePostingErr);`

---

### Codeunit 5777.WhseLinesExist

- Depth: 1
- Call path: Codeunit 21.CheckWarehouse → Codeunit 5777.WhseLinesExist
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 20

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 7 |
| Table 7317 | READ | 6 |
| Table 7321 | READ | 6 |
| Table 37 | REF | 4 |
| Table 39 | REF | 4 |
| Table 5741 | REF | 2 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:396-397` — `WhseRcptLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:398` — `WhseRcptLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:399` — `WhseRcptLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:400` — `WhseRcptLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:401` — `WhseRcptLine.SETRANGE("Source Line No.",SourceLineNo);`
- **exit** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN → IF (NOT WhseRcptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:404` — `EXIT(TRUE);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:415-416` — `WhseShptLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:417` — `WhseShptLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:418` — `WhseShptLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:419` — `WhseShptLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:420` — `WhseShptLine.SETRANGE("Source Line No.",SourceLineNo);`
- **exit** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN → IF (NOT WhseShptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:423` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:427-428` — `WhseActivLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:429` — `WhseActivLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:430` — `WhseActivLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:431` — `WhseActivLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:432` — `WhseActivLine.SETRANGE("Source Line No.",SourceLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:433` — `WhseActivLine.SETRANGE("Source Subline No.",SourceSublineNo);`
- **exit** — IF (NOT WhseActivLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:436` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5777.txt:440` — `EXIT(FALSE);`

---

### Codeunit 7302.CheckInbBin

- Depth: 1
- Call path: Codeunit 21.CheckBins → Codeunit 7302.CheckInbBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:786-790` — `Bin.FIELDERROR(
          "Block Movement",
          STRSUBSTNO(
            Text000,
            Bin."Block Movement"));`

---

### Codeunit 7302.CheckOutbBin

- Depth: 1
- Call path: Codeunit 21.CheckBins → Codeunit 7302.CheckOutbBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7302.txt:763-767` — `Bin.FIELDERROR(
          "Block Movement",
          STRSUBSTNO(
            Text000,
            Bin."Block Movement"));`

---

### Codeunit 99000831.InitFilterAndSortingLookupFor

- Depth: 1
- Call path: Codeunit 21.CheckWarehouse → Codeunit 99000831.InitFilterAndSortingLookupFor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:448` — `FilterReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:449-452` — `FilterReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — IF (SetFilters) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000831.txt:454` — `FilterReservEntry.SETRANGE("Reservation Status",FilterReservEntry."Reservation Status"::Reservation);`

---

### Codeunit 99000835.FilterReservFor

- Depth: 1
- Call path: Codeunit 21.CheckWarehouse → Codeunit 99000835.FilterReservFor
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 8 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:103` — `FilterReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:104` — `FilterReservEntry.SETRANGE("Source Subtype",ItemJnlLine."Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:105` — `FilterReservEntry.SETRANGE("Source ID",ItemJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:106` — `FilterReservEntry.SETRANGE("Source Batch Name",ItemJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:107` — `FilterReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:108` — `FilterReservEntry.SETRANGE("Source Ref. No.",ItemJnlLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:110` — `FilterReservEntry.SETRANGE("Serial No.",ItemJnlLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000835.txt:111` — `FilterReservEntry.SETRANGE("Lot No.",ItemJnlLine."Lot No.");`

---

### Table 14.IsInTransit

- Depth: 1
- Call path: Codeunit 21.RunCheck → Table 14.IsInTransit
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (Location.GET(LocationCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table14.txt:677` — `EXIT(Location."Use As In-Transit");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table14.txt:678` — `EXIT(FALSE);`

---

### Table 5814.IsValidDate

- Depth: 1
- Call path: Codeunit 21.RunCheck → Table 5814.IsValidDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5814 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5814.txt:75` — `InvtPeriod.SETFILTER("Ending Date",'>=%1',EndingDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5814.txt:76` — `InvtPeriod.SETRANGE(Closed,TRUE);`
- **exit** — IF (InvtPeriod.FINDLAST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5814.txt:80` — `EXIT(TRUE);`

---

### Table 5814.ShowError

- Depth: 1
- Call path: Codeunit 21.RunCheck → Table 5814.ShowError
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5814.txt:85` — `ERROR(Text003,CALCDATE('<+1D>',PostingDate),TABLECAPTION);`

---

### Table 83.LastOutputOperation

- Depth: 1
- Call path: Codeunit 21.CheckWarehouse → Table 83.LastOutputOperation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5409 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT ProdOrderRtngLine.GET(
               ProdOrderRtngLine.Status::Released,"Order No.",
               "Routing Reference No.","Routing No.","Operation No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table83.txt:2258-2260` — `ProdOrderRtngLine.GET(
              ProdOrderRtngLine.Status::Finished,"Order No.",
              "Routing Reference No.","Routing No.","Operation No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table83.txt:2269` — `EXIT(Operation);`

---

### Codeunit 22.NextOperationExist

- Depth: 2
- Call path: Codeunit 21.CheckWarehouse → Table 83.LastOutputOperation → Codeunit 22.NextOperationExist
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit22.txt:4031` — `EXIT(ProdOrderRtngLine."Next Operation No." <> '');`

---

### Codeunit 408.CheckBlockedDimAndValues

- Depth: 2
- Call path: Codeunit 21.CheckDimensions → Codeunit 408.CheckDimValuePosting → Codeunit 408.CheckBlockedDimAndValues
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 480 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (DimSetID = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1120` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1121` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1122` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1129` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1132` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimComb

- Depth: 2
- Call path: Codeunit 21.CheckDimensions → Codeunit 408.CheckDimIDComb → Codeunit 408.CheckDimComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Source-level effects by branch**

- **exit** — IF (TempDimCombEmpty) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:447` — `EXIT(TRUE);`
- **exit** — IF (NOT TempDimBuf1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:450` — `EXIT(TRUE);`
- **record_filter** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:463` — `DimComb.SETFILTER("Dimension 1 Code",DimFilter);`
- **record_filter** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:464` — `DimComb.SETFILTER("Dimension 2 Code",DimFilter);`
- **exit** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:469` — `EXIT(FALSE);`
- **record_filter** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:471` — `TempDimBuf1.SETRANGE("Dimension Code",DimComb."Dimension 1 Code");`
- **record_lookup** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:472` — `TempDimBuf1.FINDFIRST;`
- **record_filter** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:475` — `TempDimBuf1.SETRANGE("Dimension Code",DimComb."Dimension 2 Code");`
- **record_lookup** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:476` — `TempDimBuf1.FINDFIRST;`
- **exit** — IF (NOT FilterTooLong) ELSE → IF (NOT
                 CheckDimValueComb(
                   TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",
                   CurrentDimCode,CurrentDimValCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:482` — `EXIT(FALSE);`
- **exit** — IF (NOT FilterTooLong) ELSE → IF (NOT
                 CheckDimValueComb(
                   CurrentDimCode,CurrentDimValCode,
                   TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:488` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:491` — `EXIT(TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:497` — `TempDimBuf1.DELETE;`
- **record_lookup** — IF (TempDimBuf1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:499-506` — `REPEAT
            IF CurrentDimCode > TempDimBuf1."Dimension Code" THEN BEGIN
              IF DimComb.GET(TempDimBuf1."Dimension Code",CurrentDimCode) THEN BEGIN
                IF DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked THEN BEGIN
                  DimCombErr :=
                    STRSUBSTNO(
                      Text000,
                      TempDimBuf1."Dimension Code",CurrentDimCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:507` — `EXIT(FALSE);`
- **exit** — IF (NOT
                   CheckDimValueComb(
                     TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",
                     CurrentDimCode,CurrentDimValCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:514` — `EXIT(FALSE);`
- **exit** — IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) THEN → IF (DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:523` — `EXIT(FALSE);`
- **exit** — IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) THEN → IF (NOT
                   CheckDimValueComb(
                     CurrentDimCode,CurrentDimValCode,TempDimBuf1."Dimension Code",
                     TempDimBuf1."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:530` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:535` — `EXIT(TRUE);`

---

### Codeunit 7302.GetBin

- Depth: 2
- Call path: Codeunit 21.CheckBins → Codeunit 7302.CheckInbBin → Codeunit 7302.GetBin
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

### Codeunit 7302.GetLocation

- Depth: 2
- Call path: Codeunit 21.CheckBins → Codeunit 7302.CheckInbBin → Codeunit 7302.GetLocation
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

### Table 377.TranslateObject

- Depth: 2
- Call path: Codeunit 21.CheckDimensions → Codeunit 408.CheckDimValuePosting → Table 377.TranslateObject
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (Object.GET(ObjectType,ObjectID)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table377.txt:56` — `EXIT(Object."Object Caption");`

---

### Codeunit 408.CheckDim

- Depth: 3
- Call path: Codeunit 21.CheckDimensions → Codeunit 408.CheckDimValuePosting → Codeunit 408.CheckBlockedDimAndValues → Codeunit 408.CheckDim
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Dim.GET(DimCode)) THEN → IF (Dim.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1074` — `EXIT(FALSE);`
- **exit** — IF (Dim.GET(DimCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1079` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1081` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimValue

- Depth: 3
- Call path: Codeunit 21.CheckDimensions → Codeunit 408.CheckDimValuePosting → Codeunit 408.CheckBlockedDimAndValues → Codeunit 408.CheckDimValue
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) THEN → IF (DimVal.Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1094` — `EXIT(FALSE);`
- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) THEN → IF (NOT (DimVal."Dimension Value Type" IN
                  [DimVal."Dimension Value Type"::Standard,
                   DimVal."Dimension Value Type"::"Begin-Total"])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1103` — `EXIT(FALSE);`
- **exit** — IF ((DimCode <> '') AND (DimValCode <> '')) THEN → IF (DimVal.GET(DimCode,DimValCode)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1109` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:1112` — `EXIT(TRUE);`

---

### Codeunit 408.CheckDimValueComb

- Depth: 3
- Call path: Codeunit 21.CheckDimensions → Codeunit 408.CheckDimIDComb → Codeunit 408.CheckDimComb → Codeunit 408.CheckDimValueComb
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 351 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (DimValComb.GET(Dim1,Dim1Value,Dim2,Dim2Value)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:544` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit408.txt:546` — `EXIT(TRUE);`

---

## 4. Condition-to-data lineage

### Codeunit 21.CheckAllowedPostingDate

IF condition: USERID <> ''
- Source: Codeunit21.txt:323
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(USERID)
- Source: Codeunit21.txt:324
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: Codeunit21.txt:328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True
    - AllowPostingFrom := UserSetup."Allow Posting From" (source line 325)
      - Upstream UserSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := UserSetup."Allow Posting To" (source line 326)
      - Upstream UserSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
  - Incoming path 3: IF (USERID <> '') = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllowPostingTo = 0D
- Source: Codeunit21.txt:332
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 330)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 330)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 3: IF (USERID <> '') = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 330)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting Date" < AllowPostingFrom) OR ("Posting Date" > AllowPostingTo)
- Source: Codeunit21.txt:335
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (AllowPostingTo = 0D) = True
    - AllowPostingFrom := GLSetup."Allow Posting From" (source line 329)
      - Upstream GLSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := 12319999D (source line 333)
  - Incoming path 2: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (AllowPostingTo = 0D) = True
    - AllowPostingFrom := GLSetup."Allow Posting From" (source line 329)
      - Upstream GLSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := 12319999D (source line 333)
  - Incoming path 3: IF (USERID <> '') = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (AllowPostingTo = 0D) = True
    - AllowPostingFrom := GLSetup."Allow Posting From" (source line 329)
      - Upstream GLSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := 12319999D (source line 333)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.CheckBins

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: Codeunit21.txt:353
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory" AND NOT Location."Directed Put-away and Pick"
- Source: Codeunit21.txt:355
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Drop Shipment" OR OnlyStopTime OR ("Quantity (Base)" = 0) OR Adjustment OR CalledFromAdjustment
- Source: Codeunit21.txt:359
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Bin Mandatory" AND NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: OnlyStopTime, Adjustment, CalledFromAdjustment
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Bin Mandatory" AND NOT Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: OnlyStopTime, Adjustment, CalledFromAdjustment
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::Transfer) = False
    - Unresolved incoming values: OnlyStopTime, Adjustment, CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Bin Mandatory" OR Location."Directed Put-away and Pick"
- Source: Codeunit21.txt:363
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Bin Mandatory" AND NOT Location."Directed Put-away and Pick") = True -> IF ("Drop Shipment" OR OnlyStopTime OR ("Quantity (Base)" = 0) OR Adjustment OR CalledFromAdjustment) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Bin Mandatory" AND NOT Location."Directed Put-away and Pick") = False -> IF ("Drop Shipment" OR OnlyStopTime OR ("Quantity (Base)" = 0) OR Adjustment OR CalledFromAdjustment) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Directed Put-away and Pick"
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF ("Drop Shipment" OR OnlyStopTime OR ("Quantity (Base)" = 0) OR Adjustment OR CalledFromAdjustment) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Directed Put-away and Pick"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::Output) AND NOT LastOutputOperation(ItemJnlLine)
- Source: Codeunit21.txt:366
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Bin Mandatory" AND NOT Location."Directed Put-away and Pick") = True -> IF ("Drop Shipment" OR OnlyStopTime OR ("Quantity (Base)" = 0) OR Adjustment OR CalledFromAdjustment) = True -> IF (NOT Location."Bin Mandatory" OR Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: ItemJnlLine
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Bin Mandatory" AND NOT Location."Directed Put-away and Pick") = False -> IF ("Drop Shipment" OR OnlyStopTime OR ("Quantity (Base)" = 0) OR Adjustment OR CalledFromAdjustment) = True -> IF (NOT Location."Bin Mandatory" OR Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: ItemJnlLine
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF ("Drop Shipment" OR OnlyStopTime OR ("Quantity (Base)" = 0) OR Adjustment OR CalledFromAdjustment) = True -> IF (NOT Location."Bin Mandatory" OR Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: ItemJnlLine
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.CheckDimensions

IF condition: NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")
- Source: Codeunit21.txt:390
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableID, No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." <> 0
- Source: Codeunit21.txt:391
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type"::Revaluation)
- Source: Codeunit21.txt:395
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = True
  - Incoming path 2: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = False
  - Incoming path 3: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb("Dimension Set ID")
- Source: Codeunit21.txt:398
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True
  - Incoming path 2: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True
  - Incoming path 3: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." <> 0
- Source: Codeunit21.txt:399
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True -> IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) = True
  - Incoming path 2: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True -> IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) = True
  - Incoming path 3: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True -> IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.CheckPhysInventory

IF condition: ("Entry Type" = "Entry Type"::"Positive Adjmt.") AND            ("Qty. (Phys. Inventory)" - "Qty. (Calculated)" <> Quantity)
- Source: Codeunit21.txt:420
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::"Negative Adjmt.") AND            ("Qty. (Calculated)" - "Qty. (Phys. Inventory)" <> Quantity)
- Source: Codeunit21.txt:428
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND            ("Qty. (Phys. Inventory)" - "Qty. (…) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND            ("Qty. (Phys. Inventory)" - "Qty. (…) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.CheckWarehouse

IF condition: (ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLine."Value Entry Type" IN           [ItemJnlLine."Value Entry Type"::Revaluation,ItemJnlLine."Value Entry Type"::Rounding]) OR          ItemJ…
- Source: Codeunit21.txt:223
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
  - ItemJnlLine -> Table 83 (Item Journal Line).Item Charge No. [Field 5801, Code20]
  - ItemJnlLine -> Table 83 (Item Journal Line).Value Entry Type [Field 5800, Option]
  - ItemJnlLine -> Table 83 (Item Journal Line).Adjustment [Field 5818, Boolean]
- Option member: Value Entry Type::Revaluation - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Option member: Value Entry Type::Rounding - resolved; allowed values: Direct Cost, Revaluation, Rounding, Indirect Cost, Variance
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJnlLine.Quantity, ItemJnlLine."Item Charge No.", ItemJnlLine."Value Entry Type", ItemJnlLine.Adjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit21.txt:232
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemJnlLine."Entry Type"
- Source: Codeunit21.txt:235
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseOrderHandlingReqd(ItemJnlLine,Location)
- Source: Codeunit21.txt:237
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output)
    - Unresolved incoming values: ItemJnlLine, Location
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Applies-to Entry" = 0
- Source: Codeunit21.txt:238
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Applies-to Entry [Field 29, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True
    - Unresolved incoming values: ItemJnlLine."Applies-to Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservationEntry.FINDSET
- Source: Codeunit21.txt:243
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True -> IF (ItemJnlLine."Applies-to Entry" = 0) = True
    - Unresolved incoming values: ReservationEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseOrderHandlingReqd(ItemJnlLine,Location)
- Source: Codeunit21.txt:252
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Consumption)
    - Unresolved incoming values: ItemJnlLine, Location
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseValidateSourceLine.WhseLinesExist(                  DATABASE::"Prod. Order Component",                  3,                  ItemJnlLine."Order No.",                  ItemJnlLine."Order Line No.",                  ItemJnlLine."Prod. Ord…
- Source: Codeunit21.txt:253
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Order No. [Field 91, Code20]
  - ItemJnlLine -> Table 83 (Item Journal Line).Order Line No. [Field 92, Integer]
  - ItemJnlLine -> Table 83 (Item Journal Line).Prod. Order Comp. Line No. [Field 5884, Integer]
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Consumption) -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True
    - Unresolved incoming values: DATABASE, ItemJnlLine."Order No.", ItemJnlLine."Order Line No.", ItemJnlLine."Prod. Order Comp. Line No.", ItemJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseOrderHandlingReqd(ItemJnlLine,Location)
- Source: Codeunit21.txt:263
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::"Assembly Consumption")
    - Unresolved incoming values: ItemJnlLine, Location
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseValidateSourceLine.WhseLinesExist(                  DATABASE::"Assembly Line",                  AssemblyLine."Document Type"::Order,                  ItemJnlLine."Order No.",                  ItemJnlLine."Order Line No.",              …
- Source: Codeunit21.txt:264
- Table field references:
  - AssemblyLine -> Table 901 (Assembly Line).Document Type [Field 1, Option]
  - ItemJnlLine -> Table 83 (Item Journal Line).Order No. [Field 91, Code20]
  - ItemJnlLine -> Table 83 (Item Journal Line).Order Line No. [Field 92, Integer]
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, , , Blanket Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::"Assembly Consumption") -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True
    - Unresolved incoming values: DATABASE, AssemblyLine."Document Type", ItemJnlLine."Order No.", ItemJnlLine."Order Line No.", ItemJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: Codeunit21.txt:274
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True -> IF (ItemJnlLine."Applies-to Entry" = 0) = True -> IF (ReservationEntry.FINDSET) = True
    - ShowError := ItemJnlLine.LastOutputOperation(ItemJnlLine) (source line 249)
      - Upstream ItemJnlLine has no tracked assignment on this path
  - Incoming path 2: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True -> IF (ItemJnlLine."Applies-to Entry" = 0) = True -> IF (ReservationEntry.FINDSET) = False
    - ShowError := ItemJnlLine.LastOutputOperation(ItemJnlLine) (source line 249)
      - Upstream ItemJnlLine has no tracked assignment on this path
  - Incoming path 3: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True -> IF (ItemJnlLine."Applies-to Entry" = 0) = False
    - Unresolved incoming values: ShowError
  - 41 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.GetLocation

IF condition: LocationCode = ''
- Source: Codeunit21.txt:192
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: Codeunit21.txt:195
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.RunCheck

IF condition: NOT OnlyStopTime
- Source: Codeunit21.txt:60
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyStopTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET("Item No.")
- Source: Codeunit21.txt:63
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyStopTime) = True
  - Incoming path 2: IF (NOT OnlyStopTime) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Date" <> NORMALDATE("Posting Date")
- Source: Codeunit21.txt:68
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = True
  - Incoming path 2: IF (NOT OnlyStopTime) = False -> IF (Item.GET("Item No.")) = True
  - Incoming path 3: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT InvtPeriod.IsValidDate("Posting Date")
- Source: Codeunit21.txt:73
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - Incoming path 2: IF (NOT OnlyStopTime) = False -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - Incoming path 3: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Date" <> 0D
- Source: Codeunit21.txt:76
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True
  - Incoming path 2: IF (NOT OnlyStopTime) = False -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True
  - Incoming path 3: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Date" <> NORMALDATE("Document Date")
- Source: Codeunit21.txt:77
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - Incoming path 2: IF (NOT OnlyStopTime) = False -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - Incoming path 3: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvtSetup."Location Mandatory" AND            ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND            (Quantity <> 0) AND            NOT Adjustment
- Source: Codeunit21.txt:82
- Table field references:
  - InvtSetup -> Table 313 (Inventory Setup).Location Mandatory [Field 3, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF ("Document Date" <> NORMALDATE("Document Date")) = True
    - Unresolved incoming values: InvtSetup."Location Mandatory", Quantity, Adjustment
  - Incoming path 2: IF (NOT OnlyStopTime) = False -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF ("Document Date" <> NORMALDATE("Document Date")) = True
    - Unresolved incoming values: InvtSetup."Location Mandatory", Quantity, Adjustment
  - Incoming path 3: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF ("Document Date" <> NORMALDATE("Document Date")) = True
    - Unresolved incoming values: InvtSetup."Location Mandatory", Quantity, Adjustment
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Type <> Type::Resource) AND (Item.Type = Item.Type::Inventory)
- Source: Codeunit21.txt:87
- Table field references:
  - Item -> Table 27 (Item).Type [Field 10, Option]
- Option member: Type::Inventory - resolved; allowed values: Inventory, Service
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF ("Document Date" <> NORMALDATE("Document Date")) = True -> IF (InvtSetup."Location Mandatory" AND            ("Value Entry Type" = "Value Entry Type"::"Direct Cos…) = True
    - Unresolved incoming values: Type, Item.Type
  - Incoming path 2: IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF ("Document Date" <> NORMALDATE("Document Date")) = True -> IF (InvtSetup."Location Mandatory" AND            ("Value Entry Type" = "Value Entry Type"::"Direct Cos…) = True
    - Unresolved incoming values: Type, Item.Type
  - Incoming path 3: IF (Item.GET("Item No.")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF ("Document Date" <> NORMALDATE("Document Date")) = True -> IF (InvtSetup."Location Mandatory" AND            ("Value Entry Type" = "Value Entry Type"::"Direct Cos…) = True
    - Unresolved incoming values: Type, Item.Type
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Rec_Location.Ownership) AND (Owner = '')
- Source: Codeunit21.txt:92
- Table field references:
  - Rec_Location -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF ("Document Date" <> NORMALDATE("Document Date")) = True -> IF (InvtSetup."Location Mandatory" AND            ("Value Entry Type" = "Value Entry Type"::"Direct Cos…) = True -> IF ((Type <> Type::Resource) AND (Item.Type = Item.Type::Inventory)) = True
    - Unresolved incoming values: Rec_Location.Ownership, Owner
  - Incoming path 2: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF ("Document Date" <> NORMALDATE("Document Date")) = True -> IF (InvtSetup."Location Mandatory" AND            ("Value Entry Type" = "Value Entry Type"::"Direct Cos…) = True -> IF ((Type <> Type::Resource) AND (Item.Type = Item.Type::Inventory)) = True
    - Unresolved incoming values: Rec_Location.Ownership, Owner
  - Incoming path 3: IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True -> IF ("Document Date" <> NORMALDATE("Document Date")) = True -> IF (InvtSetup."Location Mandatory" AND            ("Value Entry Type" = "Value Entry Type"::"Direct Cos…) = True -> IF ((Type <> Type::Resource) AND (Item.Type = Item.Type::Inventory)) = True
    - Unresolved incoming values: Rec_Location.Ownership, Owner
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: Codeunit21.txt:96
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR             ("Order Type" <> "Order Type"::Transfer))
- Source: Codeunit21.txt:102
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE 
  - Incoming path 2: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE 
  - Incoming path 3: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]
- Source: Codeunit21.txt:110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE 
  - Incoming path 2: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE 
  - Incoming path 3: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: Codeunit21.txt:113
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE 
  - Incoming path 2: CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE 
  - Incoming path 3: CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND              ("Item Charge No." = '') AND              NOT Adjustment
- Source: Codeunit21.txt:114
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Adjustment
  - Incoming path 2: CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Adjustment
  - Incoming path 3: CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Adjustment
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity < 0
- Source: Codeunit21.txt:120
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND              ("Item Charge No." = '') …) = True -> CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 2: CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND              ("Item Charge No." = '') …) = True -> CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 3: CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND              ("Item Charge No." = '') …) = True -> CASE 
    - Unresolved incoming values: Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity <> "Invoiced Quantity"
- Source: Codeunit21.txt:122
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND              ("Item Charge No." = '') …) = True -> CASE  -> IF (Quantity < 0) = True -> CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: Quantity
  - Incoming path 3: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND              ("Item Charge No." = '') …) = True -> CASE  -> IF (Quantity < 0) = True -> CASE 
    - Unresolved incoming values: Quantity
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT "Phys. Inventory"
- Source: Codeunit21.txt:126
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Output
- Source: Codeunit21.txt:127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True
  - Incoming path 3: CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Output Quantity (Base)" = 0) AND ("Scrap Quantity (Base)" = 0) AND                TimeIsEmpty AND ("Invoiced Qty. (Base)" = 0)
- Source: Codeunit21.txt:128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True -> IF ("Entry Type" = "Entry Type"::Output) = True
    - Unresolved incoming values: TimeIsEmpty
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True -> IF ("Entry Type" = "Entry Type"::Output) = True
    - Unresolved incoming values: TimeIsEmpty
  - Incoming path 3: CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True -> IF ("Entry Type" = "Entry Type"::Output) = True
    - Unresolved incoming values: TimeIsEmpty
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Quantity (Base)" = 0) AND ("Invoiced Qty. (Base)" = 0)
- Source: Codeunit21.txt:133
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True -> IF ("Entry Type" = "Entry Type"::Output) = False
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True -> IF ("Entry Type" = "Entry Type"::Output) = False
  - Incoming path 3: CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True -> IF ("Entry Type" = "Entry Type"::Output) = False
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" <> "Entry Type"::Output
- Source: Codeunit21.txt:141
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Applies-from Entry" <> 0
- Source: Codeunit21.txt:149
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Entry Type" <> "Entry Type"::Output) = True -> CASE 
  - Incoming path 2: CASE  -> CASE  -> IF ("Entry Type" <> "Entry Type"::Output) = True -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Applies-to Entry" = "Applies-from Entry"
- Source: Codeunit21.txt:154
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Entry Type" <> "Entry Type"::Output) = True -> CASE  -> IF ("Applies-from Entry" <> 0) = True
  - Incoming path 2: CASE  -> CASE  -> IF ("Entry Type" <> "Entry Type"::Output) = True -> CASE  -> IF ("Applies-from Entry" <> 0) = True
  - Incoming path 3: CASE  -> CASE  -> IF ("Applies-from Entry" <> 0) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND            NOT ("Value Entry Type" = "Value Entry Type"::Revaluation) AND            NOT OnlyStopTime
- Source: Codeunit21.txt:161
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: OnlyStopTime
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::Output) AND              CheckFindProdOrderLine(ProdOrderLine,"Order No.","Order Line No.")
- Source: Codeunit21.txt:167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND            NOT ("Value Entry…) = True
    - Unresolved incoming values: ProdOrderLine
  - Incoming path 2: CASE  -> CASE  -> IF (("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND            NOT ("Value Entry…) = True
    - Unresolved incoming values: ProdOrderLine
  - Incoming path 3: CASE  -> CASE  -> IF (("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND            NOT ("Value Entry…) = True
    - Unresolved incoming values: ProdOrderLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Subcontracting
- Source: Codeunit21.txt:171
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND            NOT ("Value Entry…) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              CheckFindProdOrderLine(ProdOrderLine,"Order …) = True -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 2: CASE  -> CASE  -> IF (("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND            NOT ("Value Entry…) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              CheckFindProdOrderLine(ProdOrderLine,"Order …) = True -> CASE 
    - Unresolved incoming values: Subcontracting
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: Subcontracting
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CalledFromInvtPutawayPick
- Source: Codeunit21.txt:175
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND            NOT ("Value Entry…) = True -> IF (("Entry Type" = "Entry Type"::Output) AND              CheckFindProdOrderLine(ProdOrderLine,"Order …) = True -> CASE  -> IF (Subcontracting) = True -> CASE 
    - Unresolved incoming values: CalledFromInvtPutawayPick
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: CalledFromInvtPutawayPick
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: CalledFromInvtPutawayPick
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::"Assembly Consumption"
- Source: Codeunit21.txt:179
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR ("Item Charge No." <> '')
- Source: Codeunit21.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Inventory Value Per" = "Inventory Value Per"::" "
- Source: Codeunit21.txt:183
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR ("Item Charge No." <> '')) = True
  - Incoming path 2: CASE  -> CASE  -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR ("Item Charge No." <> '')) = True
  - Incoming path 3: CASE  -> CASE  -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR ("Item Charge No." <> '')) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.WhseOrderHandlingReqd

IF condition: InvtPutAwayLocation
- Source: Codeunit21.txt:291
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvtPutAwayLocation := NOT Location."Require Receive" AND Location."Require Put-away" (source line 290)
      - Upstream Location."Require Receive" has no tracked assignment on this path
      - Upstream Location."Require Put-away" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemJnlLine."Entry Type"
- Source: Codeunit21.txt:292
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine.Quantity >= 0
- Source: Codeunit21.txt:294
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPutAwayLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output)
    - Unresolved incoming values: ItemJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine.Quantity < 0
- Source: Codeunit21.txt:298
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPutAwayLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Consumption,           ItemJnlLine."Entry Ty…
    - Unresolved incoming values: ItemJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvtPickLocation
- Source: Codeunit21.txt:303
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPutAwayLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (ItemJnlLine.Quantity >= 0) = True
    - InvtPickLocation := NOT Location."Require Shipment" AND Location."Require Pick" (source line 302)
      - Upstream Location."Require Shipment" has no tracked assignment on this path
      - Upstream Location."Require Pick" has no tracked assignment on this path
  - Incoming path 2: IF (InvtPutAwayLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (ItemJnlLine.Quantity >= 0) = False
    - InvtPickLocation := NOT Location."Require Shipment" AND Location."Require Pick" (source line 302)
      - Upstream Location."Require Shipment" has no tracked assignment on this path
      - Upstream Location."Require Pick" has no tracked assignment on this path
  - Incoming path 3: IF (InvtPutAwayLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Consumption,           ItemJnlLine."Entry Ty… -> IF (ItemJnlLine.Quantity < 0) = True
    - InvtPickLocation := NOT Location."Require Shipment" AND Location."Require Pick" (source line 302)
      - Upstream Location."Require Shipment" has no tracked assignment on this path
      - Upstream Location."Require Pick" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemJnlLine."Entry Type"
- Source: Codeunit21.txt:304
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine.Quantity < 0
- Source: Codeunit21.txt:306
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPutAwayLocation) = False -> IF (InvtPickLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output)
    - Unresolved incoming values: ItemJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine.Quantity >= 0
- Source: Codeunit21.txt:310
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPutAwayLocation) = False -> IF (InvtPickLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Consumption,           ItemJnlLine."Entry Ty…
    - Unresolved incoming values: ItemJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimIDComb

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValuePosting

IF condition: NOT CheckBlockedDimAndValues(DimSetID)
- Source: Codeunit408.txt:285
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FINDSET
- Source: Codeunit408.txt:297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False
    - Unresolved incoming values: DefaultDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DefaultDim."Value Posting"
- Source: Codeunit408.txt:300
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Value Posting [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')
- Source: Codeunit408.txt:303
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory")
    - Unresolved incoming values: DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:304
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Prohibit Dimension Value Code"<>''
- Source: Codeunit408.txt:322
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Prohibit Dimension Value Code [Field 50001, Code250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False
    - Unresolved incoming values: DefaultDim."Prohibit Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:324
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: Codeunit408.txt:328
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Dimension Value Code" <> ''
- Source: Codeunit408.txt:342
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code")
    - Unresolved incoming values: DefaultDim."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")
- Source: Codeunit408.txt:343
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True
    - Unresolved incoming values: DefaultDim."Dimension Value Code", DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:346
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True -> IF (NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSe…) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:365
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:366
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: Codeunit408.txt:385
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code")
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: Codeunit408.txt:386
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code") -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.WhseLinesExist

IF condition: ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR          ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR          ((SourceType = DATABASE::"Sales Line") A…
- Source: Codeunit5777.txt:390
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseRcptLine.ISEMPTY
- Source: Codeunit5777.txt:402
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True
    - Unresolved incoming values: WhseRcptLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR          ((SourceType = DATABASE::"Sales Line") A…
- Source: Codeunit5777.txt:408
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = True
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
  - Incoming path 2: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = False
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
  - Incoming path 3: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = False
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShptLine.ISEMPTY
- Source: Codeunit5777.txt:421
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = True -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
  - Incoming path 2: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
  - Incoming path 3: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseActivLine.ISEMPTY
- Source: Codeunit5777.txt:434
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = True -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True -> IF (NOT WhseShptLine.ISEMPTY) = True
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - Incoming path 2: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True -> IF (NOT WhseShptLine.ISEMPTY) = True
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - Incoming path 3: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True -> IF (NOT WhseShptLine.ISEMPTY) = True
    - Unresolved incoming values: WhseActivLine.ISEMPTY
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckInbBin

IF condition: Quantity > 0
- Source: Codeunit7302.txt:777
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity < 0
- Source: Codeunit7302.txt:780
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity > 0) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Quantity > 0) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: Codeunit7302.txt:785
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity > 0) = True -> IF (Quantity < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 781)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 2: IF (Quantity > 0) = False -> IF (Quantity < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 781)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 3: IF (Quantity > 0) = True -> IF (Quantity < 0) = False
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Inbound,Bin."Block Movement"::All]) (source line 778)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckOutbBin

IF condition: "Output Quantity" > 0
- Source: Codeunit7302.txt:754
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Output Quantity" < 0
- Source: Codeunit7302.txt:757
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Output Quantity" > 0) = True
  - Incoming path 2: IF ("Output Quantity" > 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: Codeunit7302.txt:762
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Output Quantity" > 0) = True -> IF ("Output Quantity" < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 758)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 2: IF ("Output Quantity" > 0) = False -> IF ("Output Quantity" < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 758)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 3: IF ("Output Quantity" > 0) = True -> IF ("Output Quantity" < 0) = False
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Inbound,Bin."Block Movement"::All]) (source line 755)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.InitFilterAndSortingLookupFor

IF condition: SetFilters
- Source: Codeunit99000831.txt:453
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetFilters
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.IsInTransit

IF condition: Location.GET(LocationCode)
- Source: Table14.txt:676
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5814.IsValidDate

IF condition: InvtPeriod.FINDLAST
- Source: Table5814.txt:77
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtPeriod.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 83.LastOutputOperation

IF condition: NOT ProdOrderRtngLine.GET(                ProdOrderRtngLine.Status::Released,"Order No.",                "Routing Reference No.","Routing No.","Operation No.")
- Source: Table83.txt:2254
- Table field references:
  - ProdOrderRtngLine -> Table 5409 (Prod. Order Routing Line).Status [Field 74, Option]
- Option member: Status::Released - resolved; allowed values: Simulated, Planned, Firm Planned, Released, Finished
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdOrderRtngLine.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Finished
- Source: Table83.txt:2261
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ProdOrderRtngLine.GET(                ProdOrderRtngLine.Status::Released,"Order No.",          …) = True
    - Unresolved incoming values: Finished
  - Incoming path 2: IF (NOT ProdOrderRtngLine.GET(                ProdOrderRtngLine.Status::Released,"Order No.",          …) = False
    - Unresolved incoming values: Finished
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckBlockedDimAndValues

IF condition: DimSetID = 0
- Source: Codeunit408.txt:1119
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDSET
- Source: Codeunit408.txt:1123
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetID = 0) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetID = 0) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimComb

IF condition: NOT TempDimCombInitialized
- Source: Codeunit408.txt:440
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempDimCombInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb.ISEMPTY
- Source: Codeunit408.txt:442
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True
    - Unresolved incoming values: DimComb.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimCombEmpty
- Source: Codeunit408.txt:446
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True
    - TempDimCombEmpty := TRUE (source line 443)
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False
    - Unresolved incoming values: TempDimCombEmpty
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False
    - Unresolved incoming values: TempDimCombEmpty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempDimBuf1.FINDSET
- Source: Codeunit408.txt:449
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimFilter = ''
- Source: Codeunit408.txt:456
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True
    - Unresolved incoming values: DimFilter
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True
    - Unresolved incoming values: DimFilter
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True
    - Unresolved incoming values: DimFilter
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FilterTooLong
- Source: Codeunit408.txt:462
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True
    - Unresolved incoming values: FilterTooLong
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True
    - Unresolved incoming values: FilterTooLong
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True
    - Unresolved incoming values: FilterTooLong
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb.FINDSET
- Source: Codeunit408.txt:465
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = True
    - Unresolved incoming values: DimComb.FINDSET
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = True
    - Unresolved incoming values: DimComb.FINDSET
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = True
    - Unresolved incoming values: DimComb.FINDSET
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",                    CurrentDimCode,CurrentDimValCode)
- Source: Codeunit408.txt:477
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 473)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 474)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 473)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 474)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 473)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 474)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CheckDimValueComb(                    CurrentDimCode,CurrentDimValCode,                    TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code")
- Source: Codeunit408.txt:483
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False -> IF (NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1…) = True
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 2: IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False -> IF (NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1…) = True
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False -> IF (NOT                  CheckDimValueComb(                    TempDimBuf1."Dimension Code",TempDimBuf1…) = True
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimBuf1.FINDSET
- Source: Codeunit408.txt:498
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> CASE 
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - Incoming path 3: CASE 
    - Unresolved incoming values: TempDimBuf1.FINDSET
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                    CheckDimValueComb(                      TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",                      CurrentDimCode,CurrentDimValCode)
- Source: Codeunit408.txt:509
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code", CurrentDimCode, CurrentDimValCode
  - Incoming path 2: CASE 
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code", CurrentDimCode, CurrentDimValCode
  - Incoming path 3: CASE  -> IF (TempDimBuf1.FINDSET) = True -> CASE 
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code", CurrentDimCode, CurrentDimValCode
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")
- Source: Codeunit408.txt:517
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT                    CheckDimValueComb(                      TempDimBuf1."Dimension Code",TempDim…) = True -> CASE 
    - Unresolved incoming values: CurrentDimCode, TempDimBuf1."Dimension Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: CurrentDimCode, TempDimBuf1."Dimension Code"
  - Incoming path 3: CASE 
    - Unresolved incoming values: CurrentDimCode, TempDimBuf1."Dimension Code"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked
- Source: Codeunit408.txt:518
- Table field references:
  - DimComb -> Table 350 (Dimension Combination).Combination Restriction [Field 3, Option]
- Option member: Combination Restriction::Blocked - resolved; allowed values: Limited, Blocked
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT                    CheckDimValueComb(                      TempDimBuf1."Dimension Code",TempDim…) = True -> CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True
    - Unresolved incoming values: DimComb."Combination Restriction"
  - Incoming path 2: CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True
    - Unresolved incoming values: DimComb."Combination Restriction"
  - Incoming path 3: CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True
    - Unresolved incoming values: DimComb."Combination Restriction"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                    CheckDimValueComb(                      CurrentDimCode,CurrentDimValCode,TempDimBuf1."Dimension Code",                      TempDimBuf1."Dimension Value Code")
- Source: Codeunit408.txt:525
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 2: CASE 
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 3: CASE  -> IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) = True -> IF (DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked) = True -> CASE 
    - Unresolved incoming values: CurrentDimCode, CurrentDimValCode, TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - 69 additional incoming paths omitted.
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

### Table 377.TranslateObject

IF condition: Object.GET(ObjectType,ObjectID)
- Source: Table377.txt:55
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ObjectType, ObjectID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDim

IF condition: Dim.GET(DimCode)
- Source: Codeunit408.txt:1070
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Dim.Blocked
- Source: Codeunit408.txt:1071
- Table field references:
  - Dim -> Table 348 (Dimension).Blocked [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Dim.GET(DimCode)) = True
    - Unresolved incoming values: Dim.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValue

IF condition: (DimCode <> '') AND (DimValCode <> '')
- Source: Codeunit408.txt:1088
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimCode, DimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.GET(DimCode,DimValCode)
- Source: Codeunit408.txt:1089
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True
    - Unresolved incoming values: DimCode, DimValCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.Blocked
- Source: Codeunit408.txt:1090
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Blocked [Field 6, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True
    - Unresolved incoming values: DimVal.Blocked
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (DimVal."Dimension Value Type" IN                   [DimVal."Dimension Value Type"::Standard,                    DimVal."Dimension Value Type"::"Begin-Total"])
- Source: Codeunit408.txt:1096
- Table field references:
  - DimVal -> Table 349 (Dimension Value).Dimension Value Type [Field 4, Option]
- Option member: Dimension Value Type::Standard - resolved; allowed values: Standard, Heading, Total, Begin-Total, End-Total
- Option member: Dimension Value Type::Begin-Total - resolved; allowed values: Standard, Heading, Total, Begin-Total, End-Total
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True -> IF (DimVal.Blocked) = True
    - Unresolved incoming values: DimVal."Dimension Value Type"
  - Incoming path 2: IF ((DimCode <> '') AND (DimValCode <> '')) = True -> IF (DimVal.GET(DimCode,DimValCode)) = True -> IF (DimVal.Blocked) = False
    - Unresolved incoming values: DimVal."Dimension Value Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValueComb

IF condition: DimValComb.GET(Dim1,Dim1Value,Dim2,Dim2Value)
- Source: Codeunit408.txt:540
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Dim1, Dim1Value, Dim2, Dim2Value
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 336 — Tracking Specification | DELETE | 1 | 0 |
| Table 337 — Reservation Entry | DELETE | 16 | 1 |
| Table 339 — Item Application Entry | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETE | 1 | 0 |
| Table 352 — Default Dimension | DELETEALL | 1 | 0 |
| Table 480 — Dimension Set Entry | DELETEALL | 1 | 0 |
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 5815 — Inventory Period Entry | DELETEALL | 1 | 0 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 3 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | INSERT | 1 | 0 |
| Table 32 — Item Ledger Entry | INSERT | 2 | 0 |
| Table 337 — Reservation Entry | INSERT | 7 | 1 |
| Table 339 — Item Application Entry | INSERT | 1 | 0 |
| Table 352 — Default Dimension | INSERT | 1 | 0 |
| Table 46 — Item Register | INSERT | 1 | 0 |
| Table 480 — Dimension Set Entry | INSERT | 2 | 0 |
| Table 50035 — Ownership Ledger Entry | INSERT | 1 | 1 |
| Table 5748 — Inventory Comment Line | INSERT | 1 | 1 |
| Table 5802 — Value Entry | INSERT | 3 | 0 |
| Table 5811 — Post Value Entry to G/L | INSERT | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | INSERT | 1 | 0 |
| Table 83 — Item Journal Line | INSERT | 1 | 1 |
| Table 99000849 — Action Message Entry | INSERT | 1 | 0 |
| Table 27 — Item | MODIFY | 1 | 0 |
| Table 32 — Item Ledger Entry | MODIFY | 11 | 0 |
| Table 337 — Reservation Entry | MODIFY | 17 | 1 |
| Table 339 — Item Application Entry | MODIFY | 1 | 0 |
| Table 352 — Default Dimension | MODIFY | 1 | 0 |
| Table 46 — Item Register | MODIFY | 1 | 0 |
| Table 5407 — Prod. Order Component | MODIFY | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | MODIFY | 1 | 0 |
| Table 5410 — Prod. Order Capacity Need | MODIFY | 2 | 0 |
| Table 5802 — Value Entry | MODIFY | 4 | 0 |
| Table 5832 — Capacity Ledger Entry | MODIFY | 1 | 0 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 5410 — Prod. Order Capacity Need | MODIFYALL | 1 | 0 |
| Table 5802 — Value Entry | MODIFYALL | 3 | 0 |
| Table 1003 — Job Planning Line | READ | 3 | 0 |
| Table 110 — Sales Shipment Header | READ | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 14 — Location | READ | 25 | 1 |
| Table 156 — Resource | READ | 1 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 233 — Item Journal Batch | READ | 2 | 0 |
| Table 242 — Source Code Setup | READ | 2 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 17 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | READ | 1 | 0 |
| Table 313 — Inventory Setup | READ | 3 | 0 |
| Table 32 — Item Ledger Entry | READ | 78 | 1 |
| Table 336 — Tracking Specification | READ | 9 | 0 |
| Table 337 — Reservation Entry | READ | 127 | 1 |
| Table 339 — Item Application Entry | READ | 26 | 0 |
| Table 343 — Item Application Entry History | READ | 2 | 0 |
| Table 351 — Dimension Value Combination | READ | 1 | 0 |
| Table 352 — Default Dimension | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 5 | 0 |
| Table 37 — Sales Line | READ | 5 | 0 |
| Table 38 — Purchase Header | READ | 4 | 0 |
| Table 39 — Purchase Line | READ | 4 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 46 — Item Register | READ | 1 | 0 |
| Table 480 — Dimension Set Entry | READ | 44 | 1 |
| Table 50 — Accounting Period | READ | 3 | 0 |
| Table 50035 — Ownership Ledger Entry | READ | 7 | 1 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5405 — Production Order | READ | 7 | 0 |
| Table 5406 — Prod. Order Line | READ | 19 | 0 |
| Table 5407 — Prod. Order Component | READ | 12 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 11 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 13 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 3 | 0 |
| Table 5740 — Transfer Header | READ | 2 | 0 |
| Table 5741 — Transfer Line | READ | 3 | 0 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 1 | 0 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5748 — Inventory Comment Line | READ | 4 | 1 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 24 | 0 |
| Table 5769 — Warehouse Setup | READ | 5 | 0 |
| Table 5802 — Value Entry | READ | 67 | 0 |
| Table 5814 — Inventory Period | READ | 3 | 0 |
| Table 5815 — Inventory Period Entry | READ | 3 | 0 |
| Table 5832 — Capacity Ledger Entry | READ | 2 | 0 |
| Table 5902 — Service Line | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6504 — Serial No. Information | READ | 4 | 0 |
| Table 6505 — Lot No. Information | READ | 4 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 9 | 0 |
| Table 7302 — Bin Content | READ | 42 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 4 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 26 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 12 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 8 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 12 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 9 | 0 |
| Table 7323 — Posted Whse. Shipment Line | READ | 3 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 2 | 0 |
| Table 7354 — Bin | READ | 13 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 82 — Item Journal Template | READ | 2 | 0 |
| Table 83 — Item Journal Line | READ | 13 | 1 |
| Table 900 — Assembly Header | READ | 5 | 0 |
| Table 901 — Assembly Line | READ | 8 | 0 |
| Table 91 — User Setup | READ | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 5 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 99000754 — Work Center | READ | 9 | 0 |
| Table 99000758 — Machine Center | READ | 3 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 4 | 0 |
| Table 99000773 — Family | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 1 | 0 |
| Table 99000849 — Action Message Entry | READ | 15 | 0 |
| Table 1003 — Job Planning Line | REF | 2 | 0 |
| Table 13 — Salesperson/Purchaser | REF | 7 | 0 |
| Table 14 — Location | REF | 7 | 0 |
| Table 15 — G/L Account | REF | 6 | 0 |
| Table 152 — Resource Group | REF | 1 | 0 |
| Table 156 — Resource | REF | 5 | 0 |
| Table 167 — Job | REF | 6 | 0 |
| Table 18 — Customer | REF | 2 | 0 |
| Table 210 — Job Journal Line | REF | 3 | 0 |
| Table 23 — Vendor | REF | 2 | 0 |
| Table 246 — Requisition Line | REF | 2 | 0 |
| Table 27 — Item | REF | 11 | 0 |
| Table 270 — Bank Account | REF | 2 | 0 |
| Table 32 — Item Ledger Entry | REF | 12 | 0 |
| Table 360 — Dimension Buffer | REF | 2 | 0 |
| Table 37 — Sales Line | REF | 16 | 0 |
| Table 39 — Purchase Line | REF | 14 | 0 |
| Table 413 — IC Partner | REF | 2 | 0 |
| Table 5071 — Campaign | REF | 1 | 0 |
| Table 5105 — Customer Template | REF | 1 | 0 |
| Table 5200 — Employee | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 8 | 0 |
| Table 5407 — Prod. Order Component | REF | 12 | 0 |
| Table 5600 — Fixed Asset | REF | 3 | 0 |
| Table 5628 — Insurance | REF | 1 | 0 |
| Table 5714 — Responsibility Center | REF | 1 | 0 |
| Table 5723 — Product Group | REF | 1 | 1 |
| Table 5741 — Transfer Line | REF | 16 | 0 |
| Table 5800 — Item Charge | REF | 2 | 0 |
| Table 5902 — Service Line | REF | 6 | 0 |
| Table 5903 — Service Order Type | REF | 1 | 0 |
| Table 5904 — Service Item Group | REF | 1 | 0 |
| Table 5905 — Service Cost | REF | 1 | 0 |
| Table 5940 — Service Item | REF | 1 | 0 |
| Table 5965 — Service Contract Header | REF | 1 | 0 |
| Table 5968 — Service Contract Template | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 15 | 0 |
| Table 849 — Cash Flow Manual Revenue | REF | 1 | 0 |
| Table 850 — Cash Flow Manual Expense | REF | 1 | 0 |
| Table 900 — Assembly Header | REF | 2 | 0 |
| Table 901 — Assembly Line | REF | 7 | 0 |
| Table 99000754 — Work Center | REF | 7 | 0 |
| Table 99000829 — Planning Component | REF | 3 | 0 |
| Table 14 — Location | RELATION | 23 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 18 — Customer | RELATION | 5 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 23 — Vendor | RELATION | 5 | 0 |
| Table 230 — Source Code | RELATION | 1 | 0 |
| Table 231 — Reason Code | RELATION | 1 | 0 |
| Table 233 — Item Journal Batch | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 22 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 1 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 5 | 0 |
| Table 349 — Dimension Value | RELATION | 5 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 2 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 1 | 0 |
| Table 5405 — Production Order | RELATION | 1 | 0 |
| Table 5406 — Prod. Order Line | RELATION | 1 | 0 |
| Table 5407 — Prod. Order Component | RELATION | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | RELATION | 1 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 14 | 0 |
| Table 7381 — Phys. Invt. Counting Period | RELATION | 1 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 82 — Item Journal Template | RELATION | 1 | 0 |
| Table 92 — Customer Posting Group | RELATION | 1 | 0 |
| Table 93 — Vendor Posting Group | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 2 | 0 |
| Table 99000750 — Work Shift | RELATION | 1 | 0 |
| Table 99000754 — Work Center | RELATION | 2 | 0 |
| Table 99000756 — Work Center Group | RELATION | 1 | 0 |
| Table 99000758 — Machine Center | RELATION | 1 | 0 |
| Table 99000761 — Stop | RELATION | 1 | 0 |
| Table 99000762 — Scrap | RELATION | 1 | 0 |
| Table 99000763 — Routing Header | RELATION | 1 | 0 |
| Table 99000780 — Capacity Unit of Measure | RELATION | 1 | 0 |
| Table 83 — Item Journal Line | SOURCE | 2 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 11 | 1 |
| Table 352 — Default Dimension | VALIDATE | 5 | 0 |
| Table 83 — Item Journal Line | VALIDATE | 2 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 1 | 0 |
| Table 14 — Location | VAR | 17 | 0 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 2 | 0 |
| Table 210 — Job Journal Line | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 2 | 0 |
| Table 233 — Item Journal Batch | VAR | 1 | 0 |
| Table 242 — Source Code Setup | VAR | 2 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 12 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 4 | 0 |
| Table 32 — Item Ledger Entry | VAR | 79 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 15 | 0 |
| Table 337 — Reservation Entry | VAR | 69 | 1 |
| Table 339 — Item Application Entry | VAR | 13 | 0 |
| Table 343 — Item Application Entry History | VAR | 1 | 0 |
| Table 351 — Dimension Value Combination | VAR | 1 | 0 |
| Table 352 — Default Dimension | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 5 | 0 |
| Table 37 — Sales Line | VAR | 12 | 0 |
| Table 377 — Object Translation | VAR | 1 | 0 |
| Table 38 — Purchase Header | VAR | 4 | 0 |
| Table 39 — Purchase Line | VAR | 6 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 46 — Item Register | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 4 | 0 |
| Table 50 — Accounting Period | VAR | 1 | 0 |
| Table 50035 — Ownership Ledger Entry | VAR | 2 | 1 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5405 — Production Order | VAR | 9 | 0 |
| Table 5406 — Prod. Order Line | VAR | 19 | 0 |
| Table 5407 — Prod. Order Component | VAR | 17 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 9 | 0 |
| Table 5410 — Prod. Order Capacity Need | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 3 | 0 |
| Table 5740 — Transfer Header | VAR | 3 | 0 |
| Table 5741 — Transfer Line | VAR | 6 | 0 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 1 | 0 |
| Table 5748 — Inventory Comment Line | VAR | 2 | 1 |
| Table 5766 — Warehouse Activity Header | VAR | 7 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 8 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 61 | 0 |
| Table 5804 — Avg. Cost Adjmt. Entry Point | VAR | 2 | 0 |
| Table 5811 — Post Value Entry to G/L | VAR | 1 | 0 |
| Table 5814 — Inventory Period | VAR | 5 | 0 |
| Table 5815 — Inventory Period Entry | VAR | 2 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 4 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 4 | 0 |
| Table 6502 — Item Tracking Code | VAR | 4 | 0 |
| Table 6504 — Serial No. Information | VAR | 1 | 0 |
| Table 6505 — Lot No. Information | VAR | 1 | 0 |
| Table 6650 — Return Shipment Header | VAR | 1 | 0 |
| Table 6660 — Return Receipt Header | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 5 | 0 |
| Table 7302 — Bin Content | VAR | 9 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 11 | 0 |
| Table 7312 — Warehouse Entry | VAR | 7 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 4 | 0 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 1 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 6 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 82 — Item Journal Template | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 66 | 0 |
| Table 900 — Assembly Header | VAR | 5 | 0 |
| Table 901 — Assembly Line | VAR | 9 | 0 |
| Table 91 — User Setup | VAR | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 3 | 0 |
| Table 99000754 — Work Center | VAR | 5 | 0 |
| Table 99000758 — Machine Center | VAR | 3 | 0 |
| Table 99000764 — Routing Line | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 3 | 0 |
| Table 99000773 — Family | VAR | 2 | 0 |
| Table 99000829 — Planning Component | VAR | 1 | 0 |
| Table 99000830 — Planning Routing Line | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 3 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 27 — Item | WRITE | 1 | 0 |
| Table 281 — Phys. Inventory Ledger Entry | WRITE | 1 | 0 |
| Table 32 — Item Ledger Entry | WRITE | 13 | 0 |
| Table 336 — Tracking Specification | WRITE | 1 | 0 |
| Table 337 — Reservation Entry | WRITE | 40 | 1 |
| Table 339 — Item Application Entry | WRITE | 3 | 0 |
| Table 352 — Default Dimension | WRITE | 4 | 0 |
| Table 46 — Item Register | WRITE | 2 | 0 |
| Table 480 — Dimension Set Entry | WRITE | 3 | 0 |
| Table 50035 — Ownership Ledger Entry | WRITE | 1 | 1 |
| Table 5407 — Prod. Order Component | WRITE | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | WRITE | 1 | 0 |
| Table 5410 — Prod. Order Capacity Need | WRITE | 3 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
| Table 5748 — Inventory Comment Line | WRITE | 1 | 1 |
| Table 5802 — Value Entry | WRITE | 10 | 0 |
| Table 5811 — Post Value Entry to G/L | WRITE | 1 | 0 |
| Table 5815 — Inventory Period Entry | WRITE | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | WRITE | 2 | 0 |
| Table 7300 — Zone | WRITE | 1 | 0 |
| Table 7301 — Warehouse Employee | WRITE | 1 | 0 |
| Table 7302 — Bin Content | WRITE | 1 | 0 |
| Table 7354 — Bin | WRITE | 1 | 0 |
| Table 83 — Item Journal Line | WRITE | 1 | 1 |
| Table 99000754 — Work Center | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 4 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 21.CheckDimensions | MODIFIED_STANDARD | Codeunit 408.CheckDimValuePosting | CHANGED |
| Codeunit 21.CheckWarehouse | MODIFIED_STANDARD | Codeunit 99000831.InitFilterAndSortingLookupFor | STANDARD_UNCHANGED |
| Codeunit 21.CheckWarehouse | MODIFIED_STANDARD | Codeunit 99000835.FilterReservFor | STANDARD_UNCHANGED |
| Codeunit 21.RunCheck | CHANGED | Codeunit 21.CheckAllowedPostingDate | MODIFIED_STANDARD |
| Codeunit 21.RunCheck | CHANGED | Codeunit 21.CheckBins | MODIFIED_STANDARD |
| Codeunit 21.RunCheck | CHANGED | Codeunit 21.CheckDimensions | MODIFIED_STANDARD |
| Codeunit 21.RunCheck | CHANGED | Codeunit 21.CheckFindProdOrderLine | MODIFIED_STANDARD |
| Codeunit 21.RunCheck | CHANGED | Codeunit 21.CheckPhysInventory | MODIFIED_STANDARD |
| Codeunit 21.RunCheck | CHANGED | Codeunit 21.CheckWarehouse | MODIFIED_STANDARD |
| Codeunit 21.RunCheck | CHANGED | Table 14.IsInTransit | MODIFIED_STANDARD |
| Codeunit 21.RunCheck | CHANGED | Table 5814.IsValidDate | STANDARD_UNCHANGED |
| Codeunit 21.RunCheck | CHANGED | Table 5814.ShowError | STANDARD_UNCHANGED |
| Codeunit 408.CheckDimValuePosting | CHANGED | Codeunit 408.CheckBlockedDimAndValues | MODIFIED_STANDARD |
| Codeunit 408.CheckDimValuePosting | CHANGED | Table 377.TranslateObject | STANDARD_UNCHANGED |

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

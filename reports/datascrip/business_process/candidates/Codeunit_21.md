# NAV Business Process: Codeunit 21

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 21`
- Maximum call depth: `2`
- Procedures discovered: `30`
- CALL edges: `32`
- Procedures with condition analysis: `30`
- Table metadata loaded: `111`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 30 |
| Call edges | 32 |
| Tables referenced | 147 |
| Unresolved call targets | 0 |
| Table usage READ | 838 |
| Table usage REF | 197 |
| Table usage RELATION | 134 |
| Table usage SOURCE | 2 |
| Table usage VAR | 610 |
| Table usage WRITE | 101 |
| Source effect error | 12 |
| Source effect exit | 47 |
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
  - Evidence: `AllObjects.txt:2754938-2754940` — `WITH ItemJnlLine DO BEGIN
        IF (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D) THEN BEGIN
          InvtSetup.GET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754941` — `GLSetup.GET;`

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
  - Evidence: `AllObjects.txt:2754968-2754970` — `WITH ItemJnlLine DO BEGIN
        IF ("Item Charge No." <> '') OR ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR (Quantity = 0) THEN
          EXIT;`
- **exit** — IF ("Drop Shipment" OR OnlyStopTime OR ("Quantity (Base)" = 0) OR Adjustment OR CalledFromAdjustment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754979` — `EXIT;`
- **exit** — IF (NOT Location."Bin Mandatory" OR Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754983` — `EXIT;`
- **exit** — IF (("Entry Type" = "Entry Type"::Output) AND NOT LastOutputOperation(ItemJnlLine)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754986` — `EXIT;`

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
  - Evidence: `AllObjects.txt:2754998-2755001` — `WITH ItemJnlLine DO
        IF NOT IsValueEntryForDeletedItem AND NOT Correction AND NOT CalledFromAdjustment THEN BEGIN
          IF NOT DimMgt.CheckDimIDComb("Dimension Set ID") THEN
            ERROR(DimCombBlockedErr,"Journal Template Name","Journal Batch Name","Line No.",DimMgt.GetDimCombErr);`
- **error** — IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) THEN → IF ("Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755011` — `ERROR(DimCausedErr,"Journal Template Name","Journal Batch Name","Line No.",DimMgt.GetDimValuePostingErr);`
- **error** — IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755012` — `ERROR(DimMgt.GetDimValuePostingErr);`
- **error** — IF (("Entry Type" = "Entry Type"::Transfer) AND
             ("Value Entry Type" <> "Value Entry Type"::Revaluation)) THEN → IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) THEN → IF ("Line No." <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755019` — `ERROR(DimCausedErr,"Journal Template Name","Journal Batch Name","Line No.",DimMgt.GetDimValuePostingErr);`
- **error** — IF (("Entry Type" = "Entry Type"::Transfer) AND
             ("Value Entry Type" <> "Value Entry Type"::Revaluation)) THEN → IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2755020` — `ERROR(DimMgt.GetDimValuePostingErr);`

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
  - Evidence: `AllObjects.txt:2754824` — `EXIT(FINDFIRST);`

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
  - Evidence: `AllObjects.txt:2754848` — `EXIT;`
- **exit** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754852` — `EXIT;`
- **record_filter** — CASE (ItemJnlLine."Entry Type") = ItemJnlLine."Entry Type"::Output → IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) THEN → IF (ItemJnlLine."Applies-to Entry" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754860` — `ReservationEntry.SETRANGE("Serial No.");`
- **record_filter** — CASE (ItemJnlLine."Entry Type") = ItemJnlLine."Entry Type"::Output → IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) THEN → IF (ItemJnlLine."Applies-to Entry" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754861` — `ReservationEntry.SETRANGE("Lot No.");`
- **error** — IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754894-2754901` — `ERROR(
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
  - Evidence: `AllObjects.txt:2754815` — `Location.GET(LocationCode);`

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
  - Evidence: `AllObjects.txt:2754674-2754677` — `WITH ItemJnlLine DO BEGIN
        IF EmptyLine THEN BEGIN
          IF NOT IsValueEntryForDeletedItem THEN
            EXIT;`
- **record_validation** — IF (Item.GET("Item No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754683` — `Item.TESTFIELD("Base Unit of Measure");`
- **record_lookup** — IF (InvtSetup."Location Mandatory" AND
           ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND
           (Quantity <> 0) AND
           NOT Adjustment) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754710` — `Rec_Location.GET("Location Code");`
- **error** — IF (InvtSetup."Location Mandatory" AND
           ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND
           (Quantity <> 0) AND
           NOT Adjustment) THEN → IF ((Rec_Location.Ownership) AND (Owner = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754712` — `ERROR('Location %1 harus isi Owner.', "Location Code");`
- **error** — IF (Location.IsInTransit("Location Code") AND
           (("Entry Type" <> "Entry Type"::Transfer) OR
            ("Order Type" <> "Order Type"::Transfer))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754725` — `ERROR(UseInTransitLocationErr,"Location Code");`
- **error** — IF (NOT "Phys. Inventory") THEN → IF ("Entry Type" = "Entry Type"::Output) THEN → IF (("Output Quantity (Base)" = 0) AND ("Scrap Quantity (Base)" = 0) AND
               TimeIsEmpty AND ("Invoiced Qty. (Base)" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754750` — `ERROR(Text007)`
- **error** — IF (NOT "Phys. Inventory") THEN → IF ("Entry Type" = "Entry Type"::Output) ELSE → IF (("Quantity (Base)" = 0) AND ("Invoiced Qty. (Base)" = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754753` — `ERROR(Text007);`
- **record_lookup** — IF ("Applies-from Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754769` — `ItemLedgEntry.GET("Applies-from Entry");`
- **record_validation** — IF ("Applies-from Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754770` — `ItemLedgEntry.TESTFIELD("Item No.","Item No.");`
- **record_validation** — IF ("Applies-from Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754771` — `ItemLedgEntry.TESTFIELD("Variant Code","Variant Code");`
- **record_validation** — IF ("Applies-from Entry" <> 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754772` — `ItemLedgEntry.TESTFIELD(Positive,FALSE);`
- **error** — IF ("Applies-from Entry" <> 0) THEN → IF ("Applies-to Entry" = "Applies-from Entry") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754774-2754777` — `ERROR(
              Text011,
              FIELDCAPTION("Applies-to Entry"),
              FIELDCAPTION("Applies-from Entry"));`
- **record_lookup** — IF (("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND
           NOT ("Value Entry Type" = "Value Entry Type"::Revaluation) AND
           NOT OnlyStopTime) THEN → IF (Subcontracting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754791` — `WorkCenter.GET("Work Center No.");`
- **record_validation** — IF (("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND
           NOT ("Value Entry Type" = "Value Entry Type"::Revaluation) AND
           NOT OnlyStopTime) THEN → IF (Subcontracting) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754792` — `WorkCenter.TESTFIELD("Subcontractor No.");`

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
  - Evidence: `AllObjects.txt:2754914` — `EXIT(TRUE);`
- **exit** — IF (InvtPutAwayLocation) THEN → CASE (ItemJnlLine."Entry Type") = ItemJnlLine."Entry Type"::Consumption,
          ItemJnlLine."Entry Type"::"Assembly Consumption" → IF (ItemJnlLine.Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754918` — `EXIT(TRUE);`
- **exit** — IF (InvtPickLocation) THEN → CASE (ItemJnlLine."Entry Type") = ItemJnlLine."Entry Type"::Output → IF (ItemJnlLine.Quantity < 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754926` — `EXIT(TRUE);`
- **exit** — IF (InvtPickLocation) THEN → CASE (ItemJnlLine."Entry Type") = ItemJnlLine."Entry Type"::Consumption,
          ItemJnlLine."Entry Type"::"Assembly Consumption" → IF (ItemJnlLine.Quantity >= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754930` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2754933` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2799134` — `TempDimBuf1.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799135` — `TempDimBuf1.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799136` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799137` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799145` — `TempDimBuf1.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799148` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799149` — `EXIT(CheckDimComb);`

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
  - Evidence: `AllObjects.txt:2799160` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799161` — `DefaultDim.SETFILTER("Value Posting",'<>%1',DefaultDim."Value Posting"::" ");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799162` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799163` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799165-2799167` — `FOR i := 1 TO ARRAYLEN(TableID) DO BEGIN
        IF (TableID[i] <> 0) AND (No[i] <> '') THEN BEGIN
          DefaultDim.SETRANGE("Table ID",TableID[i]);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799169-2799170` — `FOR j := 1 TO 2 DO BEGIN
            DefaultDim.SETRANGE("No.",NoFilter[j]);`
- **record_filter** — IF (DefaultDim.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799172-2799173` — `REPEAT
                DimSetEntry.SETRANGE("Dimension Code",DefaultDim."Dimension Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799193` — `EXIT(FALSE);`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799197` — `DimVal.SETRANGE(DimVal."Dimension Code",DefaultDim."Dimension Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799199` — `DimVal.SETFILTER(DimVal.Code,DefaultDim."Prohibit Dimension Value Code");`
- **record_filter** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799201` — `DimVal.SETRANGE(DimVal.Code,DimSetEntry."Dimension Value Code");`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Code Mandatory" → IF (DefaultDim."Prohibit Dimension Value Code"<>'') THEN → IF (DimSetEntry.FINDFIRST) THEN → IF (DimVal.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799206` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') THEN → IF (NOT DimSetEntry.FINDFIRST OR
                           (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799236` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"Same Code" → IF (DefaultDim."Dimension Value Code" <> '') ELSE → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799253` — `EXIT(FALSE);`
- **exit** — CASE (DefaultDim."Value Posting") = DefaultDim."Value Posting"::"No Code" → IF (DimSetEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799273` — `EXIT(FALSE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799281` — `DimSetEntry.RESET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799282` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2799425` — `EXIT(DimCombErr);`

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
  - Evidence: `AllObjects.txt:2799885` — `EXIT(DimValuePostingErr);`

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
  - Evidence: `AllObjects.txt:2891071-2891072` — `WhseRcptLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891073` — `WhseRcptLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891074` — `WhseRcptLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891075` — `WhseRcptLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891076` — `WhseRcptLine.SETRANGE("Source Line No.",SourceLineNo);`
- **exit** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 1))) THEN → IF (NOT WhseRcptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891079` — `EXIT(TRUE);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891090-2891091` — `WhseShptLine.SETCURRENTKEY(
          "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891092` — `WhseShptLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891093` — `WhseShptLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891094` — `WhseShptLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891095` — `WhseShptLine.SETRANGE("Source Line No.",SourceLineNo);`
- **exit** — IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR
         ((SourceType = DATABASE::"Sales Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR
         ((SourceType = DATABASE::"Transfer Line") AND (SourceSubType = 0)) OR
         ((SourceType = DATABASE::"Service Line") AND (SourceSubType = 1))) THEN → IF (NOT WhseShptLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891098` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891102-2891103` — `WhseActivLine.SETCURRENTKEY(
        "Source Type","Source Subtype","Source No.","Source Line No.","Source Subline No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891104` — `WhseActivLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891105` — `WhseActivLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891106` — `WhseActivLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891107` — `WhseActivLine.SETRANGE("Source Line No.",SourceLineNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891108` — `WhseActivLine.SETRANGE("Source Subline No.",SourceSublineNo);`
- **exit** — IF (NOT WhseActivLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891111` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2891115` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:2947202-2947206` — `Bin.FIELDERROR(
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
  - Evidence: `AllObjects.txt:2947179-2947183` — `Bin.FIELDERROR(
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
  - Evidence: `AllObjects.txt:3003362` — `FilterReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003363-3003366` — `FilterReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — IF (SetFilters) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3003368` — `FilterReservEntry.SETRANGE("Reservation Status",FilterReservEntry."Reservation Status"::Reservation);`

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
  - Evidence: `AllObjects.txt:3006721` — `FilterReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006722` — `FilterReservEntry.SETRANGE("Source Subtype",ItemJnlLine."Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006723` — `FilterReservEntry.SETRANGE("Source ID",ItemJnlLine."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006724` — `FilterReservEntry.SETRANGE("Source Batch Name",ItemJnlLine."Journal Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006725` — `FilterReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006726` — `FilterReservEntry.SETRANGE("Source Ref. No.",ItemJnlLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006728` — `FilterReservEntry.SETRANGE("Serial No.",ItemJnlLine."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3006729` — `FilterReservEntry.SETRANGE("Lot No.",ItemJnlLine."Lot No.");`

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
  - Evidence: `AllObjects.txt:1826` — `EXIT(Location."Use As In-Transit");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1827` — `EXIT(FALSE);`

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
  - Evidence: `AllObjects.txt:157617` — `InvtPeriod.SETFILTER("Ending Date",'>=%1',EndingDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:157618` — `InvtPeriod.SETRANGE(Closed,TRUE);`
- **exit** — IF (InvtPeriod.FINDLAST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:157622` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:157627` — `ERROR(Text003,CALCDATE('<+1D>',PostingDate),TABLECAPTION);`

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
  - Evidence: `AllObjects.txt:36711-36713` — `ProdOrderRtngLine.GET(
              ProdOrderRtngLine.Status::Finished,"Order No.",
              "Routing Reference No.","Routing No.","Operation No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:36722` — `EXIT(Operation);`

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
  - Evidence: `AllObjects.txt:2759096` — `EXIT(ProdOrderRtngLine."Next Operation No." <> '');`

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
  - Evidence: `AllObjects.txt:2799994` — `EXIT(TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799995` — `DimSetEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799996` — `DimSetEntry.SETRANGE("Dimension Set ID",DimSetID);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800003` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2800006` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2799321` — `EXIT(TRUE);`
- **exit** — IF (NOT TempDimBuf1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799324` — `EXIT(TRUE);`
- **record_filter** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799337` — `DimComb.SETFILTER("Dimension 1 Code",DimFilter);`
- **record_filter** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799338` — `DimComb.SETFILTER("Dimension 2 Code",DimFilter);`
- **exit** — IF (NOT FilterTooLong) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799343` — `EXIT(FALSE);`
- **record_filter** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799345` — `TempDimBuf1.SETRANGE("Dimension Code",DimComb."Dimension 1 Code");`
- **record_lookup** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799346` — `TempDimBuf1.FINDFIRST;`
- **record_filter** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799349` — `TempDimBuf1.SETRANGE("Dimension Code",DimComb."Dimension 2 Code");`
- **record_lookup** — IF (NOT FilterTooLong) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799350` — `TempDimBuf1.FINDFIRST;`
- **exit** — IF (NOT FilterTooLong) ELSE → IF (NOT
                 CheckDimValueComb(
                   TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",
                   CurrentDimCode,CurrentDimValCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799356` — `EXIT(FALSE);`
- **exit** — IF (NOT FilterTooLong) ELSE → IF (NOT
                 CheckDimValueComb(
                   CurrentDimCode,CurrentDimValCode,
                   TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799362` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799365` — `EXIT(TRUE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799371` — `TempDimBuf1.DELETE;`
- **record_lookup** — IF (TempDimBuf1.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799373-2799380` — `REPEAT
            IF CurrentDimCode > TempDimBuf1."Dimension Code" THEN BEGIN
              IF DimComb.GET(TempDimBuf1."Dimension Code",CurrentDimCode) THEN BEGIN
                IF DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked THEN BEGIN
                  DimCombErr :=
                    STRSUBSTNO(
                      Text000,
                      TempDimBuf1."Dimension Code",CurrentDimCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799381` — `EXIT(FALSE);`
- **exit** — IF (NOT
                   CheckDimValueComb(
                     TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code",
                     CurrentDimCode,CurrentDimValCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799388` — `EXIT(FALSE);`
- **exit** — IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) THEN → IF (DimComb."Combination Restriction" = DimComb."Combination Restriction"::Blocked) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799397` — `EXIT(FALSE);`
- **exit** — IF (DimComb.GET(CurrentDimCode,TempDimBuf1."Dimension Code")) THEN → IF (NOT
                   CheckDimValueComb(
                     CurrentDimCode,CurrentDimValCode,TempDimBuf1."Dimension Code",
                     TempDimBuf1."Dimension Value Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799404` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2799409` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2947452` — `Bin.GET(LocationCode,BinCode);`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2947456` — `Bin.TESTFIELD("Zone Code");`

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
  - Evidence: `AllObjects.txt:2947444` — `Location.GET(LocationCode);`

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
  - Evidence: `AllObjects.txt:77599` — `EXIT(Object."Object Caption");`

---

## 4. Condition-to-data lineage

### Codeunit 21.CheckAllowedPostingDate

IF condition: USERID <> ''
- Source: AllObjects.txt:2754942
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UserSetup.GET(USERID)
- Source: AllObjects.txt:2754943
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)
- Source: AllObjects.txt:2754947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True
    - AllowPostingFrom := UserSetup."Allow Posting From" (source line 2754944)
      - Upstream UserSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := UserSetup."Allow Posting To" (source line 2754945)
      - Upstream UserSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
  - Incoming path 3: IF (USERID <> '') = False
    - Unresolved incoming values: AllowPostingFrom, AllowPostingTo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllowPostingTo = 0D
- Source: AllObjects.txt:2754951
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 2754949)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 2: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 2754949)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - Incoming path 3: IF (USERID <> '') = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True
    - AllowPostingTo := GLSetup."Allow Posting To" (source line 2754949)
      - Upstream GLSetup."Allow Posting To" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Posting Date" < AllowPostingFrom) OR ("Posting Date" > AllowPostingTo)
- Source: AllObjects.txt:2754954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = True -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (AllowPostingTo = 0D) = True
    - AllowPostingFrom := GLSetup."Allow Posting From" (source line 2754948)
      - Upstream GLSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := 12319999D (source line 2754952)
  - Incoming path 2: IF (USERID <> '') = True -> IF (UserSetup.GET(USERID)) = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (AllowPostingTo = 0D) = True
    - AllowPostingFrom := GLSetup."Allow Posting From" (source line 2754948)
      - Upstream GLSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := 12319999D (source line 2754952)
  - Incoming path 3: IF (USERID <> '') = False -> IF ((AllowPostingFrom = 0D) AND (AllowPostingTo = 0D)) = True -> IF (AllowPostingTo = 0D) = True
    - AllowPostingFrom := GLSetup."Allow Posting From" (source line 2754948)
      - Upstream GLSetup."Allow Posting From" has no tracked assignment on this path
    - AllowPostingTo := 12319999D (source line 2754952)
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.CheckBins

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: AllObjects.txt:2754972
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory" AND NOT Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2754974
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Drop Shipment" OR OnlyStopTime OR ("Quantity (Base)" = 0) OR Adjustment OR CalledFromAdjustment
- Source: AllObjects.txt:2754978
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Bin Mandatory" AND NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: OnlyStopTime, Adjustment, CalledFromAdjustment
  - Incoming path 2: IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Bin Mandatory" AND NOT Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: OnlyStopTime, Adjustment, CalledFromAdjustment
  - Incoming path 3: IF ("Entry Type" = "Entry Type"::Transfer) = False
    - Unresolved incoming values: OnlyStopTime, Adjustment, CalledFromAdjustment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Bin Mandatory" OR Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2754982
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
- Source: AllObjects.txt:2754985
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
- Source: AllObjects.txt:2755009
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TableID, No
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." <> 0
- Source: AllObjects.txt:2755010
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type"::Revaluation)
- Source: AllObjects.txt:2755014
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = True
  - Incoming path 2: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = False
  - Incoming path 3: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimMgt.CheckDimIDComb("Dimension Set ID")
- Source: AllObjects.txt:2755017
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True
  - Incoming path 2: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True
  - Incoming path 3: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Line No." <> 0
- Source: AllObjects.txt:2755018
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = True -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True -> IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) = True
  - Incoming path 2: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = True -> IF ("Line No." <> 0) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True -> IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) = True
  - Incoming path 3: IF (NOT DimMgt.CheckDimValuePosting(TableID,No,"Dimension Set ID")) = False -> IF (("Entry Type" = "Entry Type"::Transfer) AND              ("Value Entry Type" <> "Value Entry Type":…) = True -> IF (NOT DimMgt.CheckDimIDComb("Dimension Set ID")) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.CheckPhysInventory

IF condition: ("Entry Type" = "Entry Type"::"Positive Adjmt.") AND            ("Qty. (Phys. Inventory)" - "Qty. (Calculated)" <> Quantity)
- Source: AllObjects.txt:2755039
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" = "Entry Type"::"Negative Adjmt.") AND            ("Qty. (Calculated)" - "Qty. (Phys. Inventory)" <> Quantity)
- Source: AllObjects.txt:2755047
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND            ("Qty. (Phys. Inventory)" - "Qty. (…) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (("Entry Type" = "Entry Type"::"Positive Adjmt.") AND            ("Qty. (Phys. Inventory)" - "Qty. (…) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.CheckWarehouse

IF condition: (ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLine."Value Entry Type" IN           [ItemJnlLine."Value Entry Type"::Revaluation,ItemJnlLine."Value Entry Type"::Rounding]) OR          ItemJ…
- Source: AllObjects.txt:2754842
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
- Source: AllObjects.txt:2754851
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemJnlLine."Entry Type"
- Source: AllObjects.txt:2754854
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseOrderHandlingReqd(ItemJnlLine,Location)
- Source: AllObjects.txt:2754856
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output)
    - Unresolved incoming values: ItemJnlLine, Location
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine."Applies-to Entry" = 0
- Source: AllObjects.txt:2754857
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Applies-to Entry [Field 29, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True
    - Unresolved incoming values: ItemJnlLine."Applies-to Entry"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservationEntry.FINDSET
- Source: AllObjects.txt:2754862
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True -> IF (ItemJnlLine."Applies-to Entry" = 0) = True
    - Unresolved incoming values: ReservationEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseOrderHandlingReqd(ItemJnlLine,Location)
- Source: AllObjects.txt:2754871
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Consumption)
    - Unresolved incoming values: ItemJnlLine, Location
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseValidateSourceLine.WhseLinesExist(                  DATABASE::"Prod. Order Component",                  3,                  ItemJnlLine."Order No.",                  ItemJnlLine."Order Line No.",                  ItemJnlLine."Prod. Ord…
- Source: AllObjects.txt:2754872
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
- Source: AllObjects.txt:2754882
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = False -> IF (Location."Directed Put-away and Pick") = False -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::"Assembly Consumption")
    - Unresolved incoming values: ItemJnlLine, Location
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseValidateSourceLine.WhseLinesExist(                  DATABASE::"Assembly Line",                  AssemblyLine."Document Type"::Order,                  ItemJnlLine."Order No.",                  ItemJnlLine."Order Line No.",              …
- Source: AllObjects.txt:2754883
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
- Source: AllObjects.txt:2754893
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True -> IF (ItemJnlLine."Applies-to Entry" = 0) = True -> IF (ReservationEntry.FINDSET) = True
    - ShowError := ItemJnlLine.LastOutputOperation(ItemJnlLine) (source line 2754868)
      - Upstream ItemJnlLine has no tracked assignment on this path
  - Incoming path 2: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True -> IF (ItemJnlLine."Applies-to Entry" = 0) = True -> IF (ReservationEntry.FINDSET) = False
    - ShowError := ItemJnlLine.LastOutputOperation(ItemJnlLine) (source line 2754868)
      - Upstream ItemJnlLine has no tracked assignment on this path
  - Incoming path 3: IF ((ItemJnlLine.Quantity = 0) OR          (ItemJnlLine."Item Charge No." <> '') OR          (ItemJnlLi…) = True -> IF (Location."Directed Put-away and Pick") = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (WhseOrderHandlingReqd(ItemJnlLine,Location)) = True -> IF (ItemJnlLine."Applies-to Entry" = 0) = False
    - Unresolved incoming values: ShowError
  - 41 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:2754811
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:2754814
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.RunCheck

IF condition: NOT OnlyStopTime
- Source: AllObjects.txt:2754679
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OnlyStopTime
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET("Item No.")
- Source: AllObjects.txt:2754682
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyStopTime) = True
  - Incoming path 2: IF (NOT OnlyStopTime) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Posting Date" <> NORMALDATE("Posting Date")
- Source: AllObjects.txt:2754687
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = True
  - Incoming path 2: IF (NOT OnlyStopTime) = False -> IF (Item.GET("Item No.")) = True
  - Incoming path 3: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT InvtPeriod.IsValidDate("Posting Date")
- Source: AllObjects.txt:2754692
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - Incoming path 2: IF (NOT OnlyStopTime) = False -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - Incoming path 3: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Date" <> 0D
- Source: AllObjects.txt:2754695
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True
  - Incoming path 2: IF (NOT OnlyStopTime) = False -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True
  - Incoming path 3: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Document Date" <> NORMALDATE("Document Date")
- Source: AllObjects.txt:2754696
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - Incoming path 2: IF (NOT OnlyStopTime) = False -> IF (Item.GET("Item No.")) = True -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - Incoming path 3: IF (NOT OnlyStopTime) = True -> IF (Item.GET("Item No.")) = False -> IF ("Posting Date" <> NORMALDATE("Posting Date")) = True -> IF (NOT InvtPeriod.IsValidDate("Posting Date")) = True -> IF ("Document Date" <> 0D) = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvtSetup."Location Mandatory" AND            ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND            (Quantity <> 0) AND            NOT Adjustment
- Source: AllObjects.txt:2754701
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
- Source: AllObjects.txt:2754706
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
- Source: AllObjects.txt:2754711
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
- Source: AllObjects.txt:2754715
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR             ("Order Type" <> "Order Type"::Transfer))
- Source: AllObjects.txt:2754721
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE 
  - Incoming path 2: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE 
  - Incoming path 3: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]
- Source: AllObjects.txt:2754729
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE 
  - Incoming path 2: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE 
  - Incoming path 3: CASE  -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: AllObjects.txt:2754732
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE 
  - Incoming path 2: CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE 
  - Incoming path 3: CASE  -> CASE  -> IF (Location.IsInTransit("Location Code") AND            (("Entry Type" <> "Entry Type"::Transfer) OR  …) = True -> CASE  -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::"Negative Adjmt."]) = True -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Value Entry Type" = "Value Entry Type"::"Direct Cost") AND              ("Item Charge No." = '') AND              NOT Adjustment
- Source: AllObjects.txt:2754733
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
- Source: AllObjects.txt:2754739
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
- Source: AllObjects.txt:2754741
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
- Source: AllObjects.txt:2754745
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Output
- Source: AllObjects.txt:2754746
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True
  - Incoming path 3: CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Output Quantity (Base)" = 0) AND ("Scrap Quantity (Base)" = 0) AND                TimeIsEmpty AND ("Invoiced Qty. (Base)" = 0)
- Source: AllObjects.txt:2754747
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
- Source: AllObjects.txt:2754752
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True -> IF ("Entry Type" = "Entry Type"::Output) = False
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True -> IF ("Entry Type" = "Entry Type"::Output) = False
  - Incoming path 3: CASE  -> CASE  -> IF (NOT "Phys. Inventory") = True -> IF ("Entry Type" = "Entry Type"::Output) = False
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" <> "Entry Type"::Output
- Source: AllObjects.txt:2754760
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Applies-from Entry" <> 0
- Source: AllObjects.txt:2754768
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Entry Type" <> "Entry Type"::Output) = True -> CASE 
  - Incoming path 2: CASE  -> CASE  -> IF ("Entry Type" <> "Entry Type"::Output) = True -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Applies-to Entry" = "Applies-from Entry"
- Source: AllObjects.txt:2754773
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF ("Entry Type" <> "Entry Type"::Output) = True -> CASE  -> IF ("Applies-from Entry" <> 0) = True
  - Incoming path 2: CASE  -> CASE  -> IF ("Entry Type" <> "Entry Type"::Output) = True -> CASE  -> IF ("Applies-from Entry" <> 0) = True
  - Incoming path 3: CASE  -> CASE  -> IF ("Applies-from Entry" <> 0) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" IN ["Entry Type"::Consumption,"Entry Type"::Output]) AND            NOT ("Value Entry Type" = "Value Entry Type"::Revaluation) AND            NOT OnlyStopTime
- Source: AllObjects.txt:2754780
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
- Source: AllObjects.txt:2754786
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
- Source: AllObjects.txt:2754790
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
- Source: AllObjects.txt:2754794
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
- Source: AllObjects.txt:2754798
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR ("Item Charge No." <> '')
- Source: AllObjects.txt:2754801
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE 
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Inventory Value Per" = "Inventory Value Per"::" "
- Source: AllObjects.txt:2754802
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR ("Item Charge No." <> '')) = True
  - Incoming path 2: CASE  -> CASE  -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR ("Item Charge No." <> '')) = True
  - Incoming path 3: CASE  -> CASE  -> IF (("Value Entry Type" <> "Value Entry Type"::"Direct Cost") OR ("Item Charge No." <> '')) = True
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 21.WhseOrderHandlingReqd

IF condition: InvtPutAwayLocation
- Source: AllObjects.txt:2754910
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InvtPutAwayLocation := NOT Location."Require Receive" AND Location."Require Put-away" (source line 2754909)
      - Upstream Location."Require Receive" has no tracked assignment on this path
      - Upstream Location."Require Put-away" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemJnlLine."Entry Type"
- Source: AllObjects.txt:2754911
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine.Quantity >= 0
- Source: AllObjects.txt:2754913
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPutAwayLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output)
    - Unresolved incoming values: ItemJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine.Quantity < 0
- Source: AllObjects.txt:2754917
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPutAwayLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Consumption,           ItemJnlLine."Entry Ty…
    - Unresolved incoming values: ItemJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InvtPickLocation
- Source: AllObjects.txt:2754922
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPutAwayLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (ItemJnlLine.Quantity >= 0) = True
    - InvtPickLocation := NOT Location."Require Shipment" AND Location."Require Pick" (source line 2754921)
      - Upstream Location."Require Shipment" has no tracked assignment on this path
      - Upstream Location."Require Pick" has no tracked assignment on this path
  - Incoming path 2: IF (InvtPutAwayLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output) -> IF (ItemJnlLine.Quantity >= 0) = False
    - InvtPickLocation := NOT Location."Require Shipment" AND Location."Require Pick" (source line 2754921)
      - Upstream Location."Require Shipment" has no tracked assignment on this path
      - Upstream Location."Require Pick" has no tracked assignment on this path
  - Incoming path 3: IF (InvtPutAwayLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Consumption,           ItemJnlLine."Entry Ty… -> IF (ItemJnlLine.Quantity < 0) = True
    - InvtPickLocation := NOT Location."Require Shipment" AND Location."Require Pick" (source line 2754921)
      - Upstream Location."Require Shipment" has no tracked assignment on this path
      - Upstream Location."Require Pick" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ItemJnlLine."Entry Type"
- Source: AllObjects.txt:2754923
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine.Quantity < 0
- Source: AllObjects.txt:2754925
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPutAwayLocation) = False -> IF (InvtPickLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Output)
    - Unresolved incoming values: ItemJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemJnlLine.Quantity >= 0
- Source: AllObjects.txt:2754929
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (InvtPutAwayLocation) = False -> IF (InvtPickLocation) = True -> CASE ItemJnlLine."Entry Type" IN (ItemJnlLine."Entry Type"::Consumption,           ItemJnlLine."Entry Ty…
    - Unresolved incoming values: ItemJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimIDComb

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:2799138
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimValuePosting

IF condition: NOT CheckBlockedDimAndValues(DimSetID)
- Source: AllObjects.txt:2799159
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim.FINDSET
- Source: AllObjects.txt:2799171
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = True
    - Unresolved incoming values: DefaultDim.FINDSET
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False
    - Unresolved incoming values: DefaultDim.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DefaultDim."Value Posting"
- Source: AllObjects.txt:2799174
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Value Posting [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')
- Source: AllObjects.txt:2799177
- Table field references:
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory")
    - Unresolved incoming values: DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799178
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Prohibit Dimension Value Code"<>''
- Source: AllObjects.txt:2799196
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
- Source: AllObjects.txt:2799198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 2: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimVal.FINDFIRST
- Source: AllObjects.txt:2799202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = True -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 2: IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = True -> IF (DefaultDim."No." = '') = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
  - Incoming path 3: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Code Mandatory") -> IF (NOT DimSetEntry.FINDFIRST OR (DimSetEntry."Dimension Value Code" = '')) = False -> IF (DefaultDim."Prohibit Dimension Value Code"<>'') = True -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DimVal.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."Dimension Value Code" <> ''
- Source: AllObjects.txt:2799216
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code")
    - Unresolved incoming values: DefaultDim."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSetEntry."Dimension Value Code")
- Source: AllObjects.txt:2799217
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).Dimension Value Code [Field 4, Code20]
  - DimSetEntry -> Table 480 (Dimension Set Entry).Dimension Value Code [Field 3, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True
    - Unresolved incoming values: DefaultDim."Dimension Value Code", DimSetEntry."Dimension Value Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799220
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = True -> IF (NOT DimSetEntry.FINDFIRST OR                            (DefaultDim."Dimension Value Code" <> DimSe…) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: AllObjects.txt:2799239
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799240
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"Same Code") -> IF (DefaultDim."Dimension Value Code" <> '') = False -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDFIRST
- Source: AllObjects.txt:2799259
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code")
    - Unresolved incoming values: DimSetEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultDim."No." = ''
- Source: AllObjects.txt:2799260
- Table field references:
  - DefaultDim -> Table 352 (Default Dimension).No. [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckBlockedDimAndValues(DimSetID)) = False -> IF (DefaultDim.FINDSET) = False -> CASE DefaultDim."Value Posting" IN (DefaultDim."Value Posting"::"No Code") -> IF (DimSetEntry.FINDFIRST) = True
    - Unresolved incoming values: DefaultDim."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5777.WhseLinesExist

IF condition: ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR          ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty < 0)) OR          ((SourceType = DATABASE::"Sales Line") A…
- Source: AllObjects.txt:2891065
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseRcptLine.ISEMPTY
- Source: AllObjects.txt:2891077
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True
    - Unresolved incoming values: WhseRcptLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          ((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 5) AND (SourceQty >= 0)) OR          ((SourceType = DATABASE::"Sales Line") A…
- Source: AllObjects.txt:2891083
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = True
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
  - Incoming path 2: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = False
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
  - Incoming path 3: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = False
    - Unresolved incoming values: SourceType, DATABASE, SourceSubType, SourceQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseShptLine.ISEMPTY
- Source: AllObjects.txt:2891096
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = True -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
  - Incoming path 2: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = True -> IF (NOT WhseRcptLine.ISEMPTY) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
  - Incoming path 3: IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty >= 0)) OR         …) = False -> IF (((SourceType = DATABASE::"Purchase Line") AND (SourceSubType = 1) AND (SourceQty < 0)) OR          …) = True
    - Unresolved incoming values: WhseShptLine.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseActivLine.ISEMPTY
- Source: AllObjects.txt:2891109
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
- Source: AllObjects.txt:2947193
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity < 0
- Source: AllObjects.txt:2947196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity > 0) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Quantity > 0) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2947201
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity > 0) = True -> IF (Quantity < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 2947197)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 2: IF (Quantity > 0) = False -> IF (Quantity < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 2947197)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 3: IF (Quantity > 0) = True -> IF (Quantity < 0) = False
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Inbound,Bin."Block Movement"::All]) (source line 2947194)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7302.CheckOutbBin

IF condition: "Output Quantity" > 0
- Source: AllObjects.txt:2947170
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Output Quantity" < 0
- Source: AllObjects.txt:2947173
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Output Quantity" > 0) = True
  - Incoming path 2: IF ("Output Quantity" > 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2947178
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Output Quantity" > 0) = True -> IF ("Output Quantity" < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 2947174)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 2: IF ("Output Quantity" > 0) = False -> IF ("Output Quantity" < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 2947174)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 3: IF ("Output Quantity" > 0) = True -> IF ("Output Quantity" < 0) = False
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Inbound,Bin."Block Movement"::All]) (source line 2947171)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000831.InitFilterAndSortingLookupFor

IF condition: SetFilters
- Source: AllObjects.txt:3003367
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SetFilters
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 14.IsInTransit

IF condition: Location.GET(LocationCode)
- Source: AllObjects.txt:1825
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5814.IsValidDate

IF condition: InvtPeriod.FINDLAST
- Source: AllObjects.txt:157619
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InvtPeriod.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 83.LastOutputOperation

IF condition: NOT ProdOrderRtngLine.GET(                ProdOrderRtngLine.Status::Released,"Order No.",                "Routing Reference No.","Routing No.","Operation No.")
- Source: AllObjects.txt:36707
- Table field references:
  - ProdOrderRtngLine -> Table 5409 (Prod. Order Routing Line).Status [Field 74, Option]
- Option member: Status::Released - resolved; allowed values: Simulated, Planned, Firm Planned, Released, Finished
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdOrderRtngLine.Status
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Finished
- Source: AllObjects.txt:36714
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ProdOrderRtngLine.GET(                ProdOrderRtngLine.Status::Released,"Order No.",          …) = True
    - Unresolved incoming values: Finished
  - Incoming path 2: IF (NOT ProdOrderRtngLine.GET(                ProdOrderRtngLine.Status::Released,"Order No.",          …) = False
    - Unresolved incoming values: Finished
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckBlockedDimAndValues

IF condition: DimSetID = 0
- Source: AllObjects.txt:2799993
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DimSetID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimSetEntry.FINDSET
- Source: AllObjects.txt:2799997
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DimSetID = 0) = True
    - Unresolved incoming values: DimSetEntry.FINDSET
  - Incoming path 2: IF (DimSetID = 0) = False
    - Unresolved incoming values: DimSetEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 408.CheckDimComb

IF condition: NOT TempDimCombInitialized
- Source: AllObjects.txt:2799314
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempDimCombInitialized
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DimComb.ISEMPTY
- Source: AllObjects.txt:2799316
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True
    - Unresolved incoming values: DimComb.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDimCombEmpty
- Source: AllObjects.txt:2799320
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True
    - TempDimCombEmpty := TRUE (source line 2799317)
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False
    - Unresolved incoming values: TempDimCombEmpty
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False
    - Unresolved incoming values: TempDimCombEmpty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT TempDimBuf1.FINDSET
- Source: AllObjects.txt:2799323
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
- Source: AllObjects.txt:2799330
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
- Source: AllObjects.txt:2799336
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
- Source: AllObjects.txt:2799339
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
- Source: AllObjects.txt:2799351
- Table field references:
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Code [Field 3, Code20]
  - TempDimBuf1 -> Table 360 (Dimension Buffer).Dimension Value Code [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = True -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 2799347)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 2799348)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 2: IF (NOT TempDimCombInitialized) = True -> IF (DimComb.ISEMPTY) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 2799347)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 2799348)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - Incoming path 3: IF (NOT TempDimCombInitialized) = False -> IF (TempDimCombEmpty) = True -> IF (NOT TempDimBuf1.FINDSET) = True -> IF (DimFilter = '') = True -> IF (NOT FilterTooLong) = False
    - CurrentDimCode := TempDimBuf1."Dimension Code" (source line 2799347)
      - Upstream TempDimBuf1."Dimension Code" has no tracked assignment on this path
    - CurrentDimValCode := TempDimBuf1."Dimension Value Code" (source line 2799348)
      - Upstream TempDimBuf1."Dimension Value Code" has no tracked assignment on this path
    - Unresolved incoming values: TempDimBuf1."Dimension Code", TempDimBuf1."Dimension Value Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT                  CheckDimValueComb(                    CurrentDimCode,CurrentDimValCode,                    TempDimBuf1."Dimension Code",TempDimBuf1."Dimension Value Code")
- Source: AllObjects.txt:2799357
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
- Source: AllObjects.txt:2799372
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
- Source: AllObjects.txt:2799383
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
- Source: AllObjects.txt:2799391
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
- Source: AllObjects.txt:2799392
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
- Source: AllObjects.txt:2799399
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
- Source: AllObjects.txt:2947449
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2947455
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
- Source: AllObjects.txt:2947440
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:2947443
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 377.TranslateObject

IF condition: Object.GET(ObjectType,ObjectID)
- Source: AllObjects.txt:77598
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ObjectType, ObjectID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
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

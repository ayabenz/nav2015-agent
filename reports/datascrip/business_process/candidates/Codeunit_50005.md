# NAV Business Process: Codeunit 50005

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 50005`
- Maximum call depth: `2`
- Procedures discovered: `87`
- CALL edges: `83`
- Procedures with condition analysis: `87`
- Table metadata loaded: `81`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 87 |
| Call edges | 83 |
| Tables referenced | 111 |
| Unresolved call targets | 0 |
| Table usage READ | 1111 |
| Table usage REF | 202 |
| Table usage RELATION | 99 |
| Table usage VAR | 488 |
| Table usage WRITE | 68 |
| Source effect confirmation | 1 |
| Source effect error | 22 |
| Source effect exit | 113 |
| Source effect object_run | 3 |
| Source effect record_calculation | 3 |
| Source effect record_filter | 123 |
| Source effect record_lookup | 23 |
| Source effect record_validation | 15 |
| Source effect record_write | 6 |

## 3. Procedure call paths

### Codeunit 50005.ATOInvtPickExists

- Depth: 0
- Call path: Codeunit 50005.ATOInvtPickExists
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977957` — `EXIT(NOT WhseActivityLine.ISEMPTY);`

---

### Codeunit 50005.ATOWhseShptExists

- Depth: 0
- Call path: Codeunit 50005.ATOWhseShptExists
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7321 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977999` — `EXIT(NOT WhseShptLine.ISEMPTY);`

---

### Codeunit 50005.BinContentLookUp

- Depth: 0
- Call path: Codeunit 50005.BinContentLookUp
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977716` — `EXIT(BinContentLookUp2(LocationCode,ItemNo,VariantCode,ZoneCode,'','',CurrBinCode));`

---

### Codeunit 50005.BinContentLookUp2

- Depth: 0
- Call path: Codeunit 50005.BinContentLookUp2
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 10 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977724` — `BinContent.SETCURRENTKEY("Location Code","Item No.","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977725` — `BinContent.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977726` — `BinContent.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977727` — `BinContent.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (ItemTrackingCode."SN Warehouse Tracking") THEN → IF (SerialNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977731` — `BinContent.SETRANGE("Serial No. Filter",SerialNo);`
- **record_filter** — IF (ItemTrackingCode."Lot Warehouse Tracking") THEN → IF (LotNo <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977734` — `BinContent.SETRANGE("Lot No. Filter",LotNo);`
- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977737` — `BinContent.SETRANGE("Zone Code",ZoneCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977739` — `BinContent.SETRANGE("Bin Code",CurrBinCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977741` — `BinContent.SETRANGE("Bin Code");`
- **exit** — IF (PAGE.RUNMODAL(0,BinContent) = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977744` — `EXIT(BinContent."Bin Code");`

---

### Codeunit 50005.BinLookUp

- Depth: 0
- Call path: Codeunit 50005.BinLookUp
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977705` — `Bin.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977706` — `Bin.SETRANGE("Item Filter",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977707` — `Bin.SETRANGE("Variant Filter",VariantCode);`
- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977709` — `Bin.SETRANGE("Zone Code",ZoneCode);`
- **exit** — IF (PAGE.RUNMODAL(0,Bin) = ACTION::LookupOK) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977711` — `EXIT(Bin.Code);`

---

### Codeunit 50005.CalcCubageAndWeight

- Depth: 0
- Call path: Codeunit 50005.CalcCubageAndWeight
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50005.CalcLineReservedQtyNotonInvt

- Depth: 0
- Call path: Codeunit 50005.CalcLineReservedQtyNotonInvt
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 14 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977779-2977781` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977782` — `ReservEntry.SETRANGE("Source ID",SourceNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977783` — `ReservEntry.SETRANGE("Source Type",SourceType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977784` — `ReservEntry.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977785` — `ReservEntry.SETRANGE("Source Batch Name",'');`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977787` — `ReservEntry.SETRANGE("Source Ref. No.",SourceSubLineNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977788` — `ReservEntry.SETRANGE("Source Prod. Order Line",SourceLineNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977790` — `ReservEntry.SETRANGE("Source Ref. No.",SourceLineNo);`
- **record_filter** — IF (SourceType = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977791` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977793` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977794` — `ReservEntry.SETFILTER("Expected Receipt Date",'<>%1',0D);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977795` — `ReservEntry.SETFILTER("Shipment Date",'<>%1',0D);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977801` — `EXIT(ReservQtyNotonInvt);`

---

### Codeunit 50005.CalcQtyBaseOnATOInvtPick

- Depth: 0
- Call path: Codeunit 50005.CalcQtyBaseOnATOInvtPick
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 2 |

---

### Codeunit 50005.CalcReservEntryQuantity

- Depth: 0
- Call path: Codeunit 50005.CalcReservEntryQuantity
- Object origin: CUSTOM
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
  - Evidence: `AllObjects.txt:2977905-2977908` — `WITH WhseJnlLine DO BEGIN
        ReservEntry.SETCURRENTKEY(
          "Source ID","Source Ref. No.","Source Type","Source Subtype",
          "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977909` — `ReservEntry.SETRANGE("Source ID","Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977910` — `ReservEntry.SETRANGE("Source Type","Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977911` — `ReservEntry.SETRANGE("Source Subtype","Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977912` — `ReservEntry.SETRANGE("Source Batch Name","Journal Batch Name");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977914` — `ReservEntry.SETRANGE("Source Ref. No.","Source Subline No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977915` — `ReservEntry.SETRANGE("Source Prod. Order Line","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977917` — `ReservEntry.SETRANGE("Source Ref. No.","Source Line No.");`
- **record_filter** — IF ("Source Type" = DATABASE::"Prod. Order Component") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977918` — `ReservEntry.SETRANGE("Source Prod. Order Line",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977920` — `ReservEntry.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977921` — `ReservEntry.SETRANGE("Lot No.","Lot No.");`
- **exit** — IF (ReservEntry.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977923` — `EXIT(ReservEntry."Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977924` — `EXIT("Qty. (Base)");`

---

### Codeunit 50005.CheckAdjBinCode

- Depth: 0
- Call path: Codeunit 50005.CheckAdjBinCode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7309 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976754-2976756` — `WITH WhseJnlLine DO BEGIN
        IF "Entry Type" = "Entry Type"::Movement THEN
          EXIT;`
- **exit** — IF (NOT Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976760` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976762` — `WarehouseJournalTemplate.GET("Journal Template Name");`
- **exit** — IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976764` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976766` — `Location.TESTFIELD("Adjustment Bin Code");`
- **error** — IF (FieldCapTxt <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976776-2976781` — `ERROR(
            Text006,
            STRSUBSTNO('%1 = ''%2''',FieldCapTxt,Location."Adjustment Bin Code"),
            "Whse. Document Type",
            FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
            FIELDCAPTION("Line No."),"Line No.");`

---

### Codeunit 50005.CheckAdjmtBin

- Depth: 0
- Call path: Codeunit 50005.CheckAdjmtBin
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — IF (NOT Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976947` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976949` — `Location.TESTFIELD(Code);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976950` — `Location.TESTFIELD("Adjustment Bin Code");`
- **record_validation** — IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976967-2976971` — `Bin.FIELDERROR(
          "Block Movement",
          STRSUBSTNO(
            Text000,
            Bin."Block Movement"));`

---

### Codeunit 50005.CheckBalanceQtyToHandle

- Depth: 0
- Call path: Codeunit 50005.CheckBalanceQtyToHandle
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 10 |

**Source-level effects by branch**

- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977102-2977104` — `REPEAT
            IF NOT TempWhseActivLine.GET("Activity Type","No.","Line No.") THEN BEGIN
              WhseActivLine3.COPY(WhseActivLine);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977106` — `WhseActivLine3.SETRANGE("Item No.","Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977107` — `WhseActivLine3.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977108` — `WhseActivLine3.SETRANGE("Serial No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977109` — `WhseActivLine3.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977114` — `WhseActivLine3.SETRANGE("Action Type",WhseActivLine3."Action Type"::Take);`
- **record_write** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977119` — `TempWhseActivLine.INSERT;`
- **record_filter** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977126` — `WhseActivLine3.SETRANGE("Action Type",WhseActivLine3."Action Type"::Place);`
- **record_write** — IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR
                 (WhseActivLine2.GETFILTER("Action Type") = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977131` — `TempWhseActivLine.INSERT;`

---

### Codeunit 50005.CheckBlockedBin

- Depth: 0
- Call path: Codeunit 50005.CheckBlockedBin
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (Location."Directed Put-away and Pick") THEN → IF (BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UnitOfMeasureCode)) THEN → IF ((CheckInbound AND (BinContent."Block Movement" IN [BinContent."Block Movement"::Inbound,BinContent."Block Movement"::All])) OR
             (NOT CheckInbound AND
              (BinContent."Block Movement" IN [BinContent."Block Movement"::Outbound,BinContent."Block Movement"::All]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978013` — `BinContent.FIELDERROR("Block Movement");`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN → IF (BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UnitOfMeasureCode)) ELSE → IF (Location."Bin Mandatory") THEN → IF ((CheckInbound AND (Bin."Block Movement" IN [Bin."Block Movement"::Inbound,Bin."Block Movement"::All])) OR
               (NOT CheckInbound AND (Bin."Block Movement" IN [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978020` — `Bin.FIELDERROR("Block Movement");`

---

### Codeunit 50005.CheckDefaultBin

- Depth: 0
- Call path: Codeunit 50005.CheckDefaultBin
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977076` — `BinContent.SETCURRENTKEY(Default);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977077` — `BinContent.SETRANGE(Default,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977078` — `BinContent.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977079` — `BinContent.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977080` — `BinContent.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977081` — `BinContent.SETFILTER("Bin Code",'<>%1',BinCode);`
- **exit** — IF (BinContent.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977083` — `EXIT(TRUE);`

---

### Codeunit 50005.CheckInbBin

- Depth: 0
- Call path: Codeunit 50005.CheckInbBin
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977013-2977017` — `Bin.FIELDERROR(
          "Block Movement",
          STRSUBSTNO(
            Text000,
            Bin."Block Movement"));`

---

### Codeunit 50005.CheckInboundBlockedBin

- Depth: 0
- Call path: Codeunit 50005.CheckInboundBlockedBin
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50005.CheckItemJnlLineFieldChange

- Depth: 0
- Call path: Codeunit 50005.CheckItemJnlLineFieldChange
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976790-2976794` — `WITH ItemJnlLine DO BEGIN
        IF ShowError THEN
          ERROR(Text015,
            CurrFieldCaption,
            LOWERCASE(Location.TABLECAPTION),Location.Code,Location.FIELDCAPTION("Directed Put-away and Pick"));`
- **error** — IF ("Entry Type" IN
           ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry Type"::Sale,"Entry Type"::Purchase]) THEN → IF (ShowError) THEN → IF ("Phys. Inventory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976819-2976822` — `ERROR(Text010,
                CurrFieldCaption,
                Location.TABLECAPTION,Location.Code,Location.FIELDCAPTION("Directed Put-away and Pick"),
                WhsePhysInvJnl.CAPTION);`
- **error** — IF ("Entry Type" IN
           ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry Type"::Sale,"Entry Type"::Purchase]) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976824-2976827` — `ERROR(Text010,
              CurrFieldCaption,
              Location.TABLECAPTION,Location.Code,Location.FIELDCAPTION("Directed Put-away and Pick"),
              WhseItemJnl.CAPTION);`

---

### Codeunit 50005.CheckItemJnlLineLocation

- Depth: 0
- Call path: Codeunit 50005.CheckItemJnlLineLocation
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF (NOT Location."Directed Put-away and Pick") THEN → IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976847-2976849` — `ERROR(Text011,
                  LOWERCASE(Location.TABLECAPTION),Location.Code,Location.FIELDCAPTION("Directed Put-away and Pick"),
                  WhseItemJnl.CAPTION);`
- **error** — IF ("Entry Type" = "Entry Type"::Transfer) THEN → IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976867-2976869` — `ERROR(Text012,
              LOWERCASE(Location.TABLECAPTION),Location.Code,Location.FIELDCAPTION("Directed Put-away and Pick"),
              TransferOrder.CAPTION);`

---

### Codeunit 50005.CheckItemTrackingChange

- Depth: 0
- Call path: Codeunit 50005.CheckItemTrackingChange
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **error** — IF (Location."Directed Put-away and Pick") THEN → IF (ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976892-2976894` — `ERROR(Text013,
                    LOWERCASE(Item.TABLECAPTION),
                    LOWERCASE(Location.TABLECAPTION),Location.Code,Location.FIELDCAPTION("Directed Put-away and Pick"));`
- **error** — IF (IsReclass) THEN → IF (("New Lot No." <> "Lot No.") AND
               (("Lot No." <> xTrackingSpecification."Lot No.") OR
                ("New Lot No." <> xTrackingSpecification."New Lot No.")) OR
               ("New Serial No." <> "Serial No.") AND
               (("Serial No." <> xTrackingSpecification."Serial No.") OR
                ("New Serial No." <> xTrackingSpecification."New Serial No.")) OR
               ("New Expiration Date" <> "Expiration Date") AND
               (("Expiration Date" <> xTrackingSpecification."Expiration Date") OR
                ("New Expiration Date" <> xTrackingSpecification."New Expiration Date"))) THEN → IF (Location."Directed Put-away and Pick") THEN → IF (ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976913-2976915` — `ERROR(Text014,
                    LOWERCASE(Item.TABLECAPTION),
                    LOWERCASE(Location.TABLECAPTION),Location.Code,Location.FIELDCAPTION("Directed Put-away and Pick"));`

---

### Codeunit 50005.CheckLotNo

- Depth: 0
- Call path: Codeunit 50005.CheckLotNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977693` — `BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UOMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977694` — `BinContent.SETRANGE("Lot No. Filter",LotNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977695` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **record_validation** — IF (BinContent."Quantity (Base)" < ABS(QuantityBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977697-2977698` — `BinContent.FIELDERROR(
          "Quantity (Base)",STRSUBSTNO(Text000,BinContent."Quantity (Base)" - ABS(QuantityBase)));`

---

### Codeunit 50005.CheckMaximum

- Depth: 0
- Call path: Codeunit 50005.CheckMaximum
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (ExistingValue + AdditionalValue <= MaximumValue) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976924` — `EXIT;`
- **confirmation** — IF (Location."Bin Capacity Policy" = Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap.") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976928-2976934` — `ShowError := NOT CONFIRM(
            STRSUBSTNO(
              Text001,
              ExistingValueFieldCaption,ExistingValue,MaximumValueTableCaption,
              AdditionalValueFieldCaption,AdditionalValue,AdditionalValueTableCaption,
              MaximumValueFieldCaption,MaximumValue,MaximumValueTableCaption) +
            Text002,FALSE);`
- **error** — IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976936-2976941` — `ERROR(
          STRSUBSTNO(
            Text001,
            ExistingValueFieldCaption,ExistingValue,MaximumValueTableCaption,
            AdditionalValueFieldCaption,AdditionalValue,AdditionalValueTableCaption,
            MaximumValueFieldCaption,MaximumValue,MaximumValueTableCaption));`

---

### Codeunit 50005.CheckOutbBin

- Depth: 0
- Call path: Codeunit 50005.CheckOutbBin
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_validation** — IF (ShowError) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976990-2976994` — `Bin.FIELDERROR(
          "Block Movement",
          STRSUBSTNO(
            Text000,
            Bin."Block Movement"));`

---

### Codeunit 50005.CheckOutboundBlockedBin

- Depth: 0
- Call path: Codeunit 50005.CheckOutboundBlockedBin
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50005.CheckPutAwayAvailability

- Depth: 0
- Call path: Codeunit 50005.CheckPutAwayAvailability
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (ValueToPutAway <= ValueAvailable) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977166` — `EXIT;`
- **error** — IF (Prohibit) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977168-2977171` — `ERROR(
          STRSUBSTNO(
            Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,
            CheckTableCaption,BinCode));`
- **error** — IF (NOT CONFIRM(
           STRSUBSTNO(
             Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,
             CheckTableCaption,BinCode) + STRSUBSTNO(Text002,CheckTableCaption),FALSE)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977178` — `ERROR(Text007);`

---

### Codeunit 50005.CheckSerialNo

- Depth: 0
- Call path: Codeunit 50005.CheckSerialNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 3 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977681` — `BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UOMCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977682` — `BinContent.SETRANGE("Serial No. Filter",SerialNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977683` — `BinContent.CALCFIELDS("Quantity (Base)");`
- **record_validation** — IF (BinContent."Quantity (Base)" < ABS(QuantityBase)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977685-2977686` — `BinContent.FIELDERROR(
          "Quantity (Base)",STRSUBSTNO(Text000,ABS(QuantityBase) - 1));`

---

### Codeunit 50005.CheckUserIsWhseEmployee

- Depth: 0
- Call path: Codeunit 50005.CheckUserIsWhseEmployee
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7301 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — IF (USERID <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977025` — `WhseEmployee.SETRANGE("User ID",USERID);`
- **error** — IF (USERID <> '') THEN → IF (WhseEmployee.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977027` — `ERROR(UserIsNotWhseEmployeeErr,USERID);`

---

### Codeunit 50005.CheckWhseJnlLine

- Depth: 0
- Call path: Codeunit 50005.CheckWhseJnlLine
- Object origin: CUSTOM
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
  - Evidence: `AllObjects.txt:2976618-2976622` — `ERROR(
                Text006,
                FIELDCAPTION("Zone Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF ("To Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976624-2976628` — `ERROR(
                Text006,
                FIELDCAPTION("Bin Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF (Location."Directed Put-away and Pick" AND ("From Zone Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976638-2976642` — `ERROR(
                Text006,
                FIELDCAPTION("Zone Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **error** — IF ("Entry Type" IN ["Entry Type"::"Negative Adjmt.","Entry Type"::Movement]) THEN → IF (SourceJnl = SourceJnl::" ") THEN → IF ("From Bin Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976644-2976648` — `ERROR(
                Text006,
                FIELDCAPTION("Bin Code"),"Whse. Document Type",
                FIELDCAPTION("Whse. Document No."),"Whse. Document No.",
                FIELDCAPTION("Line No."),"Whse. Document Line No.");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::" ",SourceJnl::ItemJnl → IF (("From Bin Code" <> '') AND
                 ("From Bin Code" <> Location."Adjustment Bin Code") AND
                 Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976664-2976666` — `BinContent.GET(
                  "Location Code","From Bin Code",
                  "Item No.","Variant Code","Unit of Measure Code");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::OutputJnl,SourceJnl::ConsumpJnl → IF (("From Bin Code" <> '') AND
                 Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976698-2976700` — `BinContent.GET(
                  "Location Code","From Bin Code",
                  "Item No.","Variant Code","Unit of Measure Code");`
- **record_lookup** — CASE (SourceJnl) = SourceJnl::WhseJnl → IF (("From Bin Code" <> '') AND
                 ("From Bin Code" <> Location."Adjustment Bin Code") AND
                 Location."Directed Put-away and Pick") THEN → IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976727-2976729` — `BinContent.GET(
                    "Location Code","From Bin Code",
                    "Item No.","Variant Code","Unit of Measure Code");`

---

### Codeunit 50005.CreateWhseJnlLine

- Depth: 0
- Call path: Codeunit 50005.CreateWhseJnlLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976278-2976283` — `WITH ItemJnlLine DO BEGIN
        IF ((NOT "Phys. Inventory") AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) OR
           ("Value Entry Type" IN ["Value Entry Type"::Rounding,"Value Entry Type"::Revaluation]) OR
           Adjustment
        THEN
          EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976398` — `EXIT(TRUE);`

---

### Codeunit 50005.CreateWhseJnlLineFromConsumJnl

- Depth: 0
- Call path: Codeunit 50005.CreateWhseJnlLineFromConsumJnl
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976476-2976480` — `WITH ItemJnlLine DO BEGIN
        IF Adjustment OR
           ("Value Entry Type" IN ["Value Entry Type"::Rounding,"Value Entry Type"::Revaluation])
        THEN
          EXIT(FALSE);`
- **record_validation** — IF (SourceLineFound) THEN → IF (Quantity > 0) THEN → IF (Location."Bin Mandatory" AND Location."Require Pick" AND Location."Require Shipment") THEN → IF ((ProdOrderCompLine."Planning Level Code" = 0) AND
                 ((ProdOrderCompLine."Flushing Method" = ProdOrderCompLine."Flushing Method"::Manual) OR
                  (ProdOrderCompLine."Flushing Method" = ProdOrderCompLine."Flushing Method"::"Pick + Backward") OR
                  ((ProdOrderCompLine."Flushing Method" = ProdOrderCompLine."Flushing Method"::"Pick + Forward") AND
                   (ProdOrderCompLine."Routing Link Code" <> '')))) THEN → IF (ProdOrderCompLine."Qty. Picked (Base)" < "Quantity (Base)") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976506` — `ProdOrderCompLine.FIELDERROR("Qty. Picked (Base)");`

---

### Codeunit 50005.CreateWhseJnlLineFromOutputJnl

- Depth: 0
- Call path: Codeunit 50005.CreateWhseJnlLineFromOutputJnl
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2976404-2976408` — `WITH ItemJnlLine DO BEGIN
        IF Adjustment OR
           ("Value Entry Type" IN ["Value Entry Type"::Rounding,"Value Entry Type"::Revaluation])
        THEN
          EXIT(FALSE);`

---

### Codeunit 50005.FindBin

- Depth: 0
- Call path: Codeunit 50005.FindBin
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977752` — `Bin.SETCURRENTKEY("Location Code","Zone Code",Code);`
- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977753` — `Bin.SETRANGE("Location Code",LocationCode);`
- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977754` — `Bin.SETRANGE("Zone Code",ZoneCode);`
- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977755` — `Bin.SETRANGE(Code,BinCode);`
- **record_lookup** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977756` — `Bin.FINDFIRST;`
- **record_lookup** — IF (ZoneCode <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977758` — `Bin.GET(LocationCode,BinCode);`

---

### Codeunit 50005.FindBinContent

- Depth: 0
- Call path: Codeunit 50005.FindBinContent
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977765` — `BinContent.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977766` — `BinContent.SETRANGE("Bin Code",BinCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977767` — `BinContent.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977768` — `BinContent.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — IF (ZoneCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977770` — `BinContent.SETRANGE("Zone Code",ZoneCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977771` — `BinContent.FINDFIRST;`

---

### Codeunit 50005.GetAllowedLocation

- Depth: 0
- Call path: Codeunit 50005.GetAllowedLocation
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977233` — `EXIT('<>''''');`

---

### Codeunit 50005.GetATOSalesLine

- Depth: 0
- Call path: Codeunit 50005.GetATOSalesLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 1 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (SourceType <> DATABASE::"Sales Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977931` — `EXIT(FALSE);`
- **exit** — IF (SalesLine.GET(SourceSubtype,SourceID,SourceRefNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977933` — `EXIT(SalesLine."Qty. to Asm. to Order (Base)" <> 0);`

---

### Codeunit 50005.GetBaseUOM

- Depth: 0
- Call path: Codeunit 50005.GetBaseUOM
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977284` — `EXIT(Item."Base Unit of Measure");`

---

### Codeunit 50005.GetBin

- Depth: 0
- Call path: Codeunit 50005.GetBin
- Object origin: CUSTOM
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
  - Evidence: `AllObjects.txt:2977265` — `Bin.GET(LocationCode,BinCode);`
- **record_validation** — IF (Location."Directed Put-away and Pick") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977269` — `Bin.TESTFIELD("Zone Code");`

---

### Codeunit 50005.GetCaption

- Depth: 0
- Call path: Codeunit 50005.GetCaption
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Source-level effects by branch**

- **exit** — CASE (Selection) = 0 → CASE (DestType) = DestType::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977819` — `EXIT(Vendor.TABLECAPTION + ' ' + Vendor.FIELDCAPTION("No."));`
- **exit** — CASE (Selection) = 0 → CASE (DestType) = DestType::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977821` — `EXIT(Customer.TABLECAPTION + ' ' + Customer.FIELDCAPTION("No."));`
- **exit** — CASE (Selection) = 0 → CASE (DestType) = DestType::Location (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977823` — `EXIT(Location.TABLECAPTION + ' ' + Location.FIELDCAPTION(Code));`
- **exit** — CASE (Selection) = 0 → CASE (DestType) = DestType::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977825` — `EXIT(Item.TABLECAPTION + ' ' + Item.FIELDCAPTION("No."));`
- **exit** — CASE (Selection) = 0 → CASE (DestType) = DestType::Family (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977827` — `EXIT(Family.TABLECAPTION + ' ' + Family.FIELDCAPTION("No."));`
- **exit** — CASE (Selection) = 0 → CASE (DestType) = DestType::"Sales Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977829` — `EXIT(Text009 + ' ' + SalesHeader.FIELDCAPTION("No."));`
- **exit** — CASE (Selection) = 0 → CASE (DestType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977831` — `EXIT(WhseActivHdr.FIELDCAPTION("Destination No."));`
- **exit** — CASE (Selection) = 1 → CASE (DestType) = DestType::Vendor (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977836` — `EXIT(Vendor.TABLECAPTION + ' ' + Vendor.FIELDCAPTION(Name));`
- **exit** — CASE (Selection) = 1 → CASE (DestType) = DestType::Customer (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977838` — `EXIT(Customer.TABLECAPTION + ' ' + Customer.FIELDCAPTION(Name));`
- **exit** — CASE (Selection) = 1 → CASE (DestType) = DestType::Location (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977840` — `EXIT(Location.TABLECAPTION + ' ' + Location.FIELDCAPTION(Name));`
- **exit** — CASE (Selection) = 1 → CASE (DestType) = DestType::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977842` — `EXIT(Item.TABLECAPTION + ' ' + Item.FIELDCAPTION(Description));`
- **exit** — CASE (Selection) = 1 → CASE (DestType) = DestType::Family (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977844` — `EXIT(Family.TABLECAPTION + ' ' + Family.FIELDCAPTION(Description));`
- **exit** — CASE (Selection) = 1 → CASE (DestType) = DestType::"Sales Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977846` — `EXIT(Text009 + ' ' + SalesHeader.FIELDCAPTION("Sell-to Customer Name"));`
- **exit** — CASE (Selection) = 1 → CASE (DestType) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977848` — `EXIT(Text008);`
- **exit** — CASE (Selection) = 2 → IF (SourceDoc IN [
                           SourceDoc::"Purchase Order",
                           SourceDoc::"Purchase Return Order"]) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977855` — `EXIT(PurchHeader.FIELDCAPTION("Vendor Shipment No."))`
- **exit** — CASE (Selection) = 2 → IF (SourceDoc IN [
                           SourceDoc::"Purchase Order",
                           SourceDoc::"Purchase Return Order"]) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977857` — `EXIT(WhseActivHdr.FIELDCAPTION("External Document No."));`
- **exit** — CASE (Selection) = 3 → CASE (SourceDoc) = SourceDoc::"Purchase Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977861` — `EXIT(PurchHeader.FIELDCAPTION("Vendor Invoice No."));`
- **exit** — CASE (Selection) = 3 → CASE (SourceDoc) = SourceDoc::"Purchase Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977863` — `EXIT(PurchHeader.FIELDCAPTION("Vendor Cr. Memo No."));`
- **exit** — CASE (Selection) = 3 → CASE (SourceDoc) ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977865` — `EXIT(WhseActivHdr.FIELDCAPTION("External Document No.2"));`

---

### Codeunit 50005.GetDefaultBin

- Depth: 0
- Call path: Codeunit 50005.GetDefaultBin
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7302 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977061` — `BinContent.SETCURRENTKEY(Default);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977062` — `BinContent.SETRANGE(Default,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977063` — `BinContent.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977064` — `BinContent.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977065` — `BinContent.SETRANGE("Variant Code",VariantCode);`
- **exit** — IF (BinContent.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977068` — `EXIT(TRUE);`

---

### Codeunit 50005.GetDefaultLocation

- Depth: 0
- Call path: Codeunit 50005.GetDefaultLocation
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7301 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — IF (USERID <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977048` — `WhseEmployee.SETCURRENTKEY(Default);`
- **record_filter** — IF (USERID <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977049` — `WhseEmployee.SETRANGE(Default,TRUE);`
- **record_filter** — IF (USERID <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977050` — `WhseEmployee.SETRANGE("User ID",USERID);`
- **error** — IF (USERID <> '') THEN → IF (NOT WhseEmployee.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977052` — `ERROR(Text003,USERID);`
- **exit** — IF (USERID <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977053` — `EXIT(WhseEmployee."Location Code");`

---

### Codeunit 50005.GetDestinationName

- Depth: 0
- Call path: Codeunit 50005.GetDestinationName
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 18 | READ | 1 |
| Table 23 | READ | 1 |
| Table 27 | READ | 1 |
| Table 36 | READ | 1 |
| Table 99000773 | READ | 1 |

**Source-level effects by branch**

- **exit** — CASE (DestType) = DestType::Customer → IF (Customer.GET(DestNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977882` — `EXIT(Customer.Name);`
- **exit** — CASE (DestType) = DestType::Vendor → IF (Vendor.GET(DestNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977885` — `EXIT(Vendor.Name);`
- **exit** — CASE (DestType) = DestType::Location → IF (Location.GET(DestNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977888` — `EXIT(Location.Name);`
- **exit** — CASE (DestType) = DestType::Item → IF (Item.GET(DestNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977891` — `EXIT(Item.Description);`
- **exit** — CASE (DestType) = DestType::Family → IF (Family.GET(DestNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977894` — `EXIT(Family.Description);`
- **exit** — CASE (DestType) = DestType::"Sales Order" → IF (SalesHeader.GET(SalesHeader."Document Type"::Order,DestNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977897` — `EXIT(SalesHeader."Sell-to Customer Name");`

---

### Codeunit 50005.GetErrorLog

- Depth: 0
- Call path: Codeunit 50005.GetErrorLog
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977219` — `NewTempErrorLog.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977223` — `NewTempErrorLog.INSERT;`

---

### Codeunit 50005.GetItem

- Depth: 0
- Call path: Codeunit 50005.GetItem
- Object origin: CUSTOM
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
  - Evidence: `AllObjects.txt:2977290` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977292` — `Item.GET(ItemNo);`
- **record_lookup** — IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977294` — `ItemTrackingCode.GET(Item."Item Tracking Code")`

---

### Codeunit 50005.GetItemUnitOfMeasure

- Depth: 0
- Call path: Codeunit 50005.GetItemUnitOfMeasure
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

---

### Codeunit 50005.GetLastOperationFromBinCode

- Depth: 0
- Call path: Codeunit 50005.GetLastOperationFromBinCode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978044` — `EXIT(GetProdCenterBinCode(Type,"No.",LocationCode,UseFlushingMethod,FlushingMethod));`

---

### Codeunit 50005.GetLocation

- Depth: 0
- Call path: Codeunit 50005.GetLocation
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (LocationCode = '') ELSE → IF (Location.Code <> LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977257` — `Location.GET(LocationCode);`

---

### Codeunit 50005.GetMachineCenterBinCode

- Depth: 0
- Call path: Codeunit 50005.GetMachineCenterBinCode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000758 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (MachineCenter.GET(MachineCenterNo)) THEN → IF ((MachineCenter."Location Code" = LocationCode) AND
           (MachineCenter."From-Production Bin Code" <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978093` — `EXIT(MachineCenter.GetBinCode(UseFlushingMethod,FlushingMethod));`
- **exit** — IF (MachineCenter.GET(MachineCenterNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978095` — `EXIT(GetWorkCenterBinCode(MachineCenter."Work Center No.",LocationCode,UseFlushingMethod,FlushingMethod));`

---

### Codeunit 50005.GetPlanningRtngLastOperationFromBinCode

- Depth: 0
- Call path: Codeunit 50005.GetPlanningRtngLastOperationFromBinCode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978071` — `EXIT(GetProdCenterBinCode(Type,"No.",LocationCode,FALSE,0));`

---

### Codeunit 50005.GetProdCenterBinCode

- Depth: 0
- Call path: Codeunit 50005.GetProdCenterBinCode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — CASE (Type) = Type::"Work Center" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978079` — `EXIT(GetWorkCenterBinCode(No,LocationCode,UseFlushingMethod,FlushingMethod));`
- **exit** — CASE (Type) = Type::"Machine Center" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978081` — `EXIT(GetMachineCenterBinCode(No,LocationCode,UseFlushingMethod,FlushingMethod));`

---

### Codeunit 50005.GetProdOrderCompLine

- Depth: 0
- Call path: Codeunit 50005.GetProdOrderCompLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ((ProdOrderNo = '') OR
         (ProdOrderLineNo = 0) OR
         (ProdOrdCompLineNo = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977305` — `EXIT(FALSE);`
- **exit** — IF ((ProdOrderCompLine.Status <> Status) OR
         (ProdOrderCompLine."Prod. Order No." <> ProdOrderNo) OR
         (ProdOrderCompLine."Prod. Order Line No." <> ProdOrderLineNo) OR
         (ProdOrderCompLine."Line No." <> ProdOrdCompLineNo)) THEN → IF (ProdOrderCompLine.GET(Status,ProdOrderNo,ProdOrderLineNo,ProdOrdCompLineNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977312` — `EXIT(TRUE);`
- **exit** — IF ((ProdOrderCompLine.Status <> Status) OR
         (ProdOrderCompLine."Prod. Order No." <> ProdOrderNo) OR
         (ProdOrderCompLine."Prod. Order Line No." <> ProdOrderLineNo) OR
         (ProdOrderCompLine."Line No." <> ProdOrdCompLineNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977314` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977316` — `EXIT(TRUE);`

---

### Codeunit 50005.GetProdRtngLastOperationFromBinCode

- Depth: 0
- Call path: Codeunit 50005.GetProdRtngLastOperationFromBinCode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (FINDLAST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978058` — `EXIT(GetProdCenterBinCode(Type,"No.",LocationCode,FALSE,0));`

---

### Codeunit 50005.GetWhseJnlLineBinCode

- Depth: 0
- Call path: Codeunit 50005.GetWhseJnlLineBinCode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 242 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (BinCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978029` — `EXIT(AdjBinCode);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978030` — `SourceCodeSetup.GET;`
- **exit** — IF (SourceCode = SourceCodeSetup."Service Management") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978032` — `EXIT(BinCode);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978033` — `EXIT(AdjBinCode);`

---

### Codeunit 50005.GetWorkCenterBinCode

- Depth: 0
- Call path: Codeunit 50005.GetWorkCenterBinCode
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000754 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (WorkCenter.GET(WorkCenterNo)) THEN → IF (WorkCenter."Location Code" = LocationCode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2978105` — `EXIT(WorkCenter.GetBinCode(UseFlushingMethod,FlushingMethod));`

---

### Codeunit 50005.HandleError

- Depth: 0
- Call path: Codeunit 50005.HandleError
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (LogErrors) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977206` — `ERROR(ErrorText);`

---

### Codeunit 50005.InitErrorLog

- Depth: 0
- Call path: Codeunit 50005.InitErrorLog
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977184` — `TempErrorLog.DELETEALL;`

---

### Codeunit 50005.InsertErrorLog

- Depth: 0
- Call path: Codeunit 50005.InsertErrorLog
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977213` — `TempErrorLog.INSERT;`

---

### Codeunit 50005.LocationIsAllowed

- Depth: 0
- Call path: Codeunit 50005.LocationIsAllowed
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977242` — `EXIT(TRUE);`

---

### Codeunit 50005.LocationIsAllowedToView

- Depth: 0
- Call path: Codeunit 50005.LocationIsAllowedToView
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977248` — `EXIT(TRUE);`

---

### Codeunit 50005.SerialNoOnInventory

- Depth: 0
- Call path: Codeunit 50005.SerialNoOnInventory
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977673` — `EXIT("Qty. (Base)" > 0);`

---

### Codeunit 50005.SetFiltersOnATOInvtPick

- Depth: 0
- Call path: Codeunit 50005.SetFiltersOnATOInvtPick
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

---

### Codeunit 50005.SetFiltersOnATOWhseShpt

- Depth: 0
- Call path: Codeunit 50005.SetFiltersOnATOWhseShpt
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

---

### Codeunit 50005.SetTransferLine

- Depth: 0
- Call path: Codeunit 50005.SetTransferLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 1 |

---

### Codeunit 50005.ShowPostedSourceDoc

- Depth: 0
- Call path: Codeunit 50005.ShowPostedSourceDoc
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 110 | READ | 1 |
| Table 120 | READ | 1 |
| Table 5744 | READ | 1 |
| Table 5746 | READ | 1 |
| Table 6650 | READ | 1 |
| Table 6660 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — CASE (PostedSourceDoc) = PostedSourceDoc::"Posted Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977479` — `PostedSalesShptHeader.SETRANGE("No.",PostedSourceNo);`
- **record_filter** — CASE (PostedSourceDoc) = PostedSourceDoc::"Posted Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977485` — `PostedPurchRcptHeader.SETRANGE("No.",PostedSourceNo);`
- **record_filter** — CASE (PostedSourceDoc) = PostedSourceDoc::"Posted Return Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977491` — `PostedRtrnShptHeader.SETRANGE("No.",PostedSourceNo);`
- **record_filter** — CASE (PostedSourceDoc) = PostedSourceDoc::"Posted Return Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977497` — `PostedRtrnRcptHeader.SETRANGE("No.",PostedSourceNo);`
- **record_filter** — CASE (PostedSourceDoc) = PostedSourceDoc::"Posted Transfer Shipment" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977503` — `TransShptHeader.SETRANGE("No.",PostedSourceNo);`
- **record_filter** — CASE (PostedSourceDoc) = PostedSourceDoc::"Posted Transfer Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977509` — `TransRcptHeader.SETRANGE("No.",PostedSourceNo);`

---

### Codeunit 50005.ShowPostedWhseShptLine

- Depth: 0
- Call path: Codeunit 50005.ShowPostedWhseShptLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7323 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977394` — `PostedWhseShptLine.SETCURRENTKEY("Whse. Shipment No.","Whse Shipment Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977395` — `PostedWhseShptLine.SETRANGE("Whse. Shipment No.",WhseDocNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977396` — `PostedWhseShptLine.SETRANGE("Whse Shipment Line No.",WhseDocLineNo);`

---

### Codeunit 50005.ShowSourceDoc

- Depth: 0
- Call path: Codeunit 50005.ShowSourceDoc
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 2 |
| Table 38 | READ | 2 |
| Table 5740 | READ | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977528` — `SalesHeader.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977536` — `PurchHeader.SETRANGE("Document Type",SourceSubType);`

---

### Codeunit 50005.ShowSourceDocCard

- Depth: 0
- Call path: Codeunit 50005.ShowSourceDocCard
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 36 | READ | 2 |
| Table 38 | READ | 2 |
| Table 5405 | READ | 2 |
| Table 5740 | READ | 1 |
| Table 900 | READ | 2 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977568` — `SalesHeader.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977584` — `PurchHeader.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Line", DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977606` — `ProdOrder.SETRANGE(Status,SourceSubType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977614` — `AssemblyHeader.SETRANGE("Document Type",SourceSubType);`
- **object_run** — CASE (SourceType) = DATABASE::"Assembly Line" → IF (AssemblyHeader.GET(SourceSubType,SourceNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977616` — `PAGE.RUNMODAL(PAGE::"Assembly Order",AssemblyHeader);`

---

### Codeunit 50005.ShowSourceDocLine

- Depth: 0
- Call path: Codeunit 50005.ShowSourceDocLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |
| Table 39 | READ | 3 |
| Table 5407 | READ | 4 |
| Table 5741 | READ | 2 |
| Table 901 | READ | 3 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977416` — `SalesLine.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977417` — `SalesLine.SETRANGE("Document No.",SourceNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977418` — `SalesLine.SETRANGE("Line No.",SourceLineNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977424` — `PurchLine.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977425` — `PurchLine.SETRANGE("Document No.",SourceNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977426` — `PurchLine.SETRANGE("Line No.",SourceLineNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977432` — `TransLine.SETRANGE("Document No.",SourceNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977433` — `TransLine.SETRANGE("Line No.",SourceLineNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977439` — `ProdOrderComp.SETRANGE(Status,SourceSubType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977440` — `ProdOrderComp.SETRANGE("Prod. Order No.",SourceNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977441` — `ProdOrderComp.SETRANGE("Prod. Order Line No.",SourceLineNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977442` — `ProdOrderComp.SETRANGE("Line No.",SourceSubLineNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977453` — `AssemblyLine.SETRANGE("Document Type",SourceSubType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977454` — `AssemblyLine.SETRANGE("Document No.",SourceNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977455` — `AssemblyLine.SETRANGE("Line No.",SourceLineNo);`
- **object_run** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977456` — `PAGE.RUN(PAGE::"Assembly Lines",AssemblyLine);`

---

### Codeunit 50005.ShowWhseDocLine

- Depth: 0
- Call path: Codeunit 50005.ShowWhseDocLine
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 17

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5406 | READ | 3 |
| Table 7317 | READ | 2 |
| Table 7319 | READ | 2 |
| Table 7321 | READ | 2 |
| Table 7332 | READ | 2 |
| Table 7334 | READ | 2 |
| Table 901 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — CASE (WhseDocType) = WhseDocType::Receipt (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977338` — `WhseRcptLine.SETRANGE("No.",WhseDocNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::Receipt (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977339` — `WhseRcptLine.SETRANGE("Line No.",WhseDocLineNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::"Posted Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977345` — `PostedWhseRcptLine.SETRANGE("No.",WhseDocNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::"Posted Receipt" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977346` — `PostedWhseRcptLine.SETRANGE("Line No.",WhseDocLineNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::Shipment (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977352` — `WhseShptLine.SETRANGE("No.",WhseDocNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::Shipment (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977353` — `WhseShptLine.SETRANGE("Line No.",WhseDocLineNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::"Internal Put-away" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977359` — `WhseInternalPutawayLine.SETRANGE("No.",WhseDocNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::"Internal Put-away" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977360` — `WhseInternalPutawayLine.SETRANGE("Line No.",WhseDocLineNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::"Internal Pick" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977366` — `WhseInternalPickLine.SETRANGE("No.",WhseDocNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::"Internal Pick" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977367` — `WhseInternalPickLine.SETRANGE("Line No.",WhseDocLineNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::Production (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977373` — `ProdOrderLine.SETRANGE(Status,ProdOrderLine.Status::Released);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::Production (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977374` — `ProdOrderLine.SETRANGE("Prod. Order No.",WhseDocNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::Production (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977375` — `ProdOrderLine.SETRANGE("Line No.",WhseDocLineNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::Assembly (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977381` — `AssemblyLine.SETRANGE("Document Type",AssemblyLine."Document Type"::Order);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::Assembly (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977382` — `AssemblyLine.SETRANGE("Document No.",WhseDocNo);`
- **record_filter** — CASE (WhseDocType) = WhseDocType::Assembly (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977383` — `AssemblyLine.SETRANGE("Line No.",WhseDocLineNo);`
- **object_run** — CASE (WhseDocType) = WhseDocType::Assembly (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977384` — `PAGE.RUN(PAGE::"Assembly Lines",AssemblyLine);`

---

### Codeunit 50005.TransferWhseItemTrkg

- Depth: 0
- Call path: Codeunit 50005.TransferWhseItemTrkg
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT (WhseSNRequired OR WhseLNRequired)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977630` — `EXIT;`
- **record_validation** — IF (WhseSNRequired) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2977632` — `WhseJnlLine.TESTFIELD("Qty. per Unit of Measure",1);`

---

### Codeunit 5775.GetSourceDocument

- Depth: 1
- Call path: Codeunit 50005.CreateWhseJnlLine → Codeunit 5775.GetSourceDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890382` — `EXIT(SourceDocument::"S. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890384` — `EXIT(SourceDocument::"S. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890386` — `EXIT(SourceDocument::"S. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Sales Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890388` — `EXIT(SourceDocument::"S. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890393` — `EXIT(SourceDocument::"P. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890395` — `EXIT(SourceDocument::"P. Invoice");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890397` — `EXIT(SourceDocument::"P. Credit Memo");`
- **exit** — CASE (SourceType) = DATABASE::"Purchase Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890399` — `EXIT(SourceDocument::"P. Return Order");`
- **exit** — CASE (SourceType) = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890402` — `EXIT(SourceDocument::"Serv. Order");`
- **exit** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890404` — `EXIT(SourceDocument::"Prod. Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890406` — `EXIT(SourceDocument::"Assembly Consumption");`
- **exit** — CASE (SourceType) = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890408` — `EXIT(SourceDocument::"Assembly Order");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890412` — `EXIT(SourceDocument::"Outb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Transfer Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890414` — `EXIT(SourceDocument::"Inb. Transfer");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890419` — `EXIT(SourceDocument::"Item Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890421` — `EXIT(SourceDocument::"Reclass. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890423` — `EXIT(SourceDocument::"Phys. Invt. Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 4 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890425` — `EXIT(SourceDocument::"Consumption Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Item Journal Line" → CASE (SourceSubtype) = 5 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890427` — `EXIT(SourceDocument::"Output Jnl.");`
- **exit** — CASE (SourceType) = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890430` — `EXIT(SourceDocument::"Job Jnl.");`
- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2890432` — `ERROR(Text000);`

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 1
- Call path: Codeunit 50005.CheckWhseJnlLine → Codeunit 6500.CheckWhseItemTrkgSetup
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

### Table 7302.CheckDecreaseBinContent

- Depth: 1
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent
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

### Table 7302.CheckIncreaseBinContent

- Depth: 1
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF ("Bin Code" = Location."Adjustment Bin Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191354` — `EXIT;`
- **exit** — IF (NOT CheckWhseClass(IgnoreError)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191357` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191392` — `EXIT(TRUE);`

---

### Table 7354.CheckIncreaseBin

- Depth: 1
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7354.CheckIncreaseBin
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
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7354.CheckWhseClass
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

### Table 99000754.GetBinCode

- Depth: 1
- Call path: Codeunit 50005.GetWorkCenterBinCode → Table 99000754.GetBinCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT UseFlushingMethod) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:229114` — `EXIT("From-Production Bin Code");`
- **exit** — CASE (FlushingMethod) = FlushingMethod::Manual,
        FlushingMethod::"Pick + Forward",
        FlushingMethod::"Pick + Backward" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:229120` — `EXIT("To-Production Bin Code");`
- **exit** — CASE (FlushingMethod) = FlushingMethod::Forward,
        FlushingMethod::Backward (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:229123` — `EXIT("Open Shop Floor Bin Code");`

---

### Table 99000758.GetBinCode

- Depth: 1
- Call path: Codeunit 50005.GetMachineCenterBinCode → Table 99000758.GetBinCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT UseFlushingMethod) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:229966` — `EXIT("From-Production Bin Code");`
- **exit** — CASE (FlushingMethod) = FlushingMethod::Manual,
        FlushingMethod::"Pick + Forward",
        FlushingMethod::"Pick + Backward" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:229972` — `EXIT("To-Production Bin Code");`
- **exit** — CASE (FlushingMethod) = FlushingMethod::Forward,
        FlushingMethod::Backward (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:229975` — `EXIT("Open Shop Floor Bin Code");`

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 2
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent → Codeunit 5402.GetQtyPerUnitOfMeasure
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

### Codeunit 7302.CheckPutAwayAvailability

- Depth: 2
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Codeunit 7302.CheckPutAwayAvailability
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

### Table 7302.CalcQtyAvailToPutAway

- Depth: 2
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7302.CalcQtyAvailToPutAway
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191228-191230` — `EXIT(
        ROUND("Max. Qty." * "Qty. per Unit of Measure",0.00001) -
        ("Quantity (Base)" + "Put-away Quantity (Base)" - ExcludeQtyBase + "Positive Adjmt. Qty. (Base)"));`

---

### Table 7302.CalcQtyAvailToTake

- Depth: 2
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent → Table 7302.CalcQtyAvailToTake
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

### Table 7302.CheckWhseClass

- Depth: 2
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7302.CheckWhseClass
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
  - Evidence: `AllObjects.txt:191402` — `EXIT("Warehouse Class Code" = ProductGroup."Warehouse Class Code");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191404` — `EXIT(TRUE);`

---

### Table 7302.GetBin

- Depth: 2
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7302.GetBin
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7354 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ((LocationCode = '') OR (BinCode = '')) ELSE → IF ((Bin."Location Code" <> LocationCode) OR
           (Bin.Code <> BinCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191438` — `Bin.GET(LocationCode,BinCode);`

---

### Table 7302.GetItem

- Depth: 2
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent → Table 7302.GetItem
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
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7302.CheckDecreaseBinContent → Table 7302.GetLocation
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
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7302.CheckIncreaseBinContent → Table 7354.CalcCubageAndWeight
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 7354.GetItem

- Depth: 2
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7354.CheckWhseClass → Table 7354.GetItem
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
- Call path: Codeunit 50005.CheckWhseJnlLine → Table 7354.CheckIncreaseBin → Table 7354.GetLocation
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

### Codeunit 50005.BinContentLookUp2

IF condition: ItemTrackingCode."SN Warehouse Tracking"
- Source: AllObjects.txt:2977729
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Warehouse Tracking [Field 15, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemTrackingCode."SN Warehouse Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SerialNo <> ''
- Source: AllObjects.txt:2977730
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode."SN Warehouse Tracking") = True
    - Unresolved incoming values: SerialNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."Lot Warehouse Tracking"
- Source: AllObjects.txt:2977732
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Warehouse Tracking [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode."SN Warehouse Tracking") = True -> IF (SerialNo <> '') = True
    - Unresolved incoming values: ItemTrackingCode."Lot Warehouse Tracking"
  - Incoming path 2: IF (ItemTrackingCode."SN Warehouse Tracking") = True -> IF (SerialNo <> '') = False
    - Unresolved incoming values: ItemTrackingCode."Lot Warehouse Tracking"
  - Incoming path 3: IF (ItemTrackingCode."SN Warehouse Tracking") = False
    - Unresolved incoming values: ItemTrackingCode."Lot Warehouse Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LotNo <> ''
- Source: AllObjects.txt:2977733
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode."SN Warehouse Tracking") = True -> IF (SerialNo <> '') = True -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True
    - Unresolved incoming values: LotNo
  - Incoming path 2: IF (ItemTrackingCode."SN Warehouse Tracking") = True -> IF (SerialNo <> '') = False -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True
    - Unresolved incoming values: LotNo
  - Incoming path 3: IF (ItemTrackingCode."SN Warehouse Tracking") = False -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True
    - Unresolved incoming values: LotNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ZoneCode <> ''
- Source: AllObjects.txt:2977736
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode."SN Warehouse Tracking") = True -> IF (SerialNo <> '') = True -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ZoneCode
  - Incoming path 2: IF (ItemTrackingCode."SN Warehouse Tracking") = True -> IF (SerialNo <> '') = False -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ZoneCode
  - Incoming path 3: IF (ItemTrackingCode."SN Warehouse Tracking") = False -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (LotNo <> '') = True
    - Unresolved incoming values: ZoneCode
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.FINDFIRST
- Source: AllObjects.txt:2977740
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode."SN Warehouse Tracking") = True -> IF (SerialNo <> '') = True -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (LotNo <> '') = True -> IF (ZoneCode <> '') = True
    - Unresolved incoming values: BinContent.FINDFIRST
  - Incoming path 2: IF (ItemTrackingCode."SN Warehouse Tracking") = True -> IF (SerialNo <> '') = False -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (LotNo <> '') = True -> IF (ZoneCode <> '') = True
    - Unresolved incoming values: BinContent.FINDFIRST
  - Incoming path 3: IF (ItemTrackingCode."SN Warehouse Tracking") = False -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (LotNo <> '') = True -> IF (ZoneCode <> '') = True
    - Unresolved incoming values: BinContent.FINDFIRST
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,BinContent) = ACTION::LookupOK
- Source: AllObjects.txt:2977743
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode."SN Warehouse Tracking") = True -> IF (SerialNo <> '') = True -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (LotNo <> '') = True -> IF (ZoneCode <> '') = True -> IF (BinContent.FINDFIRST) = True
    - Unresolved incoming values: BinContent, ACTION
  - Incoming path 2: IF (ItemTrackingCode."SN Warehouse Tracking") = True -> IF (SerialNo <> '') = False -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (LotNo <> '') = True -> IF (ZoneCode <> '') = True -> IF (BinContent.FINDFIRST) = True
    - Unresolved incoming values: BinContent, ACTION
  - Incoming path 3: IF (ItemTrackingCode."SN Warehouse Tracking") = False -> IF (ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (LotNo <> '') = True -> IF (ZoneCode <> '') = True -> IF (BinContent.FINDFIRST) = True
    - Unresolved incoming values: BinContent, ACTION
  - 33 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.BinLookUp

IF condition: ZoneCode <> ''
- Source: AllObjects.txt:2977708
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ZoneCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(0,Bin) = ACTION::LookupOK
- Source: AllObjects.txt:2977710
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ZoneCode <> '') = True
    - Unresolved incoming values: Bin, ACTION
  - Incoming path 2: IF (ZoneCode <> '') = False
    - Unresolved incoming values: Bin, ACTION
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CalcCubageAndWeight

IF condition: ItemNo <> ''
- Source: AllObjects.txt:2977033
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CalcLineReservedQtyNotonInvt

IF condition: SourceType = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2977786
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FIND('-')
- Source: AllObjects.txt:2977796
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType = DATABASE::"Prod. Order Component") = True
  - Incoming path 2: IF (SourceType = DATABASE::"Prod. Order Component") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CalcQtyBaseOnATOInvtPick

IF condition: WhseActivityLine.FINDSET
- Source: AllObjects.txt:2977967
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WhseActivityLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CalcReservEntryQuantity

IF condition: "Source Type" = DATABASE::"Prod. Order Component"
- Source: AllObjects.txt:2977913
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry.FINDFIRST
- Source: AllObjects.txt:2977922
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Source Type" = DATABASE::"Prod. Order Component") = True
    - Unresolved incoming values: ReservEntry.FINDFIRST
  - Incoming path 2: IF ("Source Type" = DATABASE::"Prod. Order Component") = False
    - Unresolved incoming values: ReservEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckAdjBinCode

IF condition: NOT Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976759
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item
- Source: AllObjects.txt:2976763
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
- Source: AllObjects.txt:2976767
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Bin Code" <> Location."Adjustment Bin Code"
- Source: AllObjects.txt:2976769
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = False -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = False -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.")
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "To Bin Code" <> Location."Adjustment Bin Code"
- Source: AllObjects.txt:2976772
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = False -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = False -> CASE "Entry Type" IN ("Entry Type"::"Negative Adjmt.")
    - Unresolved incoming values: Location."Adjustment Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldCapTxt <> ''
- Source: AllObjects.txt:2976775
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.") -> IF ("From Bin Code" <> Location."Adjustment Bin Code") = True
    - FieldCapTxt := FIELDCAPTION("From Bin Code") (source line 2976770)
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Positive Adjmt.") -> IF ("From Bin Code" <> Location."Adjustment Bin Code") = False
    - Unresolved incoming values: FieldCapTxt
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF (WarehouseJournalTemplate.Type <> WarehouseJournalTemplate.Type::Item) = True -> CASE "Entry Type" IN ("Entry Type"::"Negative Adjmt.") -> IF ("To Bin Code" <> Location."Adjustment Bin Code") = True
    - FieldCapTxt := FIELDCAPTION("To Bin Code") (source line 2976773)
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckAdjmtBin

IF condition: NOT Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976946
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PosEntryType AND (Quantity > 0)) OR          (NOT PosEntryType AND (Quantity < 0))
- Source: AllObjects.txt:2976954
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: PosEntryType, Quantity
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: PosEntryType, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (PosEntryType AND (Quantity < 0)) OR            (NOT PosEntryType AND (Quantity > 0))
- Source: AllObjects.txt:2976960
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PosEntryType AND (Quantity > 0)) OR          (NOT PosEntryType AND (Quantity < 0))) = False
    - Unresolved incoming values: PosEntryType, Quantity
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((PosEntryType AND (Quantity > 0)) OR          (NOT PosEntryType AND (Quantity < 0))) = False
    - Unresolved incoming values: PosEntryType, Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2976966
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PosEntryType AND (Quantity > 0)) OR          (NOT PosEntryType AND (Quantity < 0))) = True
    - ShowError := (Bin."Block Movement" IN                       [Bin."Block Movement"::Inbound,Bin."Block Movement"::All]) (source line 2976957)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = False -> IF ((PosEntryType AND (Quantity > 0)) OR          (NOT PosEntryType AND (Quantity < 0))) = True
    - ShowError := (Bin."Block Movement" IN                       [Bin."Block Movement"::Inbound,Bin."Block Movement"::All]) (source line 2976957)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = True -> IF ((PosEntryType AND (Quantity > 0)) OR          (NOT PosEntryType AND (Quantity < 0))) = False -> IF ((PosEntryType AND (Quantity < 0)) OR            (NOT PosEntryType AND (Quantity > 0))) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 2976963)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckBalanceQtyToHandle

IF condition: FINDSET
- Source: AllObjects.txt:2977101
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivLine2.GETFILTER("Action Type") = '')
- Source: AllObjects.txt:2977111
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Take - resolved; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - Incoming path 2: IF (FINDSET) = False
    - Unresolved incoming values: WhseActivLine2."Action Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine3.FINDSET
- Source: AllObjects.txt:2977115
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActivLine2.GETFILTER("Action Type") = '')
- Source: AllObjects.txt:2977123
- Table field references:
  - WhseActivLine2 -> Table 5767 (Warehouse Activity Line).Action Type [Field 7305, Option]
- Option member: Action Type::Place - unverified; allowed values: [, Take, Place]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False
    - Unresolved incoming values: WhseActivLine2."Action Type"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActivLine3.FINDSET
- Source: AllObjects.txt:2977127
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True
    - Unresolved incoming values: WhseActivLine3.FINDSET
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: QtyToPick <> QtyToPutAway
- Source: AllObjects.txt:2977135
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: QtyToPick, QtyToPutAway
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: QtyToPick, QtyToPutAway
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True
    - Unresolved incoming values: QtyToPick, QtyToPutAway
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (WhseActivLine3.GETFILTER("Serial No.") <> '') OR                    (WhseActivLine3.GETFILTER("Lot No.") <> '')
- Source: AllObjects.txt:2977136
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF (QtyToPick <> QtyToPutAway) = True
  - Incoming path 2: IF (FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF (QtyToPick <> QtyToPutAway) = True
  - Incoming path 3: IF (FINDSET) = True -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Take) OR                  (WhseActivL…) = True -> IF (WhseActivLine3.FINDSET) = False -> IF ((WhseActivLine2."Action Type" = WhseActivLine2."Action Type"::Place) OR                  (WhseActiv…) = True -> IF (WhseActivLine3.FINDSET) = True -> IF (QtyToPick <> QtyToPutAway) = True
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckBlockedBin

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2978007
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UnitOfMeasureCode)
- Source: AllObjects.txt:2978008
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: LocationCode, BinCode, ItemNo, VariantCode, UnitOfMeasureCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CheckInbound AND (BinContent."Block Movement" IN [BinContent."Block Movement"::Inbound,BinContent."Block Movement"::All])) OR              (NOT CheckInbound AND               (BinContent."Block Movement" IN [BinContent."Block Movement"::O…
- Source: AllObjects.txt:2978009
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Block Movement [Field 12, Option]
- Option member: Block Movement::Inbound - resolved; allowed values: [, Inbound, Outbound, All]
- Option member: Block Movement::All - unverified; allowed values: [, Inbound, Outbound, All]
- Option member: Block Movement::Outbound - resolved; allowed values: [, Inbound, Outbound, All]
- Option member: Block Movement::All - unverified; allowed values: [, Inbound, Outbound, All]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UnitOfMeasureCode)) = True
    - Unresolved incoming values: CheckInbound, BinContent."Block Movement"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: AllObjects.txt:2978015
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UnitOfMeasureCode)) = False
    - Unresolved incoming values: Location."Bin Mandatory"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CheckInbound AND (Bin."Block Movement" IN [Bin."Block Movement"::Inbound,Bin."Block Movement"::All])) OR                (NOT CheckInbound AND (Bin."Block Movement" IN [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]))
- Source: AllObjects.txt:2978017
- Table field references:
  - Bin -> Table 7354 (Bin).Block Movement [Field 12, Option]
- Option member: Block Movement::Inbound - resolved; allowed values: [, Inbound, Outbound, All]
- Option member: Block Movement::All - unverified; allowed values: [, Inbound, Outbound, All]
- Option member: Block Movement::Outbound - resolved; allowed values: [, Inbound, Outbound, All]
- Option member: Block Movement::All - unverified; allowed values: [, Inbound, Outbound, All]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (BinContent.GET(LocationCode,BinCode,ItemNo,VariantCode,UnitOfMeasureCode)) = False -> IF (Location."Bin Mandatory") = True
    - Unresolved incoming values: CheckInbound, Bin."Block Movement"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckDefaultBin

IF condition: BinContent.FINDFIRST
- Source: AllObjects.txt:2977082
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckInbBin

IF condition: Quantity > 0
- Source: AllObjects.txt:2977004
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity < 0
- Source: AllObjects.txt:2977007
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity > 0) = True
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (Quantity > 0) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2977012
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Quantity > 0) = True -> IF (Quantity < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 2977008)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 2: IF (Quantity > 0) = False -> IF (Quantity < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 2977008)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 3: IF (Quantity > 0) = True -> IF (Quantity < 0) = False
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Inbound,Bin."Block Movement"::All]) (source line 2977005)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckItemJnlLineFieldChange

IF condition: "Entry Type" IN            ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry Type"::Sale,"Entry Type"::Purchase]
- Source: AllObjects.txt:2976796
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Location Code" <> xItemJnlLine."Location Code") AND (xItemJnlLine."Location Code" <> '')
- Source: AllObjects.txt:2976799
- Table field references:
  - xItemJnlLine -> Table 83 (Item Journal Line).Location Code [Field 9, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN            ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry …) = True
    - Unresolved incoming values: xItemJnlLine."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Item No." <> xItemJnlLine."Item No.") AND (xItemJnlLine."Item No." <> '')) OR              ((Quantity <> xItemJnlLine.Quantity) AND (xItemJnlLine.Quantity <> 0)) OR              ("Variant Code" <> xItemJnlLine."Variant Code") OR        …
- Source: AllObjects.txt:2976804
- Table field references:
  - xItemJnlLine -> Table 83 (Item Journal Line).Item No. [Field 3, Code20]
  - xItemJnlLine -> Table 83 (Item Journal Line).Quantity [Field 13, Decimal]
  - xItemJnlLine -> Table 83 (Item Journal Line).Variant Code [Field 5402, Code10]
  - xItemJnlLine -> Table 83 (Item Journal Line).Unit of Measure Code [Field 5407, Code10]
  - xItemJnlLine -> Table 83 (Item Journal Line).Entry Type [Field 5, Option]
  - xItemJnlLine -> Table 83 (Item Journal Line).Qty. (Phys. Inventory) [Field 54, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN            ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry …) = True -> IF (("Location Code" <> xItemJnlLine."Location Code") AND (xItemJnlLine."Location Code" <> '')) = True
    - Unresolved incoming values: xItemJnlLine."Variant Code", xItemJnlLine."Unit of Measure Code", xItemJnlLine."Entry Type", xItemJnlLine."Qty. (Phys. Inventory)", Quantity, xItemJnlLine.Quantity
  - Incoming path 2: IF ("Entry Type" IN            ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry …) = True -> IF (("Location Code" <> xItemJnlLine."Location Code") AND (xItemJnlLine."Location Code" <> '')) = False
    - Unresolved incoming values: xItemJnlLine."Variant Code", xItemJnlLine."Unit of Measure Code", xItemJnlLine."Entry Type", xItemJnlLine."Qty. (Phys. Inventory)", Quantity, xItemJnlLine.Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2976817
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN            ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry …) = True -> IF (("Location Code" <> xItemJnlLine."Location Code") AND (xItemJnlLine."Location Code" <> '')) = True -> IF ((("Item No." <> xItemJnlLine."Item No.") AND (xItemJnlLine."Item No." <> '')) OR              ((Qua…) = True
    - ShowError := Location."Directed Put-away and Pick" (source line 2976814)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - Incoming path 2: IF ("Entry Type" IN            ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry …) = True -> IF (("Location Code" <> xItemJnlLine."Location Code") AND (xItemJnlLine."Location Code" <> '')) = False -> IF ((("Item No." <> xItemJnlLine."Item No.") AND (xItemJnlLine."Item No." <> '')) OR              ((Qua…) = True
    - ShowError := Location."Directed Put-away and Pick" (source line 2976814)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - Incoming path 3: IF ("Entry Type" IN            ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry …) = True -> IF (("Location Code" <> xItemJnlLine."Location Code") AND (xItemJnlLine."Location Code" <> '')) = True -> IF ((("Item No." <> xItemJnlLine."Item No.") AND (xItemJnlLine."Item No." <> '')) OR              ((Qua…) = False
    - ShowError := Location."Directed Put-away and Pick" (source line 2976801)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Phys. Inventory"
- Source: AllObjects.txt:2976818
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Entry Type" IN            ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry …) = True -> IF (("Location Code" <> xItemJnlLine."Location Code") AND (xItemJnlLine."Location Code" <> '')) = True -> IF ((("Item No." <> xItemJnlLine."Item No.") AND (xItemJnlLine."Item No." <> '')) OR              ((Qua…) = True -> IF (ShowError) = True
  - Incoming path 2: IF ("Entry Type" IN            ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry …) = True -> IF (("Location Code" <> xItemJnlLine."Location Code") AND (xItemJnlLine."Location Code" <> '')) = False -> IF ((("Item No." <> xItemJnlLine."Item No.") AND (xItemJnlLine."Item No." <> '')) OR              ((Qua…) = True -> IF (ShowError) = True
  - Incoming path 3: IF ("Entry Type" IN            ["Entry Type"::"Negative Adjmt.","Entry Type"::"Positive Adjmt.","Entry …) = True -> IF (("Location Code" <> xItemJnlLine."Location Code") AND (xItemJnlLine."Location Code" <> '')) = True -> IF ((("Item No." <> xItemJnlLine."Item No.") AND (xItemJnlLine."Item No." <> '')) OR              ((Qua…) = False -> IF (ShowError) = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckItemJnlLineLocation

IF condition: NOT Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976844
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976846
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: AllObjects.txt:2976853
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = False
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Location Code") OR               ("New Location Code" <> xItemJnlLine."New Location Code"))
- Source: AllObjects.txt:2976854
- Table field references:
  - xItemJnlLine -> Table 83 (Item Journal Line).Location Code [Field 9, Code10]
  - xItemJnlLine -> Table 83 (Item Journal Line).New Location Code [Field 50, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: xItemJnlLine."Location Code", xItemJnlLine."New Location Code"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: xItemJnlLine."Location Code", xItemJnlLine."New Location Code"
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: xItemJnlLine."Location Code", xItemJnlLine."New Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976860
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2976866
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True -> IF (NOT Location."Directed Put-away and Pick") = True
    - ShowError := Location."Directed Put-away and Pick" (source line 2976862)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - Incoming path 2: IF (NOT Location."Directed Put-away and Pick") = True -> IF (Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True -> IF (NOT Location."Directed Put-away and Pick") = True
    - ShowError := Location."Directed Put-away and Pick" (source line 2976862)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - Incoming path 3: IF (NOT Location."Directed Put-away and Pick") = False -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (("New Location Code" <> "Location Code") AND              (("Location Code" <> xItemJnlLine."Locati…) = True -> IF (NOT Location."Directed Put-away and Pick") = True
    - ShowError := Location."Directed Put-away and Pick" (source line 2976862)
      - Upstream Location."Directed Put-away and Pick" has no tracked assignment on this path
  - 6 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckItemTrackingChange

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976889
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking"
- Source: AllObjects.txt:2976891
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Warehouse Tracking [Field 15, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Warehouse Tracking [Field 45, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: ItemTrackingCode."SN Warehouse Tracking", ItemTrackingCode."Lot Warehouse Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsReclass
- Source: AllObjects.txt:2976898
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking") = True
    - Unresolved incoming values: IsReclass
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> IF (ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking") = False
    - Unresolved incoming values: IsReclass
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: IsReclass
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("New Lot No." <> "Lot No.") AND                (("Lot No." <> xTrackingSpecification."Lot No.") OR                 ("New Lot No." <> xTrackingSpecification."New Lot No.")) OR                ("New Serial No." <> "Serial No.") AND          …
- Source: AllObjects.txt:2976899
- Table field references:
  - xTrackingSpecification -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
  - xTrackingSpecification -> Table 336 (Tracking Specification).New Lot No. [Field 81, Code20]
  - xTrackingSpecification -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - xTrackingSpecification -> Table 336 (Tracking Specification).New Serial No. [Field 80, Code20]
  - xTrackingSpecification -> Table 336 (Tracking Specification).Expiration Date [Field 41, Date]
  - xTrackingSpecification -> Table 336 (Tracking Specification).New Expiration Date [Field 6505, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (IsReclass) = True
    - Unresolved incoming values: xTrackingSpecification."Expiration Date", xTrackingSpecification."New Expiration Date"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> IF (ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking") = False -> IF (IsReclass) = True
    - Unresolved incoming values: xTrackingSpecification."Expiration Date", xTrackingSpecification."New Expiration Date"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = False -> IF (IsReclass) = True
    - Unresolved incoming values: xTrackingSpecification."Expiration Date", xTrackingSpecification."New Expiration Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976910
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (IsReclass) = True -> IF (("New Lot No." <> "Lot No.") AND                (("Lot No." <> xTrackingSpecification."Lot No.") OR…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> IF (ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking") = False -> IF (IsReclass) = True -> IF (("New Lot No." <> "Lot No.") AND                (("Lot No." <> xTrackingSpecification."Lot No.") OR…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = False -> IF (IsReclass) = True -> IF (("New Lot No." <> "Lot No.") AND                (("Lot No." <> xTrackingSpecification."Lot No.") OR…) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking"
- Source: AllObjects.txt:2976912
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Warehouse Tracking [Field 15, Boolean]
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Warehouse Tracking [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking") = True -> IF (IsReclass) = True -> IF (("New Lot No." <> "Lot No.") AND                (("Lot No." <> xTrackingSpecification."Lot No.") OR…) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: ItemTrackingCode."SN Warehouse Tracking", ItemTrackingCode."Lot Warehouse Tracking"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = True -> IF (ItemTrackingCode."SN Warehouse Tracking" OR ItemTrackingCode."Lot Warehouse Tracking") = False -> IF (IsReclass) = True -> IF (("New Lot No." <> "Lot No.") AND                (("Lot No." <> xTrackingSpecification."Lot No.") OR…) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: ItemTrackingCode."SN Warehouse Tracking", ItemTrackingCode."Lot Warehouse Tracking"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = False -> IF (IsReclass) = True -> IF (("New Lot No." <> "Lot No.") AND                (("Lot No." <> xTrackingSpecification."Lot No.") OR…) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: ItemTrackingCode."SN Warehouse Tracking", ItemTrackingCode."Lot Warehouse Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckLotNo

IF condition: BinContent."Quantity (Base)" < ABS(QuantityBase)
- Source: AllObjects.txt:2977696
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Quantity (Base) [Field 50, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent."Quantity (Base)", QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckMaximum

IF condition: ExistingValue + AdditionalValue <= MaximumValue
- Source: AllObjects.txt:2976923
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ExistingValue, AdditionalValue, MaximumValue
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Capacity Policy" = Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap."
- Source: AllObjects.txt:2976925
- Table field references:
  - Location -> Table 14 (Location).Bin Capacity Policy [Field 7309, Option]
- Option member: Bin Capacity Policy::Prohibit More Than Max. Cap. - resolved; allowed values: Never Check Capacity, Allow More Than Max. Capacity, Prohibit More Than Max. Cap.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExistingValue + AdditionalValue <= MaximumValue) = True
    - Unresolved incoming values: Location."Bin Capacity Policy"
  - Incoming path 2: IF (ExistingValue + AdditionalValue <= MaximumValue) = False
    - Unresolved incoming values: Location."Bin Capacity Policy"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2976935
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ExistingValue + AdditionalValue <= MaximumValue) = True -> IF (Location."Bin Capacity Policy" = Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap.") = True
    - ShowError := TRUE (source line 2976926)
  - Incoming path 2: IF (ExistingValue + AdditionalValue <= MaximumValue) = False -> IF (Location."Bin Capacity Policy" = Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap.") = True
    - ShowError := TRUE (source line 2976926)
  - Incoming path 3: IF (ExistingValue + AdditionalValue <= MaximumValue) = True -> IF (Location."Bin Capacity Policy" = Location."Bin Capacity Policy"::"Prohibit More Than Max. Cap.") = False
    - ShowError := NOT CONFIRM(             STRSUBSTNO(               Text001,               ExistingValueFieldCaption,ExistingValue,MaximumValueTableCaption,               AdditionalValueFieldCaption,AdditionalValue,AdditionalValueTableCaption,             … (source line 2976928)
      - Upstream Text001 has no tracked assignment on this path
      - Upstream ExistingValueFieldCaption has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckOutbBin

IF condition: "Output Quantity" > 0
- Source: AllObjects.txt:2976981
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Output Quantity" < 0
- Source: AllObjects.txt:2976984
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Output Quantity" > 0) = True
  - Incoming path 2: IF ("Output Quantity" > 0) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowError
- Source: AllObjects.txt:2976989
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Output Quantity" > 0) = True -> IF ("Output Quantity" < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 2976985)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 2: IF ("Output Quantity" > 0) = False -> IF ("Output Quantity" < 0) = True
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Outbound,Bin."Block Movement"::All]) (source line 2976985)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - Incoming path 3: IF ("Output Quantity" > 0) = True -> IF ("Output Quantity" < 0) = False
    - ShowError := (Bin."Block Movement" IN                         [Bin."Block Movement"::Inbound,Bin."Block Movement"::All]) (source line 2976982)
      - Upstream Bin."Block Movement" has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckPutAwayAvailability

IF condition: ValueToPutAway <= ValueAvailable
- Source: AllObjects.txt:2977165
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ValueToPutAway, ValueAvailable
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Prohibit
- Source: AllObjects.txt:2977167
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueToPutAway <= ValueAvailable) = True
    - Unresolved incoming values: Prohibit
  - Incoming path 2: IF (ValueToPutAway <= ValueAvailable) = False
    - Unresolved incoming values: Prohibit
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(            STRSUBSTNO(              Text004,CheckFieldCaption,ValueToPutAway,ValueAvailable,              CheckTableCaption,BinCode) + STRSUBSTNO(Text002,CheckTableCaption),FALSE)
- Source: AllObjects.txt:2977173
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ValueToPutAway <= ValueAvailable) = True -> IF (Prohibit) = True
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - Incoming path 2: IF (ValueToPutAway <= ValueAvailable) = False -> IF (Prohibit) = True
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - Incoming path 3: IF (ValueToPutAway <= ValueAvailable) = True -> IF (Prohibit) = False
    - Unresolved incoming values: Text004, CheckFieldCaption, ValueToPutAway, ValueAvailable, CheckTableCaption, BinCode, Text002
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckSerialNo

IF condition: BinContent."Quantity (Base)" < ABS(QuantityBase)
- Source: AllObjects.txt:2977684
- Table field references:
  - BinContent -> Table 7302 (Bin Content).Quantity (Base) [Field 50, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent."Quantity (Base)", QuantityBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckUserIsWhseEmployee

IF condition: USERID <> ''
- Source: AllObjects.txt:2977024
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseEmployee.ISEMPTY
- Source: AllObjects.txt:2977026
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True
    - Unresolved incoming values: WhseEmployee.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CheckWhseJnlLine

IF condition: SourceJnl = SourceJnl::WhseJnl
- Source: AllObjects.txt:2976584
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceJnl
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.GET(Item."Item Tracking Code")
- Source: AllObjects.txt:2976587
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN Specific Tracking" AND              ("From Bin Code" <> Location."Adjustment Bin Code") AND              (((Location."Adjustment Bin Code" …
- Source: AllObjects.txt:2976588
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
- Source: AllObjects.txt:2976601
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
- Source: AllObjects.txt:2976615
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - Incoming path 2: IF (SourceJnl = SourceJnl::WhseJnl) = False -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - Incoming path 3: IF (SourceJnl = SourceJnl::WhseJnl) = True -> IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceJnl = SourceJnl::" "
- Source: AllObjects.txt:2976616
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
- Source: AllObjects.txt:2976617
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
- Source: AllObjects.txt:2976623
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - Incoming path 2: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - Incoming path 3: IF (ItemTrackingCode.GET(Item."Item Tracking Code")) = True -> IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Movement) OR ToTransfer
- Source: AllObjects.txt:2976630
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
- Source: AllObjects.txt:2976631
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
- Source: AllObjects.txt:2976635
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - Incoming path 2: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = True -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - Incoming path 3: IF (("Serial No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."SN…) = False -> IF (("Lot No." <> '') AND              ("From Bin Code" <> '') AND              ItemTrackingCode."Lot S…) = True -> IF ("Entry Type" IN ["Entry Type"::"Positive Adjmt.","Entry Type"::Movement]) = True -> IF (SourceJnl = SourceJnl::" ") = True -> IF (Location."Directed Put-away and Pick" AND ("To Zone Code" = '')) = True -> IF ("To Bin Code" = '') = True
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceJnl = SourceJnl::" "
- Source: AllObjects.txt:2976636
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
- Source: AllObjects.txt:2976637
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
- Source: AllObjects.txt:2976643
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Entry Type" <> "Entry Type"::Movement) OR NOT ToTransfer
- Source: AllObjects.txt:2976650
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
- Source: AllObjects.txt:2976651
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
- Source: AllObjects.txt:2976657
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976660
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl)
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976670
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
- Source: AllObjects.txt:2976674
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Reference Document" = "Reference Document"::"Posted Rcpt.") OR                      ("Reference Document" = "Reference Document"::"Posted Rtrn. Rcpt.") OR                      ("Reference Document" = "Reference Document"::"Posted T. Rece…
- Source: AllObjects.txt:2976678
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True -> IF (BinContent.GET(                      "Location Code","To Bin Code",                      "Item No."…) = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::" ",SourceJnl::ItemJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = False -> IF (("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND   …) = True -> IF (BinContent.GET(                      "Location Code","To Bin Code",                      "Item No."…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976695
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl)
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976704
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BinContent.GET(                      "Location Code","To Bin Code",                      "Item No.","Variant Code","Unit of Measure Code")
- Source: AllObjects.txt:2976707
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True -> IF (("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
  - Incoming path 2: CASE  -> CASE SourceJnl IN (SourceJnl::OutputJnl,SourceJnl::ConsumpJnl) -> IF (("From Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = False -> IF (("To Bin Code" <> '') AND                  Location."Directed Put-away and Pick") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976721
- Table field references:
  - Location -> Table 14 (Location).Adjustment Bin Code [Field 7317, Code20]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl)
    - Unresolved incoming values: Location."Adjustment Bin Code", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: AllObjects.txt:2976726
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE SourceJnl IN (SourceJnl::WhseJnl) -> IF (("From Bin Code" <> '') AND                  ("From Bin Code" <> Location."Adjustment Bin Code") AN…) = True
    - WhseSNRequired := FALSE (source line 2976725)
    - WhseLNRequired := FALSE (source line 2976725)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("To Bin Code" <> '') AND                  ("To Bin Code" <> Location."Adjustment Bin Code") AND                  Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976733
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
- Source: AllObjects.txt:2976742
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - Incoming path 2: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - Incoming path 3: CASE  -> IF ("From Bin Code" = '') = True -> CASE  -> CASE  -> CASE  -> CASE 
    - Unresolved incoming values: QtyAbsBase
  - 117 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CreateWhseJnlLine

IF condition: ToTransfer
- Source: AllObjects.txt:2976285
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"::"Assembly Output"]) AND             (Quantity > 0)) OR            (("Entry Type" IN              ["Entry Type"::Sale,"Entry Type"::"Negati…
- Source: AllObjects.txt:2976297
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True
    - Unresolved incoming values: Quantity, ToTransfer
  - Incoming path 2: IF (ToTransfer) = False
    - Unresolved incoming values: Quantity, ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: AllObjects.txt:2976305
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976309
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]
- Source: AllObjects.txt:2976310
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToTransfer
- Source: AllObjects.txt:2976315
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: ToTransfer
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = False
    - Unresolved incoming values: ToTransfer
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"::"Assembly Output"]) AND               (Quantity < 0)) OR              (("Entry Type" IN                ["Entry Type"::Sale,"Entry Type":…
- Source: AllObjects.txt:2976322
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False
    - Unresolved incoming values: Quantity, ToTransfer
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False
    - Unresolved incoming values: Quantity, ToTransfer
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" = "Entry Type"::Transfer
- Source: AllObjects.txt:2976330
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976334
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]
- Source: AllObjects.txt:2976335
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976341
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Phys. Inventory" AND (Quantity = 0) AND ("Invoiced Quantity" = 0)
- Source: AllObjects.txt:2976347
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False
    - Unresolved incoming values: Quantity
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976349
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False -> IF ("Phys. Inventory" AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = False -> IF ((("Entry Type" IN                ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Typ…) = False -> IF ("Phys. Inventory" AND (Quantity = 0) AND ("Invoiced Quantity" = 0)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976356
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 43 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')
- Source: AllObjects.txt:2976368
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF (ToTransfer) = False -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 3: IF (ToTransfer) = True -> IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." <> ''
- Source: AllObjects.txt:2976375
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - Incoming path 2: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - Incoming path 3: IF ((("Entry Type" IN              ["Entry Type"::Purchase,"Entry Type"::"Positive Adjmt.","Entry Type"…) = True -> IF ("Entry Type" = "Entry Type"::Transfer) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Entry Type" IN ["Entry Type"::"Assembly Output","Entry Type"::"Assembly Consumption"]) = True -> IF (Location."Directed Put-away and Pick") = True -> IF (("Journal Template Name" <> '') AND ("Journal Batch Name" <> '')) = False
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Job No." = ''
- Source: AllObjects.txt:2976386
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
  - Incoming path 2: CASE 
  - Incoming path 3: CASE 
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976391
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ("Job No." = '') = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: CASE  -> IF ("Job No." = '') = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: CASE  -> IF ("Job No." = '') = True -> CASE 
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 89 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CreateWhseJnlLineFromConsumJnl

IF condition: SourceLineFound
- Source: AllObjects.txt:2976494
- Assignment provenance: path_specific; symbolic only, not evaluated
    - SourceLineFound := GetProdOrderCompLine(ProdOrderCompLine,ProdOrderCompLine.Status::Released,             "Order No.","Order Line No.","Prod. Order Comp. Line No.") (source line 2976492)
      - Upstream ProdOrderCompLine has no tracked assignment on this path
      - Upstream ProdOrderCompLine.Status has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity > 0
- Source: AllObjects.txt:2976495
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SourceLineFound) = True
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory" AND Location."Require Pick" AND Location."Require Shipment"
- Source: AllObjects.txt:2976498
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
  - Location -> Table 14 (Location).Require Shipment [Field 5731, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SourceLineFound) = True -> IF (Quantity > 0) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Require Pick", Location."Require Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ProdOrderCompLine."Planning Level Code" = 0) AND                  ((ProdOrderCompLine."Flushing Method" = ProdOrderCompLine."Flushing Method"::Manual) OR                   (ProdOrderCompLine."Flushing Method" = ProdOrderCompLine."Flushing…
- Source: AllObjects.txt:2976499
- Table field references:
  - ProdOrderCompLine -> Table 5407 (Prod. Order Component).Planning Level Code [Field 36, Integer]
  - ProdOrderCompLine -> Table 5407 (Prod. Order Component).Flushing Method [Field 28, Option]
  - ProdOrderCompLine -> Table 5407 (Prod. Order Component).Routing Link Code [Field 19, Code10]
- Option member: Flushing Method::Manual - resolved; allowed values: Manual, Forward, Backward, Pick + Forward, Pick + Backward
- Option member: Flushing Method::Pick + Backward - resolved; allowed values: Manual, Forward, Backward, Pick + Forward, Pick + Backward
- Option member: Flushing Method::Pick + Forward - resolved; allowed values: Manual, Forward, Backward, Pick + Forward, Pick + Backward
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SourceLineFound) = True -> IF (Quantity > 0) = True -> IF (Location."Bin Mandatory" AND Location."Require Pick" AND Location."Require Shipment") = True
    - Unresolved incoming values: ProdOrderCompLine."Planning Level Code", ProdOrderCompLine."Flushing Method", ProdOrderCompLine."Routing Link Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderCompLine."Qty. Picked (Base)" < "Quantity (Base)"
- Source: AllObjects.txt:2976505
- Table field references:
  - ProdOrderCompLine.Qty. Picked (Base) Quantity (Base): unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SourceLineFound) = True -> IF (Quantity > 0) = True -> IF (Location."Bin Mandatory" AND Location."Require Pick" AND Location."Require Shipment") = True -> IF ((ProdOrderCompLine."Planning Level Code" = 0) AND                  ((ProdOrderCompLine."Flushing Me…) = True
    - Unresolved incoming values: ProdOrderCompLine."Qty. Picked (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976514
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SourceLineFound) = True -> IF (Quantity > 0) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Quantity > 0
- Source: AllObjects.txt:2976520
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SourceLineFound) = False
    - Unresolved incoming values: Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976523
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SourceLineFound) = False -> IF (Quantity > 0) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976531
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SourceLineFound) = False -> IF (Quantity > 0) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976536
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceLineFound) = True -> IF (Quantity > 0) = True -> IF (Location."Bin Mandatory" AND Location."Require Pick" AND Location."Require Shipment") = True -> IF ((ProdOrderCompLine."Planning Level Code" = 0) AND                  ((ProdOrderCompLine."Flushing Me…) = True -> IF (ProdOrderCompLine."Qty. Picked (Base)" < "Quantity (Base)") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (SourceLineFound) = True -> IF (Quantity > 0) = True -> IF (Location."Bin Mandatory" AND Location."Require Pick" AND Location."Require Shipment") = True -> IF ((ProdOrderCompLine."Planning Level Code" = 0) AND                  ((ProdOrderCompLine."Flushing Me…) = True -> IF (ProdOrderCompLine."Qty. Picked (Base)" < "Quantity (Base)") = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (SourceLineFound) = True -> IF (Quantity > 0) = True -> IF (Location."Bin Mandatory" AND Location."Require Pick" AND Location."Require Shipment") = True -> IF ((ProdOrderCompLine."Planning Level Code" = 0) AND                  ((ProdOrderCompLine."Flushing Me…) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976562
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceLineFound) = True -> IF (Quantity > 0) = True -> IF (Location."Bin Mandatory" AND Location."Require Pick" AND Location."Require Shipment") = True -> IF ((ProdOrderCompLine."Planning Level Code" = 0) AND                  ((ProdOrderCompLine."Flushing Me…) = True -> IF (ProdOrderCompLine."Qty. Picked (Base)" < "Quantity (Base)") = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF (SourceLineFound) = True -> IF (Quantity > 0) = True -> IF (Location."Bin Mandatory" AND Location."Require Pick" AND Location."Require Shipment") = True -> IF ((ProdOrderCompLine."Planning Level Code" = 0) AND                  ((ProdOrderCompLine."Flushing Me…) = True -> IF (ProdOrderCompLine."Qty. Picked (Base)" < "Quantity (Base)") = False -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF (SourceLineFound) = True -> IF (Quantity > 0) = True -> IF (Location."Bin Mandatory" AND Location."Require Pick" AND Location."Require Shipment") = True -> IF ((ProdOrderCompLine."Planning Level Code" = 0) AND                  ((ProdOrderCompLine."Flushing Me…) = False -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.CreateWhseJnlLineFromOutputJnl

IF condition: "Output Quantity" >= 0
- Source: AllObjects.txt:2976419
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976422
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Output Quantity" >= 0) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976429
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Output Quantity" >= 0) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Qty. per Unit of Measure" = 0
- Source: AllObjects.txt:2976434
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Output Quantity" >= 0) = True -> IF (Location."Directed Put-away and Pick") = True
  - Incoming path 2: IF ("Output Quantity" >= 0) = True -> IF (Location."Directed Put-away and Pick") = False
  - Incoming path 3: IF ("Output Quantity" >= 0) = False -> IF (Location."Directed Put-away and Pick") = True
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976436
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Output Quantity" >= 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Qty. per Unit of Measure" = 0) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Output Quantity" >= 0) = True -> IF (Location."Directed Put-away and Pick") = False -> IF ("Qty. per Unit of Measure" = 0) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF ("Output Quantity" >= 0) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Qty. per Unit of Measure" = 0) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2976463
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Output Quantity" >= 0) = True -> IF (Location."Directed Put-away and Pick") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ("Output Quantity" >= 0) = True -> IF (Location."Directed Put-away and Pick") = False -> IF ("Qty. per Unit of Measure" = 0) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 3: IF ("Output Quantity" >= 0) = False -> IF (Location."Directed Put-away and Pick") = True -> IF ("Qty. per Unit of Measure" = 0) = True -> IF (Location."Directed Put-away and Pick") = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.FindBin

IF condition: ZoneCode <> ''
- Source: AllObjects.txt:2977751
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ZoneCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.FindBinContent

IF condition: ZoneCode <> ''
- Source: AllObjects.txt:2977769
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ZoneCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetATOSalesLine

IF condition: SourceType <> DATABASE::"Sales Line"
- Source: AllObjects.txt:2977930
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceType, DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.GET(SourceSubtype,SourceID,SourceRefNo)
- Source: AllObjects.txt:2977932
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SourceType <> DATABASE::"Sales Line") = True
    - Unresolved incoming values: SourceSubtype, SourceID, SourceRefNo
  - Incoming path 2: IF (SourceType <> DATABASE::"Sales Line") = False
    - Unresolved incoming values: SourceSubtype, SourceID, SourceRefNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetBin

IF condition: (Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)
- Source: AllObjects.txt:2977262
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Directed Put-away and Pick"
- Source: AllObjects.txt:2977268
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = True
    - Unresolved incoming values: Location."Directed Put-away and Pick"
  - Incoming path 2: IF ((Bin."Location Code" <> LocationCode) OR          (Bin.Code <> BinCode)) = False
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetCaption

CASE condition: Selection
- Source: AllObjects.txt:2977815
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DestType
- Source: AllObjects.txt:2977817
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DestType
- Source: AllObjects.txt:2977834
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceDoc IN [                            SourceDoc::"Purchase Order",                            SourceDoc::"Purchase Return Order"]
- Source: AllObjects.txt:2977851
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Selection IN (2)
    - Unresolved incoming values: SourceDoc
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceDoc
- Source: AllObjects.txt:2977859
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetDefaultBin

IF condition: BinContent.FINDFIRST
- Source: AllObjects.txt:2977066
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinContent.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetDefaultLocation

IF condition: USERID <> ''
- Source: AllObjects.txt:2977047
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: USERID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT WhseEmployee.FINDFIRST
- Source: AllObjects.txt:2977051
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (USERID <> '') = True
    - Unresolved incoming values: WhseEmployee.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetDestinationName

CASE condition: DestType
- Source: AllObjects.txt:2977879
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Customer.GET(DestNo)
- Source: AllObjects.txt:2977881
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DestType IN (DestType::Customer)
    - Unresolved incoming values: DestNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Vendor.GET(DestNo)
- Source: AllObjects.txt:2977884
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DestType IN (DestType::Vendor)
    - Unresolved incoming values: DestNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.GET(DestNo)
- Source: AllObjects.txt:2977887
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DestType IN (DestType::Location)
    - Unresolved incoming values: DestNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(DestNo)
- Source: AllObjects.txt:2977890
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DestType IN (DestType::Item)
    - Unresolved incoming values: DestNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Family.GET(DestNo)
- Source: AllObjects.txt:2977893
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DestType IN (DestType::Family)
    - Unresolved incoming values: DestNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(SalesHeader."Document Type"::Order,DestNo)
- Source: AllObjects.txt:2977896
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE DestType IN (DestType::"Sales Order")
    - Unresolved incoming values: SalesHeader."Document Type", DestNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetErrorLog

IF condition: TempErrorLog.FIND('-')
- Source: AllObjects.txt:2977220
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetItem

IF condition: ItemNo = Item."No."
- Source: AllObjects.txt:2977289
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo, Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: AllObjects.txt:2977293
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemNo = Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
  - Incoming path 2: IF (ItemNo = Item."No.") = False
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetItemUnitOfMeasure

IF condition: (ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)
- Source: AllObjects.txt:2977274
- Table field references:
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Item No. [Field 1, Code20]
  - ItemUnitOfMeasure -> Table 5404 (Item Unit of Measure).Code [Field 2, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemUnitOfMeasure."Item No.", ItemNo, ItemUnitOfMeasure.Code, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemUnitOfMeasure.GET(ItemNo,UOMCode)
- Source: AllObjects.txt:2977277
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((ItemUnitOfMeasure."Item No." <> ItemNo) OR          (ItemUnitOfMeasure.Code <> UOMCode)) = True
    - Unresolved incoming values: ItemNo, UOMCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetLastOperationFromBinCode

IF condition: FINDLAST
- Source: AllObjects.txt:2978043
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetLocation

IF condition: LocationCode = ''
- Source: AllObjects.txt:2977253
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location.Code <> LocationCode
- Source: AllObjects.txt:2977256
- Table field references:
  - Location -> Table 14 (Location).Code [Field 1, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LocationCode = '') = False
    - Unresolved incoming values: Location.Code, LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetMachineCenterBinCode

IF condition: MachineCenter.GET(MachineCenterNo)
- Source: AllObjects.txt:2978089
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: MachineCenterNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MachineCenter."Location Code" = LocationCode) AND            (MachineCenter."From-Production Bin Code" <> '')
- Source: AllObjects.txt:2978090
- Table field references:
  - MachineCenter -> Table 99000758 (Machine Center).Location Code [Field 7300, Code10]
  - MachineCenter -> Table 99000758 (Machine Center).From-Production Bin Code [Field 7303, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (MachineCenter.GET(MachineCenterNo)) = True
    - Unresolved incoming values: MachineCenter."Location Code", LocationCode, MachineCenter."From-Production Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetPlanningRtngLastOperationFromBinCode

IF condition: FINDLAST
- Source: AllObjects.txt:2978070
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetProdCenterBinCode

CASE condition: Type
- Source: AllObjects.txt:2978077
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetProdOrderCompLine

IF condition: (ProdOrderNo = '') OR          (ProdOrderLineNo = 0) OR          (ProdOrdCompLineNo = 0)
- Source: AllObjects.txt:2977301
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ProdOrderNo, ProdOrderLineNo, ProdOrdCompLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ProdOrderCompLine.Status <> Status) OR          (ProdOrderCompLine."Prod. Order No." <> ProdOrderNo) OR          (ProdOrderCompLine."Prod. Order Line No." <> ProdOrderLineNo) OR          (ProdOrderCompLine."Line No." <> ProdOrdCompLineNo)
- Source: AllObjects.txt:2977306
- Table field references:
  - ProdOrderCompLine -> Table 5407 (Prod. Order Component).Status [Field 1, Option]
  - ProdOrderCompLine -> Table 5407 (Prod. Order Component).Prod. Order No. [Field 2, Code20]
  - ProdOrderCompLine -> Table 5407 (Prod. Order Component).Prod. Order Line No. [Field 3, Integer]
  - ProdOrderCompLine -> Table 5407 (Prod. Order Component).Line No. [Field 4, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ProdOrderNo = '') OR          (ProdOrderLineNo = 0) OR          (ProdOrdCompLineNo = 0)) = True
    - Unresolved incoming values: ProdOrderCompLine.Status, Status, ProdOrderCompLine."Prod. Order No.", ProdOrderNo, ProdOrderCompLine."Prod. Order Line No.", ProdOrderLineNo, ProdOrderCompLine."Line No.", ProdOrdCompLineNo
  - Incoming path 2: IF ((ProdOrderNo = '') OR          (ProdOrderLineNo = 0) OR          (ProdOrdCompLineNo = 0)) = False
    - Unresolved incoming values: ProdOrderCompLine.Status, Status, ProdOrderCompLine."Prod. Order No.", ProdOrderNo, ProdOrderCompLine."Prod. Order Line No.", ProdOrderLineNo, ProdOrderCompLine."Line No.", ProdOrdCompLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderCompLine.GET(Status,ProdOrderNo,ProdOrderLineNo,ProdOrdCompLineNo)
- Source: AllObjects.txt:2977311
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((ProdOrderNo = '') OR          (ProdOrderLineNo = 0) OR          (ProdOrdCompLineNo = 0)) = True -> IF ((ProdOrderCompLine.Status <> Status) OR          (ProdOrderCompLine."Prod. Order No." <> ProdOrderN…) = True
    - Unresolved incoming values: Status, ProdOrderNo, ProdOrderLineNo, ProdOrdCompLineNo
  - Incoming path 2: IF ((ProdOrderNo = '') OR          (ProdOrderLineNo = 0) OR          (ProdOrdCompLineNo = 0)) = False -> IF ((ProdOrderCompLine.Status <> Status) OR          (ProdOrderCompLine."Prod. Order No." <> ProdOrderN…) = True
    - Unresolved incoming values: Status, ProdOrderNo, ProdOrderLineNo, ProdOrdCompLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetProdRtngLastOperationFromBinCode

IF condition: FINDLAST
- Source: AllObjects.txt:2978057
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetWhseJnlLineBinCode

IF condition: BinCode = ''
- Source: AllObjects.txt:2978028
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SourceCode = SourceCodeSetup."Service Management"
- Source: AllObjects.txt:2978031
- Table field references:
  - SourceCodeSetup -> Table 242 (Source Code Setup).Service Management [Field 5900, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BinCode = '') = True
    - Unresolved incoming values: SourceCode, SourceCodeSetup."Service Management"
  - Incoming path 2: IF (BinCode = '') = False
    - Unresolved incoming values: SourceCode, SourceCodeSetup."Service Management"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.GetWorkCenterBinCode

IF condition: WorkCenter.GET(WorkCenterNo)
- Source: AllObjects.txt:2978103
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WorkCenterNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WorkCenter."Location Code" = LocationCode
- Source: AllObjects.txt:2978104
- Table field references:
  - WorkCenter -> Table 99000754 (Work Center).Location Code [Field 7300, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (WorkCenter.GET(WorkCenterNo)) = True
    - Unresolved incoming values: WorkCenter."Location Code", LocationCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.HandleError

IF condition: LogErrors
- Source: AllObjects.txt:2977192
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LogErrors
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Position = 0
- Source: AllObjects.txt:2977194
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LogErrors) = True
    - Position := STRPOS(ErrorText,'\') (source line 2977193)
      - Upstream ErrorText has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.SetFiltersOnATOInvtPick

IF condition: "Serial No." <> ''
- Source: AllObjects.txt:2977945
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Lot No." <> ''
- Source: AllObjects.txt:2977947
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Serial No." <> '') = True
  - Incoming path 2: IF ("Serial No." <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.SetTransferLine

IF condition: PostingType = PostingType::Shipment
- Source: AllObjects.txt:2977649
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PostingType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.ShowPostedSourceDoc

CASE condition: PostedSourceDoc
- Source: AllObjects.txt:2977476
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.ShowSourceDoc

CASE condition: SourceType
- Source: AllObjects.txt:2977525
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(SourceSubType,SourceNo)
- Source: AllObjects.txt:2977529
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Sales Line")
    - Unresolved incoming values: SourceSubType, SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader.GET(SourceSubType,SourceNo)
- Source: AllObjects.txt:2977537
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: SourceSubType, SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransHeader.GET(SourceNo)
- Source: AllObjects.txt:2977544
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.ShowSourceDocCard

CASE condition: SourceType
- Source: AllObjects.txt:2977565
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader.GET(SourceSubType,SourceNo)
- Source: AllObjects.txt:2977569
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Sales Line")
    - Unresolved incoming values: SourceSubType, SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: AllObjects.txt:2977570
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Sales Line") -> IF (SalesHeader.GET(SourceSubType,SourceNo)) = True
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Document Type" = SalesHeader."Document Type"::Order
- Source: AllObjects.txt:2977574
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Sales Line") -> IF (SalesHeader.GET(SourceSubType,SourceNo)) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = True
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 2: CASE SourceType IN (DATABASE::"Sales Line") -> IF (SalesHeader.GET(SourceSubType,SourceNo)) = True -> IF (SalesHeader."Document Type" = SalesHeader."Document Type"::Order) = False
    - Unresolved incoming values: SalesHeader."Document Type"
  - Incoming path 3: CASE SourceType IN (DATABASE::"Sales Line") -> IF (SalesHeader.GET(SourceSubType,SourceNo)) = False
    - Unresolved incoming values: SalesHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader.GET(SourceSubType,SourceNo)
- Source: AllObjects.txt:2977585
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: SourceSubType, SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" = PurchHeader."Document Type"::Order
- Source: AllObjects.txt:2977586
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Purchase Line") -> IF (PurchHeader.GET(SourceSubType,SourceNo)) = True
    - Unresolved incoming values: PurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Document Type" = PurchHeader."Document Type"::Order
- Source: AllObjects.txt:2977590
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Purchase Line") -> IF (PurchHeader.GET(SourceSubType,SourceNo)) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = True
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 2: CASE SourceType IN (DATABASE::"Purchase Line") -> IF (PurchHeader.GET(SourceSubType,SourceNo)) = True -> IF (PurchHeader."Document Type" = PurchHeader."Document Type"::Order) = False
    - Unresolved incoming values: PurchHeader."Document Type"
  - Incoming path 3: CASE SourceType IN (DATABASE::"Purchase Line") -> IF (PurchHeader.GET(SourceSubType,SourceNo)) = False
    - Unresolved incoming values: PurchHeader."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransHeader.GET(SourceNo)
- Source: AllObjects.txt:2977600
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrder.GET(SourceSubType,SourceNo)
- Source: AllObjects.txt:2977607
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Prod. Order Line", DATABASE::"Prod. Order Component")
    - Unresolved incoming values: SourceSubType, SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AssemblyHeader.GET(SourceSubType,SourceNo)
- Source: AllObjects.txt:2977615
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Assembly Line")
    - Unresolved incoming values: SourceSubType, SourceNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.ShowSourceDocLine

CASE condition: SourceType
- Source: AllObjects.txt:2977413
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubType
- Source: AllObjects.txt:2977443
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.ShowWhseDocLine

CASE condition: WhseDocType
- Source: AllObjects.txt:2977335
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50005.TransferWhseItemTrkg

IF condition: NOT (WhseSNRequired OR WhseLNRequired)
- Source: AllObjects.txt:2977629
- Assignment provenance: path_specific; symbolic only, not evaluated
    - WhseSNRequired := FALSE (source line 2977627)
    - WhseLNRequired := FALSE (source line 2977627)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseSNRequired
- Source: AllObjects.txt:2977631
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True
    - WhseSNRequired := FALSE (source line 2977627)
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False
    - WhseSNRequired := FALSE (source line 2977627)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseLNRequired
- Source: AllObjects.txt:2977635
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseSNRequired) = True
    - WhseLNRequired := FALSE (source line 2977627)
  - Incoming path 2: IF (NOT (WhseSNRequired OR WhseLNRequired)) = False -> IF (WhseSNRequired) = True
    - WhseLNRequired := FALSE (source line 2977627)
  - Incoming path 3: IF (NOT (WhseSNRequired OR WhseLNRequired)) = True -> IF (WhseSNRequired) = False
    - WhseLNRequired := FALSE (source line 2977627)
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5775.GetSourceDocument

CASE condition: SourceType
- Source: AllObjects.txt:2890378
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890380
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890391
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890410
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SourceSubtype
- Source: AllObjects.txt:2890417
- Assignment provenance: no tracked prior explicit assignment found.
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

### Table 7302.CheckIncreaseBinContent

IF condition: "Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]
- Source: AllObjects.txt:191348
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT StockProposal
- Source: AllObjects.txt:191349
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True
    - Unresolved incoming values: StockProposal
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Bin Code" = Location."Adjustment Bin Code"
- Source: AllObjects.txt:191353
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
- Source: AllObjects.txt:191356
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
- Source: AllObjects.txt:191359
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
- Source: AllObjects.txt:191360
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
- Source: AllObjects.txt:191364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = True -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - Incoming path 2: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = True -> IF (NOT StockProposal) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - Incoming path 3: IF ("Block Movement" IN ["Block Movement"::Inbound,"Block Movement"::All]) = False -> IF ("Bin Code" = Location."Adjustment Bin Code") = True -> IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)
- Source: AllObjects.txt:191372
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
- Source: AllObjects.txt:191374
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
- Source: AllObjects.txt:191379
- Table field references:
  - Bin -> Table 7354 (Bin).Maximum Cubage [Field 22, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 191375)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 191375
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - Incoming path 2: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 191375)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 191375
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - Incoming path 3: IF (NOT CheckWhseClass(IgnoreError)) = True -> IF (QtyBase <> 0) = True -> IF (Location."Bin Capacity Policy" IN            [Location."Bin Capacity Policy"::"Allow More Than Max.…) = True -> IF ("Max. Qty." <> 0) = False -> IF ((Bin."Maximum Cubage" <> 0) OR (Bin."Maximum Weight" <> 0)) = True -> IF (NOT CalledbyPosting) = True
    - AvailableCubage := AvailableCubage + DeductCubage (source line 191375)
      - Depends on AvailableCubage assigned AvailableCubage + DeductCubage at line 191375
      - Upstream DeductCubage has no tracked assignment on this path
    - Unresolved incoming values: Bin."Maximum Cubage", PutawayCubage
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Maximum Weight" <> 0) AND (PutawayWeight > AvailableWeight)
- Source: AllObjects.txt:191385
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

### Table 99000754.GetBinCode

IF condition: NOT UseFlushingMethod
- Source: AllObjects.txt:229113
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseFlushingMethod
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FlushingMethod
- Source: AllObjects.txt:229116
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 99000758.GetBinCode

IF condition: NOT UseFlushingMethod
- Source: AllObjects.txt:229965
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseFlushingMethod
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FlushingMethod
- Source: AllObjects.txt:229968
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

### Table 7302.CheckWhseClass

IF condition: ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")
- Source: AllObjects.txt:191400
- Table field references:
  - Item -> Table 27 (Item).Item Category Code [Field 5702, Code10]
  - Item -> Table 27 (Item).Product Group Code [Field 5704, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Category Code", Item."Product Group Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IgnoreError
- Source: AllObjects.txt:191401
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = True
    - Unresolved incoming values: IgnoreError
  - Incoming path 2: IF (ProductGroup.GET(Item."Item Category Code",Item."Product Group Code")) = False
    - Unresolved incoming values: IgnoreError
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 7302.GetBin

IF condition: (LocationCode = '') OR (BinCode = '')
- Source: AllObjects.txt:191432
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LocationCode, BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Bin."Location Code" <> LocationCode) OR            (Bin.Code <> BinCode)
- Source: AllObjects.txt:191435
- Table field references:
  - Bin -> Table 7354 (Bin).Location Code [Field 1, Code10]
  - Bin -> Table 7354 (Bin).Code [Field 2, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((LocationCode = '') OR (BinCode = '')) = False
    - Unresolved incoming values: Bin."Location Code", LocationCode, Bin.Code, BinCode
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
| Table 110 — Sales Shipment Header | READ | 2 | 1 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 2 | 1 |
| Table 14 — Location | READ | 11 | 1 |
| Table 18 — Customer | READ | 2 | 1 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 23 — Vendor | READ | 2 | 1 |
| Table 242 — Source Code Setup | READ | 2 | 1 |
| Table 27 — Item | READ | 23 | 1 |
| Table 32 — Item Ledger Entry | READ | 55 | 0 |
| Table 336 — Tracking Specification | READ | 35 | 0 |
| Table 337 — Reservation Entry | READ | 160 | 1 |
| Table 339 — Item Application Entry | READ | 4 | 0 |
| Table 36 — Sales Header | READ | 11 | 1 |
| Table 37 — Sales Line | READ | 16 | 1 |
| Table 38 — Purchase Header | READ | 8 | 1 |
| Table 39 — Purchase Line | READ | 12 | 1 |
| Table 5401 — Item Variant | READ | 1 | 0 |
| Table 5404 — Item Unit of Measure | READ | 3 | 1 |
| Table 5405 — Production Order | READ | 4 | 1 |
| Table 5406 — Prod. Order Line | READ | 7 | 1 |
| Table 5407 — Prod. Order Component | READ | 11 | 1 |
| Table 5409 — Prod. Order Routing Line | READ | 15 | 0 |
| Table 5410 — Prod. Order Capacity Need | READ | 11 | 0 |
| Table 5723 — Product Group | READ | 2 | 0 |
| Table 5740 — Transfer Header | READ | 4 | 1 |
| Table 5741 — Transfer Line | READ | 7 | 1 |
| Table 5744 — Transfer Shipment Header | READ | 2 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 2 | 1 |
| Table 5767 — Warehouse Activity Line | READ | 67 | 1 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | READ | 7 | 0 |
| Table 5841 — Standard Cost Worksheet | READ | 6 | 0 |
| Table 5902 — Service Line | READ | 6 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 6502 — Item Tracking Code | READ | 8 | 1 |
| Table 6504 — Serial No. Information | READ | 10 | 0 |
| Table 6505 — Lot No. Information | READ | 10 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 65 | 0 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6650 — Return Shipment Header | READ | 2 | 1 |
| Table 6660 — Return Receipt Header | READ | 2 | 1 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 18 | 1 |
| Table 7302 — Bin Content | READ | 112 | 1 |
| Table 7309 — Warehouse Journal Template | READ | 2 | 1 |
| Table 7311 — Warehouse Journal Line | READ | 18 | 0 |
| Table 7312 — Warehouse Entry | READ | 22 | 1 |
| Table 7317 — Warehouse Receipt Line | READ | 12 | 1 |
| Table 7319 — Posted Whse. Receipt Line | READ | 7 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 24 | 1 |
| Table 7323 — Posted Whse. Shipment Line | READ | 6 | 1 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | READ | 4 | 1 |
| Table 7334 — Whse. Internal Pick Line | READ | 8 | 1 |
| Table 7354 — Bin | READ | 23 | 1 |
| Table 83 — Item Journal Line | READ | 4 | 0 |
| Table 900 — Assembly Header | READ | 4 | 1 |
| Table 901 — Assembly Line | READ | 13 | 1 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 98 — General Ledger Setup | READ | 2 | 0 |
| Table 99000754 — Work Center | READ | 3 | 1 |
| Table 99000757 — Calendar Entry | READ | 23 | 0 |
| Table 99000758 — Machine Center | READ | 6 | 1 |
| Table 99000760 — Calendar Absence Entry | READ | 16 | 0 |
| Table 99000764 — Routing Line | READ | 7 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 4 | 0 |
| Table 99000770 — Manufacturing Comment Line | READ | 4 | 0 |
| Table 99000773 — Family | READ | 2 | 1 |
| Table 99000830 — Planning Routing Line | READ | 7 | 0 |
| Table 110 — Sales Shipment Header | REF | 1 | 0 |
| Table 111 — Sales Shipment Line | REF | 4 | 0 |
| Table 112 — Sales Invoice Header | REF | 1 | 0 |
| Table 113 — Sales Invoice Line | REF | 2 | 0 |
| Table 121 — Purch. Rcpt. Line | REF | 2 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 14 — Location | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 4 | 1 |
| Table 27 — Item | REF | 1 | 0 |
| Table 32 — Item Ledger Entry | REF | 1 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 23 | 1 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 14 | 1 |
| Table 5401 — Item Variant | REF | 1 | 0 |
| Table 5406 — Prod. Order Line | REF | 10 | 1 |
| Table 5407 — Prod. Order Component | REF | 29 | 1 |
| Table 5741 — Transfer Line | REF | 19 | 1 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 1 | 0 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 6 | 0 |
| Table 5990 — Service Shipment Header | REF | 1 | 0 |
| Table 5991 — Service Shipment Line | REF | 3 | 0 |
| Table 5992 — Service Invoice Header | REF | 1 | 0 |
| Table 5993 — Service Invoice Line | REF | 2 | 0 |
| Table 6651 — Return Shipment Line | REF | 2 | 0 |
| Table 6661 — Return Receipt Line | REF | 1 | 0 |
| Table 7311 — Warehouse Journal Line | REF | 2 | 0 |
| Table 7319 — Posted Whse. Receipt Line | REF | 8 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 6 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 3 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 2 | 0 |
| Table 7345 — Registered Invt. Movement Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 11 | 1 |
| Table 900 — Assembly Header | REF | 5 | 0 |
| Table 901 — Assembly Line | REF | 14 | 1 |
| Table 911 — Posted Assembly Line | REF | 2 | 0 |
| Table 99000754 — Work Center | REF | 7 | 0 |
| Table 99000758 — Machine Center | REF | 3 | 0 |
| Table 99000829 — Planning Component | REF | 1 | 0 |
| Table 14 — Location | RELATION | 26 | 0 |
| Table 225 — Post Code | RELATION | 8 | 0 |
| Table 23 — Vendor | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 2 | 0 |
| Table 27 — Item | RELATION | 13 | 0 |
| Table 308 — No. Series | RELATION | 2 | 0 |
| Table 348 — Dimension | RELATION | 3 | 1 |
| Table 349 — Dimension Value | RELATION | 3 | 1 |
| Table 5401 — Item Variant | RELATION | 1 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 0 |
| Table 5700 — Stockkeeping Unit | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 1 |
| Table 5723 — Product Group | RELATION | 1 | 1 |
| Table 7300 — Zone | RELATION | 6 | 0 |
| Table 7303 — Bin Type | RELATION | 2 | 0 |
| Table 7304 — Warehouse Class | RELATION | 2 | 0 |
| Table 7305 — Special Equipment | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 10 | 0 |
| Table 99000750 — Work Shift | RELATION | 2 | 0 |
| Table 99000751 — Shop Calendar | RELATION | 1 | 0 |
| Table 99000754 — Work Center | RELATION | 2 | 0 |
| Table 99000756 — Work Center Group | RELATION | 1 | 0 |
| Table 99000761 — Stop | RELATION | 1 | 0 |
| Table 99000762 — Scrap | RELATION | 1 | 0 |
| Table 99000780 — Capacity Unit of Measure | RELATION | 6 | 0 |
| Table 110 — Sales Shipment Header | VAR | 2 | 1 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 2 | 1 |
| Table 14 — Location | VAR | 18 | 1 |
| Table 156 — Resource | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 4 | 1 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 2 | 0 |
| Table 23 — Vendor | VAR | 4 | 1 |
| Table 242 — Source Code Setup | VAR | 2 | 1 |
| Table 27 — Item | VAR | 21 | 1 |
| Table 32 — Item Ledger Entry | VAR | 18 | 0 |
| Table 336 — Tracking Specification | VAR | 22 | 1 |
| Table 337 — Reservation Entry | VAR | 39 | 1 |
| Table 339 — Item Application Entry | VAR | 1 | 0 |
| Table 36 — Sales Header | VAR | 9 | 1 |
| Table 37 — Sales Line | VAR | 22 | 1 |
| Table 377 — Object Translation | VAR | 2 | 0 |
| Table 38 — Purchase Header | VAR | 6 | 1 |
| Table 39 — Purchase Line | VAR | 7 | 1 |
| Table 5401 — Item Variant | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 3 | 1 |
| Table 5405 — Production Order | VAR | 2 | 1 |
| Table 5406 — Prod. Order Line | VAR | 3 | 1 |
| Table 5407 — Prod. Order Component | VAR | 7 | 1 |
| Table 5409 — Prod. Order Routing Line | VAR | 7 | 1 |
| Table 5410 — Prod. Order Capacity Need | VAR | 2 | 0 |
| Table 5723 — Product Group | VAR | 2 | 0 |
| Table 5740 — Transfer Header | VAR | 4 | 1 |
| Table 5741 — Transfer Line | VAR | 7 | 1 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 1 |
| Table 5766 — Warehouse Activity Header | VAR | 2 | 1 |
| Table 5767 — Warehouse Activity Line | VAR | 22 | 1 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5832 — Capacity Ledger Entry | VAR | 2 | 0 |
| Table 5841 — Standard Cost Worksheet | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 4 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 8 | 1 |
| Table 6504 — Serial No. Information | VAR | 4 | 0 |
| Table 6505 — Lot No. Information | VAR | 4 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 7 | 0 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6650 — Return Shipment Header | VAR | 2 | 1 |
| Table 6660 — Return Receipt Header | VAR | 2 | 1 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 9 | 1 |
| Table 7302 — Bin Content | VAR | 21 | 1 |
| Table 7309 — Warehouse Journal Template | VAR | 2 | 1 |
| Table 7311 — Warehouse Journal Line | VAR | 20 | 1 |
| Table 7312 — Warehouse Entry | VAR | 8 | 1 |
| Table 7317 — Warehouse Receipt Line | VAR | 4 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 7 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 12 | 1 |
| Table 7323 — Posted Whse. Shipment Line | VAR | 2 | 1 |
| Table 7326 — Whse. Worksheet Line | VAR | 9 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | VAR | 2 | 1 |
| Table 7334 — Whse. Internal Pick Line | VAR | 3 | 1 |
| Table 7354 — Bin | VAR | 7 | 1 |
| Table 83 — Item Journal Line | VAR | 24 | 1 |
| Table 900 — Assembly Header | VAR | 3 | 1 |
| Table 901 — Assembly Line | VAR | 5 | 1 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 1 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 0 |
| Table 99000754 — Work Center | VAR | 6 | 1 |
| Table 99000757 — Calendar Entry | VAR | 2 | 0 |
| Table 99000758 — Machine Center | VAR | 6 | 1 |
| Table 99000760 — Calendar Absence Entry | VAR | 2 | 0 |
| Table 99000764 — Routing Line | VAR | 4 | 1 |
| Table 99000765 — Manufacturing Setup | VAR | 2 | 0 |
| Table 99000770 — Manufacturing Comment Line | VAR | 2 | 0 |
| Table 99000773 — Family | VAR | 4 | 1 |
| Table 99000830 — Planning Routing Line | VAR | 4 | 1 |
| Table 336 — Tracking Specification | WRITE | 2 | 0 |
| Table 337 — Reservation Entry | WRITE | 14 | 1 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | WRITE | 2 | 0 |
| Table 5410 — Prod. Order Capacity Need | WRITE | 2 | 0 |
| Table 5767 — Warehouse Activity Line | WRITE | 1 | 0 |
| Table 6504 — Serial No. Information | WRITE | 2 | 0 |
| Table 6505 — Lot No. Information | WRITE | 2 | 0 |
| Table 6506 — Item Tracking Comment | WRITE | 2 | 0 |
| Table 6507 — Item Entry Relation | WRITE | 1 | 0 |
| Table 6508 — Value Entry Relation | WRITE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 11 | 0 |
| Table 7302 — Bin Content | WRITE | 8 | 0 |
| Table 99000757 — Calendar Entry | WRITE | 5 | 0 |
| Table 99000758 — Machine Center | WRITE | 1 | 0 |
| Table 99000760 — Calendar Absence Entry | WRITE | 4 | 0 |
| Table 99000764 — Routing Line | WRITE | 2 | 0 |
| Table 99000770 — Manufacturing Comment Line | WRITE | 2 | 0 |
| Table 99000830 — Planning Routing Line | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 50005.CheckWhseJnlLine | CUSTOM | Codeunit 6500.CheckWhseItemTrkgSetup | MODIFIED_STANDARD |
| Codeunit 50005.CheckWhseJnlLine | CUSTOM | Table 7302.CheckDecreaseBinContent | MODIFIED_STANDARD |
| Codeunit 50005.CheckWhseJnlLine | CUSTOM | Table 7302.CheckIncreaseBinContent | MODIFIED_STANDARD |
| Codeunit 50005.CheckWhseJnlLine | CUSTOM | Table 7354.CheckIncreaseBin | MODIFIED_STANDARD |
| Codeunit 50005.CheckWhseJnlLine | CUSTOM | Table 7354.CheckWhseClass | MODIFIED_STANDARD |
| Codeunit 50005.CreateWhseJnlLine | CUSTOM | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 50005.CreateWhseJnlLineFromConsumJnl | CUSTOM | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 50005.CreateWhseJnlLineFromOutputJnl | CUSTOM | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 50005.GetMachineCenterBinCode | CUSTOM | Table 99000758.GetBinCode | STANDARD_UNCHANGED |
| Codeunit 50005.GetWorkCenterBinCode | CUSTOM | Table 99000754.GetBinCode | STANDARD_UNCHANGED |
| Codeunit 50005.SetTransferLine | CUSTOM | Codeunit 5775.GetSourceDocument | STANDARD_UNCHANGED |
| Codeunit 50005.TransferWhseItemTrkg | CUSTOM | Codeunit 6500.CheckWhseItemTrkgSetup | MODIFIED_STANDARD |
| Table 7302.CheckDecreaseBinContent | MODIFIED_STANDARD | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |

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

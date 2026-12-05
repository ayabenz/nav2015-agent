# NAV Business Process: Codeunit 5706

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5706`
- Maximum call depth: `2`
- Procedures discovered: `9`
- CALL edges: `9`
- Procedures with condition analysis: `9`
- Table metadata loaded: `14`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 9 |
| Call edges | 9 |
| Tables referenced | 31 |
| Unresolved call targets | 4 |
| Table usage READ | 253 |
| Table usage REF | 86 |
| Table usage SOURCE | 2 |
| Table usage VAR | 155 |
| Table usage WRITE | 15 |
| Source effect error | 3 |
| Source effect exit | 1 |
| Source effect record_filter | 70 |
| Source effect record_lookup | 7 |
| Source effect record_validation | 5 |
| Source effect record_write | 22 |

## 3. Procedure call paths

### Codeunit 5706.AddLotNo

- Depth: 0
- Call path: Codeunit 5706.AddLotNo
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 27 | READ | 1 |
| Table 32 | READ | 8 |
| Table 337 | READ | 1 |
| Table 5741 | READ | 3 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:251` — `TrnfLineRec.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:252` — `TrnfLineRec.SETRANGE(TrnfLineRec."Document No.",TransHeader."No.");`
- **record_lookup** — IF (TrnfLineRec.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:254-260` — `REPEAT
        IF LocationRec.GET(TrnfLineRec."Transfer-from Code") AND (LocationRec."Directed Put-away and Pick" = FALSE) AND (TrnfLineRec."Qty. to Ship" > 0) THEN
          IF ItemRec.GET(TrnfLineRec."Item No.") AND (ItemRec."Item Tracking Code" <> '')THEN
          BEGIN
            CASE TransHeader."Transfer Type" OF
              TransHeader."Transfer Type"::Loan, TransHeader."Transfer Type"::Transfer :
                TrnfLineReserve.CallItemTrackingHSL(TrnfLineRec,0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:262-264` — `TransHeader."Transfer Type"::"Return Loan" :
              BEGIN
                ReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:271` — `ReservEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:275` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:276` — `ItemLedgEntry.SETRANGE(ItemLedgEntry."Entry Type", ItemLedgEntry."Entry Type"::Transfer);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:277` — `ItemLedgEntry.SETRANGE(ItemLedgEntry.Positive,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:278` — `ItemLedgEntry.SETRANGE(ItemLedgEntry."Item No.", TrnfLineRec."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:279` — `ItemLedgEntry.SETRANGE(ItemLedgEntry."Location Code", TrnfLineRec."Transfer-from Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:280` — `ItemLedgEntry.SETRANGE(ItemLedgEntry."Document No.",TrnfLineRec."Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:281` — `ItemLedgEntry.SETRANGE(ItemLedgEntry."Document Line No.",TrnfLineRec."Source Line No.");`
- **record_validation** — IF ((tempQty[2] > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:304` — `ReservEntry.VALIDATE("Quantity (Base)", -tempQty[3]);`
- **record_write** — IF ((tempQty[2] > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:326` — `ReservEntry.INSERT;`
- **record_validation** — IF ((tempQty[2] > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:336` — `ReservEntry.VALIDATE("Quantity (Base)", tempQty[3]);`
- **record_write** — IF ((tempQty[2] > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:358` — `ReservEntry.INSERT;`

---

### Codeunit 5706.Code

- Depth: 0
- Call path: Codeunit 5706.Code
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 32

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 3 |
| Table 27 | READ | 4 |
| Table 337 | READ | 7 |
| Table 5741 | READ | 18 |
| Table 5744 | READ | 3 |
| Table 83 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:47-51` — `WITH TransHeader DO BEGIN

      IF "Journal Batch Name" <> '' THEN
        BEGIN
          ItemJournalLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:52` — `ItemJournalLine.SETFILTER("Journal Template Name", TransHeader."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:53` — `ItemJournalLine.SETFILTER("Journal Batch Name", TransHeader."Journal Batch Name");`
- **error** — IF (ItemJournalLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:55` — `ERROR('Item Journal Line No. '+ItemJournalLine."Document No."+' belum diposting.');`
- **record_lookup** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:91` — `LocationRec.GET("Transfer-from Code");`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) THEN → IF (LocationRec.Ownership) THEN → IF ("From Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:95` — `TransLine.RESET;`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) THEN → IF (LocationRec.Ownership) THEN → IF ("From Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:96` — `TransLine.SETRANGE(TransLine."Document No.", "No.");`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) THEN → IF (LocationRec.Ownership) THEN → IF ("From Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97` — `TransLine.SETFILTER(TransLine.Quantity, '>%1', 0);`
- **record_validation** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) THEN → IF (LocationRec.Ownership) THEN → IF ("From Location Ownership" = '') THEN → IF (TransLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:99-100` — `REPEAT
                TransLine.TESTFIELD(TransLine.Owner);`
- **record_lookup** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:110` — `LocationRec.GET("Transfer-to Code");`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) THEN → IF (LocationRec.Ownership) THEN → IF ("To Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114` — `TransLine.RESET;`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) THEN → IF (LocationRec.Ownership) THEN → IF ("To Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:115` — `TransLine.SETRANGE(TransLine."Document No.", "No.");`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) THEN → IF (LocationRec.Ownership) THEN → IF ("To Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:116` — `TransLine.SETFILTER(TransLine.Quantity, '>%1', 0);`
- **record_validation** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) THEN → IF (LocationRec.Ownership) THEN → IF ("To Location Ownership" = '') THEN → IF (TransLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:118-119` — `REPEAT
                TransLine.TESTFIELD(TransLine.Owner);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:127` — `TransLine.SETRANGE("Document No.","No.");`
- **exit** — CASE (Selection) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:145` — `EXIT;`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:159` — `TransLine.SETRANGE("Document No.","No.");`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:160` — `TransLine.SETFILTER(Quantity,'<>%1',0);`
- **record_lookup** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN → IF (TransLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:162-165` — `REPEAT
                IF ItemRec.GET(TransLine."Item No.") AND ((ItemRec."Item Tracking Code" = '') OR (ItemRec."Item Tracking Code" <> '')) THEN BEGIN
                  //T00.01
                  Bol_NeedCheck := TRUE;`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:166` — `Rec_ReservEntry.RESET;`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:167` — `Rec_ReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name","Source Prod. Order Line","Reservation Status","Shipment Date","Expected Receipt Date");`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:168` — `Rec_ReservEntry.SETRANGE("Source ID", TransLine."Document No.");`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:169` — `Rec_ReservEntry.SETRANGE("Source Ref. No.", TransLine."Line No.");`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:170` — `Rec_ReservEntry.SETRANGE("Source Type", 5741);`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:171` — `Rec_ReservEntry.SETRANGE("Source Subtype", 0);`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:172` — `Rec_ReservEntry.SETRANGE("Item No.", TransLine."Item No.");`
- **error** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN → IF ((TransLine."Appl.-to Item Entry" = 0) AND (TransLine."Qty. to Ship" > 0) AND Bol_NeedCheck) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:177` — `ERROR(Text001);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:191-195` — `2:
          BEGIN
            IF "Transfer Type" IN ["Transfer Type"::Transfer,"Transfer Type"::Loan] THEN
            BEGIN
              TrnfShptHdr.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:196` — `TrnfShptHdr.SETRANGE(TrnfShptHdr."Transfer Order No.", TransHeader."No.");`
- **record_validation** — IF (TrnfShptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198-201` — `REPEAT
                IF LocationRec.GET(TrnfShptHdr."Transfer-from Code") THEN
                  IF LocationRec.Ownership THEN
                    TrnfShptHdr.TESTFIELD("Truck Status", TrnfShptHdr."Truck Status"::Jalan);`
- **record_lookup** — IF (TrnfShptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:198-201` — `REPEAT
                IF LocationRec.GET(TrnfShptHdr."Transfer-from Code") THEN
                  IF LocationRec.Ownership THEN
                    TrnfShptHdr.TESTFIELD("Truck Status", TrnfShptHdr."Truck Status"::Jalan);`
- **error** — IF ((TransHeader."Transfer Type" = TransHeader."Transfer Type"::Loan)) THEN → IF ((TransHeader."Salesperson Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:229` — `ERROR(Text002) ;`

---

### Codeunit 99000836.CallItemTrackingHSL

- Depth: 1
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL
- Object origin: ADDED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.OpenForm

- Depth: 2
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.OpenForm
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.SelectEntries

- Depth: 2
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SelectEntries
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_write** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1627-1632` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1627-1632` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1635` — `TempItemTrackLineInsert.MODIFY;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1638` — `TempItemTrackLineModify.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:1644` — `TempItemTrackLineInsert.INSERT;`

---

### Codeunit 50035.SetSource

- Depth: 2
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 26

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | READ | 9 |
| Table 337 | READ | 13 |
| Table 210 | REF | 2 |
| Table 246 | REF | 2 |
| Table 32 | REF | 2 |
| Table 37 | REF | 2 |
| Table 39 | REF | 2 |
| Table 5406 | REF | 2 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 4 |
| Table 5902 | REF | 2 |
| Table 83 | REF | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:112` — `TempTrackingSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:113` — `TempItemTrackLineInsert.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:114` — `TempItemTrackLineModify.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:115` — `TempItemTrackLineDelete.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:117` — `TempReservEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:197-199` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:201` — `ReservEntry.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:202` — `ReservEntry.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:203` — `ReservEntry.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:204` — `ReservEntry.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:205` — `ReservEntry.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:206` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — IF ("Whse. Shipment View") THEN → IF ("Whse. Shipment No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:212` — `ReservEntry.SETRANGE("Whse. Shipment No.", "Whse. Shipment No.");`
- **record_filter** — IF ("Whse. Shipment View") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:215` — `ReservEntry.SETRANGE("Whse. Shipment No.", '');`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:223` — `ReservEntry.SETRANGE("Source Subtype",0);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:225` — `ReservEntry.SETRANGE("Source Subtype",1);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:226` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Ref. No.");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:227` — `ReservEntry.SETRANGE("Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:236-238` — `TrackingSpecification.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:240` — `TrackingSpecification.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:241` — `TrackingSpecification.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:242` — `TrackingSpecification.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:243` — `TrackingSpecification.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:244` — `TrackingSpecification.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:245` — `TrackingSpecification.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:250` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 99000836.InitTrackingSpecification

- Depth: 2
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 99000836.InitTrackingSpecification
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 1 |

---

### Page 6510.SelectEntries

- Depth: 2
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_write** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2177-2182` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2177-2182` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2185` — `TempItemTrackLineInsert.MODIFY;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2188` — `TempItemTrackLineModify.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2194` — `TempItemTrackLineInsert.INSERT;`

---

### Page 6510.SetSource

- Depth: 2
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource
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
  - Evidence: `AllObjects.txt:775` — `TempTrackingSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:776` — `TempItemTrackLineInsert.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:777` — `TempItemTrackLineModify.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:778` — `TempItemTrackLineDelete.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:780` — `TempReservEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:833-835` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:837` — `ReservEntry.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:838` — `ReservEntry.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:839` — `ReservEntry.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:840` — `ReservEntry.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:841` — `ReservEntry.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:842` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:849` — `ReservEntry.SETRANGE("Source Subtype",0);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:851` — `ReservEntry.SETRANGE("Source Subtype",1);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:852` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Ref. No.");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:853` — `ReservEntry.SETRANGE("Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:862-864` — `TrackingSpecification.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:866` — `TrackingSpecification.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:867` — `TrackingSpecification.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:868` — `TrackingSpecification.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:869` — `TrackingSpecification.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:870` — `TrackingSpecification.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:871` — `TrackingSpecification.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:876` — `TempTrackingSpecification.INSERT;`

---

## 4. Condition-to-data lineage

### Codeunit 5706.AddLotNo

IF condition: TrnfLineRec.FIND('-')
- Source: AllObjects.txt:253
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.FINDLAST
- Source: AllObjects.txt:272
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrnfLineRec.FIND('-')) = True
    - Unresolved incoming values: ReservEntry2.FINDLAST
  - Incoming path 2: IF (TrnfLineRec.FIND('-')) = False
    - Unresolved incoming values: ReservEntry2.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FIND('-')
- Source: AllObjects.txt:282
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrnfLineRec.FIND('-')) = True -> IF (ReservEntry2.FINDLAST) = True
  - Incoming path 2: IF (TrnfLineRec.FIND('-')) = False -> IF (ReservEntry2.FINDLAST) = True
  - Incoming path 3: IF (TrnfLineRec.FIND('-')) = True -> IF (ReservEntry2.FINDLAST) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tempQty[2] > 0)
- Source: AllObjects.txt:286
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrnfLineRec.FIND('-')) = True -> IF (ReservEntry2.FINDLAST) = True -> IF (ItemLedgEntry.FIND('-')) = True
    - Unresolved incoming values: tempQty
  - Incoming path 2: IF (TrnfLineRec.FIND('-')) = False -> IF (ReservEntry2.FINDLAST) = True -> IF (ItemLedgEntry.FIND('-')) = True
    - Unresolved incoming values: tempQty
  - Incoming path 3: IF (TrnfLineRec.FIND('-')) = True -> IF (ReservEntry2.FINDLAST) = False -> IF (ItemLedgEntry.FIND('-')) = True
    - Unresolved incoming values: tempQty
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tempQty[1] <= tempQty[2])
- Source: AllObjects.txt:288
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrnfLineRec.FIND('-')) = True -> IF (ReservEntry2.FINDLAST) = True -> IF (ItemLedgEntry.FIND('-')) = True -> IF ((tempQty[2] > 0)) = True
    - Unresolved incoming values: tempQty
  - Incoming path 2: IF (TrnfLineRec.FIND('-')) = False -> IF (ReservEntry2.FINDLAST) = True -> IF (ItemLedgEntry.FIND('-')) = True -> IF ((tempQty[2] > 0)) = True
    - Unresolved incoming values: tempQty
  - Incoming path 3: IF (TrnfLineRec.FIND('-')) = True -> IF (ReservEntry2.FINDLAST) = False -> IF (ItemLedgEntry.FIND('-')) = True -> IF ((tempQty[2] > 0)) = True
    - Unresolved incoming values: tempQty
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5706.Code

IF condition: ItemJournalLine.FINDFIRST
- Source: AllObjects.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJournalLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)
- Source: AllObjects.txt:88
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJournalLine.FINDFIRST) = True
  - Incoming path 2: IF (ItemJournalLine.FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationRec.Ownership
- Source: AllObjects.txt:92
- Table field references:
  - LocationRec -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True
    - Unresolved incoming values: LocationRec.Ownership
  - Incoming path 2: IF (ItemJournalLine.FINDFIRST) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True
    - Unresolved incoming values: LocationRec.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Location Ownership" = ''
- Source: AllObjects.txt:93
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True
  - Incoming path 2: IF (ItemJournalLine.FINDFIRST) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine.FIND('-')
- Source: AllObjects.txt:98
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True
  - Incoming path 2: IF (ItemJournalLine.FINDFIRST) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")
- Source: AllObjects.txt:107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True
  - Incoming path 2: IF (ItemJournalLine.FINDFIRST) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True
  - Incoming path 3: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = False
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationRec.Ownership
- Source: AllObjects.txt:111
- Table field references:
  - LocationRec -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True
    - Unresolved incoming values: LocationRec.Ownership
  - Incoming path 2: IF (ItemJournalLine.FINDFIRST) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True
    - Unresolved incoming values: LocationRec.Ownership
  - Incoming path 3: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True
    - Unresolved incoming values: LocationRec.Ownership
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "To Location Ownership" = ''
- Source: AllObjects.txt:112
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True
  - Incoming path 2: IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True
  - Incoming path 3: IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine.FIND('-')
- Source: AllObjects.txt:117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True
  - Incoming path 2: IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True
  - Incoming path 3: IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine.FIND('-')
- Source: AllObjects.txt:128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True
  - Incoming path 2: IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True
  - Incoming path 3: IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransLine."Quantity Received" < TransLine.Quantity) AND                (DefaultNumber = 0)
- Source: AllObjects.txt:134
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Quantity Received [Field 9, Decimal]
  - TransLine -> Table 5741 (Transfer Line).Quantity [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (TransLine.FIND('-')) = True
    - Unresolved incoming values: TransLine."Quantity Received", TransLine.Quantity, DefaultNumber
  - Incoming path 2: IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (TransLine.FIND('-')) = True
    - Unresolved incoming values: TransLine."Quantity Received", TransLine.Quantity, DefaultNumber
  - Incoming path 3: IF (TransLine.FIND('-')) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (TransLine.FIND('-')) = True
    - Unresolved incoming values: TransLine."Quantity Received", TransLine.Quantity, DefaultNumber
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DefaultNumber = 0
- Source: AllObjects.txt:140
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: DefaultNumber
  - Incoming path 2: CASE 
    - Unresolved incoming values: DefaultNumber
  - Incoming path 3: CASE 
    - Unresolved incoming values: DefaultNumber
  - 97 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Selection
- Source: AllObjects.txt:143
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan"
- Source: AllObjects.txt:157
- Table field references:
  - TransHeader -> Table 5740 (Transfer Header).Transfer Type [Field 50014, Option]
- Option member: Transfer Type::Return Loan - resolved; allowed values: Transfer, Loan, Return Loan
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (DefaultNumber = 0) = False -> CASE  -> CASE Selection IN (1)
    - Unresolved incoming values: TransHeader."Transfer Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine.FIND('-')
- Source: AllObjects.txt:161
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (DefaultNumber = 0) = False -> CASE  -> CASE Selection IN (1) -> IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_ReservEntry.FINDFIRST
- Source: AllObjects.txt:173
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (DefaultNumber = 0) = False -> CASE  -> CASE Selection IN (1) -> IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") = True -> IF (TransLine.FIND('-')) = True
    - Unresolved incoming values: Rec_ReservEntry.FINDFIRST
  - Incoming path 2: CASE  -> IF (DefaultNumber = 0) = False -> CASE  -> CASE Selection IN (1) -> IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") = True -> IF (TransLine.FIND('-')) = False
    - Unresolved incoming values: Rec_ReservEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransLine."Appl.-to Item Entry" = 0) AND (TransLine."Qty. to Ship" > 0) AND Bol_NeedCheck
- Source: AllObjects.txt:176
- Table field references:
  - TransLine -> Table 5741 (Transfer Line).Appl.-to Item Entry [Field 43, Integer]
  - TransLine -> Table 5741 (Transfer Line).Qty. to Ship [Field 6, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultNumber = 0) = False -> CASE  -> CASE Selection IN (1) -> IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") = True -> IF (TransLine.FIND('-')) = True -> IF (Rec_ReservEntry.FINDFIRST) = True
    - Bol_NeedCheck := FALSE (source line 174)
    - Unresolved incoming values: TransLine."Appl.-to Item Entry", TransLine."Qty. to Ship"
  - Incoming path 2: IF (DefaultNumber = 0) = False -> CASE  -> CASE Selection IN (1) -> IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") = True -> IF (TransLine.FIND('-')) = False -> IF (Rec_ReservEntry.FINDFIRST) = True
    - Bol_NeedCheck := FALSE (source line 174)
    - Unresolved incoming values: TransLine."Appl.-to Item Entry", TransLine."Qty. to Ship"
  - Incoming path 3: IF (DefaultNumber = 0) = False -> CASE  -> CASE Selection IN (1) -> IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") = True -> IF (TransLine.FIND('-')) = True -> IF (Rec_ReservEntry.FINDFIRST) = False
    - Unresolved incoming values: TransLine."Appl.-to Item Entry", TransLine."Qty. to Ship", Bol_NeedCheck
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrnfShptHdr.FIND('-')
- Source: AllObjects.txt:197
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (DefaultNumber = 0) = True -> CASE  -> CASE 
  - Incoming path 2: CASE  -> IF (DefaultNumber = 0) = True -> CASE  -> CASE 
  - Incoming path 3: CASE  -> IF (DefaultNumber = 0) = True -> CASE  -> CASE 
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransHeader."Transfer Type" = TransHeader."Transfer Type"::Loan)
- Source: AllObjects.txt:227
- Table field references:
  - TransHeader -> Table 5740 (Transfer Header).Transfer Type [Field 50014, Option]
- Option member: Transfer Type::Loan - resolved; allowed values: Transfer, Loan, Return Loan
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (DefaultNumber = 0) = True -> CASE  -> CASE  -> IF (TrnfShptHdr.FIND('-')) = True -> CASE 
    - Unresolved incoming values: TransHeader."Transfer Type"
  - Incoming path 2: CASE  -> IF (DefaultNumber = 0) = True -> CASE  -> CASE  -> IF (TrnfShptHdr.FIND('-')) = True -> CASE 
    - Unresolved incoming values: TransHeader."Transfer Type"
  - Incoming path 3: CASE  -> IF (DefaultNumber = 0) = True -> CASE  -> CASE 
    - Unresolved incoming values: TransHeader."Transfer Type"
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransHeader."Salesperson Code" = '')
- Source: AllObjects.txt:228
- Table field references:
  - TransHeader -> Table 5740 (Transfer Header).Salesperson Code [Field 50013, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DefaultNumber = 0) = True -> CASE  -> CASE  -> IF (TrnfShptHdr.FIND('-')) = True -> CASE  -> IF ((TransHeader."Transfer Type" = TransHeader."Transfer Type"::Loan)) = True
    - Unresolved incoming values: TransHeader."Salesperson Code"
  - Incoming path 2: IF (DefaultNumber = 0) = True -> CASE  -> CASE  -> IF (TrnfShptHdr.FIND('-')) = True -> CASE  -> IF ((TransHeader."Transfer Type" = TransHeader."Transfer Type"::Loan)) = True
    - Unresolved incoming values: TransHeader."Salesperson Code"
  - Incoming path 3: CASE  -> IF (DefaultNumber = 0) = True -> CASE  -> CASE  -> IF ((TransHeader."Transfer Type" = TransHeader."Transfer Type"::Loan)) = True
    - Unresolved incoming values: TransHeader."Salesperson Code"
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SelectEntries

IF condition: MaxQuantity * CurrentSignFactor > 0
- Source: AllObjects.txt:1621
- Assignment provenance: path_specific; symbolic only, not evaluated
    - MaxQuantity := UndefinedQtyArray[1] (source line 1620)
      - Upstream UndefinedQtyArray has no tracked assignment on this path
    - Unresolved incoming values: CurrentSignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:1626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaxQuantity * CurrentSignFactor > 0) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (MaxQuantity * CurrentSignFactor > 0) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineInsert.GET("Entry No.")
- Source: AllObjects.txt:1633
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaxQuantity * CurrentSignFactor > 0) = True -> IF (FINDSET) = True
  - Incoming path 2: IF (MaxQuantity * CurrentSignFactor > 0) = False -> IF (FINDSET) = True
  - Incoming path 3: IF (MaxQuantity * CurrentSignFactor > 0) = True -> IF (FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SetSource

IF condition: ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecification."Source Subtype") AND NOT (FormRunMode = FormRunMode::"Drop Shipment")
- Source: AllObjects.txt:120
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABASE::"Item Journal Line",           DATABASE::"Job Journal Line",           //DATABASE::"BOM Journal Line",           //DATABASE::"Kit BOM Jou…
- Source: AllObjects.txt:127
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABASE::"Item Journal Line",           DATABASE::"Job Journal Line",           //DATABASE::"BOM Journal Line",           //DATABASE::"Kit BOM Jou…
- Source: AllObjects.txt:141
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::"Combined Ship/Rcpt"
- Source: AllObjects.txt:160
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True
    - Unresolved incoming values: FormRunMode
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         TrackingSpecification."Source Subtype",         TrackingSpecification."Source ID",         TrackingSpecification."Source Prod. Order Line",      …
- Source: AllObjects.txt:162
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source ID [Field 12, Code20]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Prod. Order Line [Field 14, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Ref. No. [Field 15, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Location Code [Field 3, Code10]
  - TrackingSpecification -> Table 336 (Tracking Specification).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", TrackingSpecification."Source ID", TrackingSpecification."Source Prod. Order Line", TrackingSpecification."Source Ref. No.", TrackingSpecification."Location Code", TrackingSpecification."Item No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentSignFactor < 0
- Source: AllObjects.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 178)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 178)
      - Upstream ReservEntry has no tracked assignment on this path
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True
    - CurrentSignFactor := CreateReservEntry.SignFactor(ReservEntry) (source line 178)
      - Upstream ReservEntry has no tracked assignment on this path
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Whse. Shipment View"
- Source: AllObjects.txt:209
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Whse. Shipment No." <> ''
- Source: AllObjects.txt:211
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - Incoming path 2: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - Incoming path 3: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> FormRunMode::Transfer) AND          (TrackingSpecification."Source Subtype" = 1)
- Source: AllObjects.txt:220
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - Incoming path 2: CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - Incoming path 3: CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, FormRunMode, TrackingSpecification."Source Subtype"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.FINDSET
- Source: AllObjects.txt:247
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - Incoming path 2: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - Incoming path 3: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Type" = DATABASE::"Transfer Line"
- Source: AllObjects.txt:254
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 2: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 3: CASE  -> IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line"
- Source: AllObjects.txt:258
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 2: IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 3: IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> Form…) = True -> CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Subtype" = 3
- Source: AllObjects.txt:259
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - Incoming path 2: CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - Incoming path 3: CASE  -> IF (TrackingSpecification.FINDSET) = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Subtype"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::"Drop Shipment"
- Source: AllObjects.txt:263
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - Incoming path 3: IF (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") = True -> CASE  -> IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormRunMode
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (TrackingSpecification."Source Subtype" = 0)
- Source: AllObjects.txt:270
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE  -> IF (FormRunMode = FormRunMode::"Drop Shipment") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 3: IF (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") = True -> IF (TrackingSpecification."Source Subtype" = 3) = True -> CASE  -> CASE  -> IF (FormRunMode = FormRunMode::"Drop Shipment") = True -> CASE 
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000836.InitTrackingSpecification

CASE condition: Direction
- Source: AllObjects.txt:527
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.SelectEntries

IF condition: MaxQuantity * CurrentSignFactor > 0
- Source: AllObjects.txt:2171
- Assignment provenance: path_specific; symbolic only, not evaluated
    - MaxQuantity := UndefinedQtyArray[1] (source line 2170)
      - Upstream UndefinedQtyArray has no tracked assignment on this path
    - Unresolved incoming values: CurrentSignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: AllObjects.txt:2176
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaxQuantity * CurrentSignFactor > 0) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (MaxQuantity * CurrentSignFactor > 0) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineInsert.GET("Entry No.")
- Source: AllObjects.txt:2183
- Table field references:
  - Rec -> Table 336 (Tracking Specification).Entry No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaxQuantity * CurrentSignFactor > 0) = True -> IF (FINDSET) = True
  - Incoming path 2: IF (MaxQuantity * CurrentSignFactor > 0) = False -> IF (FINDSET) = True
  - Incoming path 3: IF (MaxQuantity * CurrentSignFactor > 0) = True -> IF (FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.SetSource

IF condition: ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecification."Source Subtype") AND NOT (FormRunMode = FormRunMode::"Drop Shipment")
- Source: AllObjects.txt:782
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormRunMode = FormRunMode::"Combined Ship/Rcpt"
- Source: AllObjects.txt:796
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = True
    - Unresolved incoming values: FormRunMode
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",            TrackingSpecif…) = False
    - Unresolved incoming values: FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingMgt.ItemTrkgIsManagedByWhse(            TrackingSpecification."Source Type",            TrackingSpecification."Source Subtype",            TrackingSpecification."Source ID",            TrackingSpecification."Source Prod. Order …
- Source: AllObjects.txt:798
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
- Source: AllObjects.txt:818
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
- Source: AllObjects.txt:845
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
- Source: AllObjects.txt:873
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
- Source: AllObjects.txt:880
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
- Source: AllObjects.txt:884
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
- Source: AllObjects.txt:885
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
- Source: AllObjects.txt:891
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
- Source: AllObjects.txt:892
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
- Source: AllObjects.txt:896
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
- Source: AllObjects.txt:903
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 14 — Location | READ | 4 | 1 |
| Table 27 — Item | READ | 7 | 1 |
| Table 32 — Item Ledger Entry | READ | 18 | 1 |
| Table 336 — Tracking Specification | READ | 46 | 1 |
| Table 337 — Reservation Entry | READ | 108 | 1 |
| Table 5409 — Prod. Order Routing Line | READ | 8 | 1 |
| Table 5741 — Transfer Line | READ | 27 | 1 |
| Table 5744 — Transfer Shipment Header | READ | 3 | 1 |
| Table 6502 — Item Tracking Code | READ | 2 | 1 |
| Table 6504 — Serial No. Information | READ | 3 | 0 |
| Table 6505 — Lot No. Information | READ | 3 | 0 |
| Table 6507 — Item Entry Relation | READ | 21 | 1 |
| Table 83 — Item Journal Line | READ | 3 | 1 |
| Table 210 — Job Journal Line | REF | 4 | 1 |
| Table 246 — Requisition Line | REF | 4 | 1 |
| Table 32 — Item Ledger Entry | REF | 5 | 1 |
| Table 37 — Sales Line | REF | 8 | 1 |
| Table 39 — Purchase Line | REF | 7 | 1 |
| Table 5406 — Prod. Order Line | REF | 8 | 1 |
| Table 5407 — Prod. Order Component | REF | 2 | 1 |
| Table 5741 — Transfer Line | REF | 20 | 1 |
| Table 5745 — Transfer Shipment Line | REF | 2 | 1 |
| Table 5747 — Transfer Receipt Line | REF | 2 | 1 |
| Table 5902 — Service Line | REF | 4 | 1 |
| Table 7317 — Warehouse Receipt Line | REF | 2 | 1 |
| Table 7321 — Warehouse Shipment Line | REF | 2 | 1 |
| Table 83 — Item Journal Line | REF | 6 | 1 |
| Table 900 — Assembly Header | REF | 3 | 0 |
| Table 901 — Assembly Line | REF | 5 | 0 |
| Table 910 — Posted Assembly Header | REF | 1 | 0 |
| Table 911 — Posted Assembly Line | REF | 1 | 0 |
| Table 336 — Tracking Specification | SOURCE | 1 | 0 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 14 — Location | VAR | 2 | 1 |
| Table 27 — Item | VAR | 5 | 1 |
| Table 32 — Item Ledger Entry | VAR | 6 | 1 |
| Table 336 — Tracking Specification | VAR | 53 | 1 |
| Table 337 — Reservation Entry | VAR | 43 | 1 |
| Table 50014 — P2B Line | VAR | 1 | 1 |
| Table 5409 — Prod. Order Routing Line | VAR | 2 | 1 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 29 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 1 | 1 |
| Table 6502 — Item Tracking Code | VAR | 2 | 1 |
| Table 6504 — Serial No. Information | VAR | 1 | 0 |
| Table 6505 — Lot No. Information | VAR | 1 | 0 |
| Table 6507 — Item Entry Relation | VAR | 3 | 1 |
| Table 83 — Item Journal Line | VAR | 3 | 1 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 2 | 1 |
| Table 337 — Reservation Entry | WRITE | 13 | 1 |

## 6. Unresolved call targets

- `Codeunit 5706.Code` → `Codeunit 5704`: CALL edge targets an object/non-procedure graph node
- `Codeunit 5706.Code` → `Codeunit 5705`: CALL edge targets an object/non-procedure graph node
- `Codeunit 99000836.CallItemTrackingHSL` → `Codeunit 50035`: CALL edge targets an object/non-procedure graph node
- `Codeunit 99000836.CallItemTrackingHSL` → `Page 6510`: CALL edge targets an object/non-procedure graph node

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 5706.Code | CHANGED | Codeunit 5706.AddLotNo | ADDED |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Codeunit 50035.OpenForm | CUSTOM |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Codeunit 50035.SelectEntries | CUSTOM |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Codeunit 50035.SetSource | CUSTOM |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Codeunit 99000836.InitTrackingSpecification | MODIFIED_STANDARD |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Page 6510.SelectEntries | MODIFIED_STANDARD |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Page 6510.SetSource | MODIFIED_STANDARD |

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

# NAV Business Process: Codeunit 5706

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 5706`
- Maximum call depth: `5`
- Procedures discovered: `71`
- CALL edges: `91`
- Procedures with condition analysis: `71`
- Table metadata loaded: `99`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 71 |
| Call edges | 91 |
| Tables referenced | 98 |
| Unresolved call targets | 0 |
| Table usage DELETE | 4 |
| Table usage DELETEALL | 19 |
| Table usage INSERT | 28 |
| Table usage MODIFY | 37 |
| Table usage MODIFYALL | 3 |
| Table usage READ | 1071 |
| Table usage REF | 308 |
| Table usage RELATION | 47 |
| Table usage SOURCE | 3 |
| Table usage VALIDATE | 40 |
| Table usage VAR | 558 |
| Table usage WRITE | 91 |
| Source effect error | 5 |
| Source effect exit | 84 |
| Source effect record_calculation | 4 |
| Source effect record_filter | 221 |
| Source effect record_lookup | 22 |
| Source effect record_validation | 13 |
| Source effect record_write | 54 |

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
| Table 337 | INSERT | 2 |
| Table 14 | READ | 1 |
| Table 27 | READ | 1 |
| Table 32 | READ | 8 |
| Table 337 | READ | 1 |
| Table 5741 | READ | 3 |
| Table 337 | VALIDATE | 2 |
| Table 337 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:251` — `TrnfLineRec.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:252` — `TrnfLineRec.SETRANGE(TrnfLineRec."Document No.",TransHeader."No.");`
- **record_lookup** — IF (TrnfLineRec.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:254-260` — `REPEAT
        IF LocationRec.GET(TrnfLineRec."Transfer-from Code") AND (LocationRec."Directed Put-away and Pick" = FALSE) AND (TrnfLineRec."Qty. to Ship" > 0) THEN
          IF ItemRec.GET(TrnfLineRec."Item No.") AND (ItemRec."Item Tracking Code" <> '')THEN
          BEGIN
            CASE TransHeader."Transfer Type" OF
              TransHeader."Transfer Type"::Loan, TransHeader."Transfer Type"::Transfer :
                TrnfLineReserve.CallItemTrackingHSL(TrnfLineRec,0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:262-264` — `TransHeader."Transfer Type"::"Return Loan" :
              BEGIN
                ReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:271` — `ReservEntry2.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:275` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:276` — `ItemLedgEntry.SETRANGE(ItemLedgEntry."Entry Type", ItemLedgEntry."Entry Type"::Transfer);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:277` — `ItemLedgEntry.SETRANGE(ItemLedgEntry.Positive,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:278` — `ItemLedgEntry.SETRANGE(ItemLedgEntry."Item No.", TrnfLineRec."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:279` — `ItemLedgEntry.SETRANGE(ItemLedgEntry."Location Code", TrnfLineRec."Transfer-from Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:280` — `ItemLedgEntry.SETRANGE(ItemLedgEntry."Document No.",TrnfLineRec."Source No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:281` — `ItemLedgEntry.SETRANGE(ItemLedgEntry."Document Line No.",TrnfLineRec."Source Line No.");`
- **record_validation** — IF ((tempQty[2] > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:304` — `ReservEntry.VALIDATE("Quantity (Base)", -tempQty[3]);`
- **record_write** — IF ((tempQty[2] > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:326` — `ReservEntry.INSERT;`
- **record_validation** — IF ((tempQty[2] > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:336` — `ReservEntry.VALIDATE("Quantity (Base)", tempQty[3]);`
- **record_write** — IF ((tempQty[2] > 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:358` — `ReservEntry.INSERT;`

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
  - Evidence: `Codeunit5706.txt:47-51` — `WITH TransHeader DO BEGIN

      IF "Journal Batch Name" <> '' THEN
        BEGIN
          ItemJournalLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:52` — `ItemJournalLine.SETFILTER("Journal Template Name", TransHeader."Journal Template Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:53` — `ItemJournalLine.SETFILTER("Journal Batch Name", TransHeader."Journal Batch Name");`
- **error** — IF (ItemJournalLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:55` — `ERROR('Item Journal Line No. '+ItemJournalLine."Document No."+' belum diposting.');`
- **record_lookup** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:91` — `LocationRec.GET("Transfer-from Code");`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) THEN → IF (LocationRec.Ownership) THEN → IF ("From Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:95` — `TransLine.RESET;`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) THEN → IF (LocationRec.Ownership) THEN → IF ("From Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:96` — `TransLine.SETRANGE(TransLine."Document No.", "No.");`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) THEN → IF (LocationRec.Ownership) THEN → IF ("From Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:97` — `TransLine.SETFILTER(TransLine.Quantity, '>%1', 0);`
- **record_validation** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) THEN → IF (LocationRec.Ownership) THEN → IF ("From Location Ownership" = '') THEN → IF (TransLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:99-100` — `REPEAT
                TransLine.TESTFIELD(TransLine.Owner);`
- **record_lookup** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:110` — `LocationRec.GET("Transfer-to Code");`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) THEN → IF (LocationRec.Ownership) THEN → IF ("To Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:114` — `TransLine.RESET;`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) THEN → IF (LocationRec.Ownership) THEN → IF ("To Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:115` — `TransLine.SETRANGE(TransLine."Document No.", "No.");`
- **record_filter** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) THEN → IF (LocationRec.Ownership) THEN → IF ("To Location Ownership" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:116` — `TransLine.SETFILTER(TransLine.Quantity, '>%1', 0);`
- **record_validation** — IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) THEN → IF (LocationRec.Ownership) THEN → IF ("To Location Ownership" = '') THEN → IF (TransLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:118-119` — `REPEAT
                TransLine.TESTFIELD(TransLine.Owner);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:127` — `TransLine.SETRANGE("Document No.","No.");`
- **exit** — CASE (Selection) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:145` — `EXIT;`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:159` — `TransLine.SETRANGE("Document No.","No.");`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:160` — `TransLine.SETFILTER(Quantity,'<>%1',0);`
- **record_lookup** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN → IF (TransLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:162-165` — `REPEAT
                IF ItemRec.GET(TransLine."Item No.") AND ((ItemRec."Item Tracking Code" = '') OR (ItemRec."Item Tracking Code" <> '')) THEN BEGIN
                  //T00.01
                  Bol_NeedCheck := TRUE;`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:166` — `Rec_ReservEntry.RESET;`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:167` — `Rec_ReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name","Source Prod. Order Line","Reservation Status","Shipment Date","Expected Receipt Date");`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:168` — `Rec_ReservEntry.SETRANGE("Source ID", TransLine."Document No.");`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:169` — `Rec_ReservEntry.SETRANGE("Source Ref. No.", TransLine."Line No.");`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:170` — `Rec_ReservEntry.SETRANGE("Source Type", 5741);`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:171` — `Rec_ReservEntry.SETRANGE("Source Subtype", 0);`
- **record_filter** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:172` — `Rec_ReservEntry.SETRANGE("Item No.", TransLine."Item No.");`
- **error** — CASE (Selection) = 1 → IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") THEN → IF ((TransLine."Appl.-to Item Entry" = 0) AND (TransLine."Qty. to Ship" > 0) AND Bol_NeedCheck) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:177` — `ERROR(Text001);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:191-195` — `2:
          BEGIN
            IF "Transfer Type" IN ["Transfer Type"::Transfer,"Transfer Type"::Loan] THEN
            BEGIN
              TrnfShptHdr.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:196` — `TrnfShptHdr.SETRANGE(TrnfShptHdr."Transfer Order No.", TransHeader."No.");`
- **record_validation** — IF (TrnfShptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:198-201` — `REPEAT
                IF LocationRec.GET(TrnfShptHdr."Transfer-from Code") THEN
                  IF LocationRec.Ownership THEN
                    TrnfShptHdr.TESTFIELD("Truck Status", TrnfShptHdr."Truck Status"::Jalan);`
- **record_lookup** — IF (TrnfShptHdr.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:198-201` — `REPEAT
                IF LocationRec.GET(TrnfShptHdr."Transfer-from Code") THEN
                  IF LocationRec.Ownership THEN
                    TrnfShptHdr.TESTFIELD("Truck Status", TrnfShptHdr."Truck Status"::Jalan);`
- **error** — IF ((TransHeader."Transfer Type" = TransHeader."Transfer Type"::Loan)) THEN → IF ((TransHeader."Salesperson Code" = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5706.txt:229` — `ERROR(Text002) ;`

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
  - Evidence: `Codeunit50035.txt:1627-1632` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1627-1632` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1635` — `TempItemTrackLineInsert.MODIFY;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1638` — `TempItemTrackLineModify.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1644` — `TempItemTrackLineInsert.INSERT;`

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
  - Evidence: `Codeunit50035.txt:112` — `TempTrackingSpecification.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:113` — `TempItemTrackLineInsert.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:114` — `TempItemTrackLineModify.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:115` — `TempItemTrackLineDelete.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:117` — `TempReservEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:197-199` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:201` — `ReservEntry.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:202` — `ReservEntry.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:203` — `ReservEntry.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:204` — `ReservEntry.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:205` — `ReservEntry.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:206` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — IF ("Whse. Shipment View") THEN → IF ("Whse. Shipment No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:212` — `ReservEntry.SETRANGE("Whse. Shipment No.", "Whse. Shipment No.");`
- **record_filter** — IF ("Whse. Shipment View") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:215` — `ReservEntry.SETRANGE("Whse. Shipment No.", '');`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:223` — `ReservEntry.SETRANGE("Source Subtype",0);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:225` — `ReservEntry.SETRANGE("Source Subtype",1);`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:226` — `ReservEntry.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Ref. No.");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND
         (FormRunMode <> FormRunMode::Transfer) AND
         (TrackingSpecification."Source Subtype" = 1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:227` — `ReservEntry.SETRANGE("Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:236-238` — `TrackingSpecification.SETCURRENTKEY(
        "Source ID","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:240` — `TrackingSpecification.SETRANGE("Source ID",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:241` — `TrackingSpecification.SETRANGE("Source Type",TrackingSpecification."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:242` — `TrackingSpecification.SETRANGE("Source Subtype",TrackingSpecification."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:243` — `TrackingSpecification.SETRANGE("Source Batch Name",TrackingSpecification."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:244` — `TrackingSpecification.SETRANGE("Source Prod. Order Line",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:245` — `TrackingSpecification.SETRANGE("Source Ref. No.",TrackingSpecification."Source Ref. No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:250` — `TempTrackingSpecification.INSERT;`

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
  - Evidence: `Page6510.txt:2177-2182` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_lookup** — IF (FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2177-2182` — `REPEAT
          CASE "Buffer Status" OF
            "Buffer Status"::MODIFY:
              BEGIN
                IF TempItemTrackLineModify.GET("Entry No.") THEN
                  TempItemTrackLineModify.DELETE;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2185` — `TempItemTrackLineInsert.MODIFY;`
- **record_write** — IF (TempItemTrackLineInsert.GET("Entry No.")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2188` — `TempItemTrackLineModify.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2194` — `TempItemTrackLineInsert.INSERT;`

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

### Codeunit 50035.AddReservEntriesToTempRecSet

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 50035.AddReservEntriesToTempRecSet
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:326` — `TempReservEntry.INSERT;`
- **record_write** — IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:343` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 50035.AddToGlobalRecordSet

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 50035.AddToGlobalRecordSet
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:353-355` — `WITH TrackSpec DO BEGIN

      TempTrackingSpecification.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (TempTrackingSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:357-358` — `REPEAT
          TempTrackingSpecification.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:359` — `TempTrackingSpecification.SETRANGE("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:360-361` — `TempTrackingSpecification.CALCSUMS("Quantity (Base)","Qty. to Handle (Base)",
            "Qty. to Invoice (Base)","Quantity Handled (Base)","Quantity Invoiced (Base)");`
- **record_write** — IF ("Buffer Status" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:386` — `xTempItemTrackingLine.INSERT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:388` — `TempTrackingSpecification.FIND('+');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:389` — `TempTrackingSpecification.SETRANGE("Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:390` — `TempTrackingSpecification.SETRANGE("Serial No.");`

---

### Codeunit 50035.CalculateSums

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SelectEntries → Codeunit 50035.CalculateSums
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.CollectPostedOutputEntries

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 50035.CollectPostedOutputEntries
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5409 | READ | 4 |
| Table 5406 | REF | 2 |

**Source-level effects by branch**

- **exit** — IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1117` — `EXIT;`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1122` — `ProdOrderRoutingLine.SETRANGE(Status,TrackingSpecification."Source Subtype");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1123` — `ProdOrderRoutingLine.SETRANGE("Prod. Order No.",TrackingSpecification."Source ID");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1124` — `ProdOrderRoutingLine.SETRANGE("Routing Reference No.",TrackingSpecification."Source Prod. Order Line");`

---

### Codeunit 50035.CollectPostedTransferEntries

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 50035.CollectPostedTransferEntries
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6507 | READ | 7 |
| Table 5741 | REF | 1 |
| Table 5745 | REF | 1 |
| Table 5747 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1075` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1077` — `ItemEntryRelation.SETCURRENTKEY("Order No.","Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1078` — `ItemEntryRelation.SETRANGE("Order No.",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1079` — `ItemEntryRelation.SETRANGE("Order Line No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — CASE (TrackingSpecification."Source Subtype") = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1084` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Transfer Shipment Line");`
- **record_filter** — CASE (TrackingSpecification."Source Subtype") = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1088` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Transfer Receipt Line");`
- **record_lookup** — IF (ItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1093-1094` — `REPEAT
          ItemLedgerEntry.GET(ItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:1105` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 50035.GetItem

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 50035.GetItem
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

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:451` — `Item.GET(ItemNo);`
- **record_validation** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:452` — `Item.TESTFIELD("Item Tracking Code");`
- **record_lookup** — IF (Item."No." <> ItemNo) THEN → IF (ItemTrackingCode.Code <> Item."Item Tracking Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:454` — `ItemTrackingCode.GET(Item."Item Tracking Code");`

---

### Codeunit 50035.SetControls

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 50035.SetControls
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 50035.SetFilters

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 50035.SetFilters
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 1 |

---

### Codeunit 50035.UpdateUndefinedQty

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.OpenForm → Codeunit 50035.UpdateUndefinedQty
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6500.ComposeRowID

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6500.ComposeRowID
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6500.txt:560` — `EXIT(STRSUBSTNO('"%1";"%2";"%3";"%4";"%5";"%6"',Type,Subtype,StrArray[1],StrArray[2],ProdOrderLine,RefNo));`

---

### Codeunit 6500.IsOrderNetworkEntity

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6500.IsOrderNetworkEntity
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

### Codeunit 6500.ItemTrkgIsManagedByWhse

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6500.ItemTrkgIsManagedByWhse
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

### Codeunit 6501.RetrieveLookupData

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 7 |
| Table 336 | READ | 2 |
| Table 337 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:285` — `TempGlobalReservEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:286` — `TempGlobalReservEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:287` — `TempGlobalEntrySummary.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:288` — `TempGlobalEntrySummary.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:290` — `ReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:293-294` — `ReservEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Item Tracking","Reservation Status","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:295` — `ReservEntry.SETRANGE("Item No.",TrackingSpecification."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:296` — `ReservEntry.SETRANGE("Variant Code",TrackingSpecification."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:297` — `ReservEntry.SETRANGE("Location Code",TrackingSpecification."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:298` — `ReservEntry.SETFILTER("Item Tracking",'<>%1',ReservEntry."Item Tracking"::None);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:300` — `ItemLedgEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:301-302` — `ItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code","Location Code","Item Tracking",
        "Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:303` — `ItemLedgEntry.SETRANGE("Item No.",TrackingSpecification."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:304` — `ItemLedgEntry.SETRANGE("Variant Code",TrackingSpecification."Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:305` — `ItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:306` — `ItemLedgEntry.SETRANGE("Location Code",TrackingSpecification."Location Code");`
- **record_filter** — IF (FullDataSet) ELSE → IF (TrackingSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:313-314` — `REPEAT
            ItemLedgEntry.SETRANGE("Lot No.",TrackingSpecification."Lot No.");`
- **record_filter** — IF (FullDataSet) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:315` — `ReservEntry.SETRANGE("Lot No.",TrackingSpecification."Lot No.");`
- **record_filter** — IF (FullDataSet) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:316` — `ItemLedgEntry.SETRANGE("Serial No.",TrackingSpecification."Serial No.");`
- **record_filter** — IF (FullDataSet) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:317` — `ReservEntry.SETRANGE("Serial No.",TrackingSpecification."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:323` — `TempGlobalEntrySummary.RESET;`

---

### Codeunit 6501.SelectMultipleLotSerialNo

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:176` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:177` — `TempGlobalEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:184` — `TempGlobalEntrySummary.SETCURRENTKEY("Expiration Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:185` — `TempGlobalEntrySummary.SETFILTER("Expiration Date",'<>%1',0D);`
- **record_filter** — IF (TempGlobalEntrySummary.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:187` — `TempGlobalEntrySummary.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:188` — `TempGlobalEntrySummary.SETRANGE("Expiration Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:193` — `TempGlobalEntrySummary.SETFILTER("Table ID",'<>%1',0);`
- **exit** — IF (NOT (ItemTrackingSummaryForm.RUNMODAL = ACTION::LookupOK)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:206` — `EXIT;`
- **exit** — IF (TempEntrySummary.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:209` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:216` — `TempEntrySummary.MODIFY;`

---

### Codeunit 6501.SetCurrentBinAndItemTrkgCode

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.SetCurrentBinAndItemTrkgCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000830.SignFactor

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 99000830.SignFactor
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

### Page 6510.AddReservEntriesToTempRecSet

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource → Page 6510.AddReservEntriesToTempRecSet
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
  - Evidence: `Page6510.txt:957` — `TempReservEntry.INSERT;`
- **record_write** — IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:974` — `TempTrackingSpecification.INSERT;`

---

### Page 6510.AddToGlobalRecordSet

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource → Page 6510.AddToGlobalRecordSet
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:984` — `TempTrackingSpecification.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (TempTrackingSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:986-987` — `REPEAT
          TempTrackingSpecification.SETRANGE("Lot No.",TempTrackingSpecification."Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:988` — `TempTrackingSpecification.SETRANGE("Serial No.",TempTrackingSpecification."Serial No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:989-990` — `TempTrackingSpecification.CALCSUMS("Quantity (Base)","Qty. to Handle (Base)",
            "Qty. to Invoice (Base)","Quantity Handled (Base)","Quantity Invoiced (Base)");`
- **record_write** — IF (TempTrackingSpecification."Quantity (Base)" <> 0) THEN → IF ("Buffer Status" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1017` — `xTempItemTrackingLine.INSERT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1021` — `TempTrackingSpecification.FIND('+');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1022` — `TempTrackingSpecification.SETRANGE("Lot No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1023` — `TempTrackingSpecification.SETRANGE("Serial No.");`

---

### Page 6510.CalculateSums

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Page 6510.CalculateSums
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6510.CollectPostedAssemblyEntries

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource → Page 6510.CollectPostedAssemblyEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6507 | READ | 7 |
| Table 900 | REF | 1 |
| Table 901 | REF | 2 |
| Table 910 | REF | 1 |
| Table 911 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF ((TrackingSpecification."Source Type" <> DATABASE::"Assembly Line") AND
         (TrackingSpecification."Source Type" <> DATABASE::"Assembly Header")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1719` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1721` — `ItemEntryRelation.SETCURRENTKEY("Order No.","Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1722` — `ItemEntryRelation.SETRANGE("Order No.",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1723` — `ItemEntryRelation.SETRANGE("Order Line No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — IF (TrackingSpecification."Source Type" = DATABASE::"Assembly Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1725` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Posted Assembly Line")`
- **record_filter** — IF (TrackingSpecification."Source Type" = DATABASE::"Assembly Line") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1727` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Posted Assembly Header");`
- **record_lookup** — IF (ItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1730-1731` — `REPEAT
          ItemLedgerEntry.GET(ItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1742` — `TempTrackingSpecification.INSERT;`

---

### Page 6510.CollectPostedOutputEntries

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource → Page 6510.CollectPostedOutputEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 7 |
| Table 5409 | READ | 4 |
| Table 5406 | REF | 2 |

**Source-level effects by branch**

- **exit** — IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1754` — `EXIT;`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1759` — `ProdOrderRoutingLine.SETRANGE(Status,TrackingSpecification."Source Subtype");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1760` — `ProdOrderRoutingLine.SETRANGE("Prod. Order No.",TrackingSpecification."Source ID");`
- **record_filter** — IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND
         (TrackingSpecification."Source Subtype" = 3)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1761` — `ProdOrderRoutingLine.SETRANGE("Routing Reference No.",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1767` — `ItemLedgerEntry.SETCURRENTKEY("Order Type","Order No.","Order Line No.","Entry Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1768` — `ItemLedgerEntry.SETRANGE("Order Type",ItemLedgerEntry."Order Type"::Production);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1769` — `ItemLedgerEntry.SETRANGE("Order No.",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1770` — `ItemLedgerEntry.SETRANGE("Order Line No.",TrackingSpecification."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1771` — `ItemLedgerEntry.SETRANGE("Entry Type",ItemLedgerEntry."Entry Type"::Output);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1785` — `TempTrackingSpecification.INSERT;`

---

### Page 6510.CollectPostedTransferEntries

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource → Page 6510.CollectPostedTransferEntries
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 6507 | READ | 7 |
| Table 5741 | REF | 1 |
| Table 5745 | REF | 1 |
| Table 5747 | REF | 1 |

**Source-level effects by branch**

- **exit** — IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1680` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1682` — `ItemEntryRelation.SETCURRENTKEY("Order No.","Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1683` — `ItemEntryRelation.SETRANGE("Order No.",TrackingSpecification."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1684` — `ItemEntryRelation.SETRANGE("Order Line No.",TrackingSpecification."Source Ref. No.");`
- **record_filter** — CASE (TrackingSpecification."Source Subtype") = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1688` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Transfer Shipment Line");`
- **record_filter** — CASE (TrackingSpecification."Source Subtype") = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1690` — `ItemEntryRelation.SETRANGE("Source Type",DATABASE::"Transfer Receipt Line");`
- **record_lookup** — IF (ItemEntryRelation.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1694-1695` — `REPEAT
          ItemLedgerEntry.GET(ItemEntryRelation."Item Entry No.");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1706` — `TempTrackingSpecification.INSERT;`

---

### Page 6510.GetHandleSource

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource → Page 6510.GetHandleSource
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 210 | REF | 1 |
| Table 246 | REF | 1 |
| Table 32 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 83 | REF | 2 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2409` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2421` — `EXIT(NOT QtyToHandleColumnIsHidden);`

---

### Page 6510.GetInvoiceSource

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource → Page 6510.GetInvoiceSource
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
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

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:2443` — `EXIT(NOT QtyToInvoiceColumnIsHidden);`

---

### Page 6510.GetItem

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource → Page 6510.GetItem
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
  - Evidence: `Page6510.txt:1079` — `Item.GET(ItemNo);`
- **record_validation** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1080` — `Item.TESTFIELD("Item Tracking Code");`
- **record_lookup** — IF (Item."No." <> ItemNo) THEN → IF (ItemTrackingCode.Code <> Item."Item Tracking Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1082` — `ItemTrackingCode.GET(Item."Item Tracking Code");`

---

### Page 6510.SetControls

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource → Page 6510.SetControls
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6510.SetFilters

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource → Page 6510.SetFilters
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | REF | 1 |

---

### Page 6510.UpdateUndefinedQtyArray

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Page 6510.UpdateUndefinedQtyArray
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.TextCaption

- Depth: 3
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Table 337.TextCaption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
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

**Source-level effects by branch**

- **exit** — CASE ("Source Type") = DATABASE::"Item Ledger Entry" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:181` — `EXIT(ItemLedgEntry.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:183` — `EXIT(SalesLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Requisition Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:185` — `EXIT(ReqLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:187` — `EXIT(PurchLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Item Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:189` — `EXIT(ItemJnlLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Job Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:191` — `EXIT(JobJnlLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:193` — `EXIT(ProdOrderLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:195` — `EXIT(ProdOrderComp.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:197` — `EXIT(AssemblyHeader.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:199` — `EXIT(AssemblyLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:201` — `EXIT(TransLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:203` — `EXIT(ServLine.TABLECAPTION);`
- **exit** — CASE ("Source Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:205` — `EXIT(Text001);`

---

### Codeunit 50035.NextEntryNo

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 50035.AddToGlobalRecordSet → Codeunit 50035.NextEntryNo
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit50035.txt:610` — `EXIT(LastEntryNo);`

---

### Codeunit 6500.CheckWhseItemTrkgSetup

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6500.ItemTrkgIsManagedByWhse → Codeunit 6500.CheckWhseItemTrkgSetup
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

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 50035.AddToGlobalRecordSet → Codeunit 6500.ExistingExpirationDate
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

### Codeunit 6501.AddSelectedLotSNToDataSet

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Codeunit 6501.AddSelectedLotSNToDataSet
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | INSERT | 1 |
| Table 336 | MODIFY | 1 |
| Table 336 | READ | 4 |
| Table 336 | VALIDATE | 2 |
| Table 336 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:496` — `TempEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:497` — `TempEntrySummary.SETFILTER("Selected Quantity",'<>%1',0);`
- **exit** — IF (TempEntrySummary.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:499` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:514` — `TrackingSpecification.RESET;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:518` — `TempEntrySummary.FINDFIRST;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:519-520` — `REPEAT
        TrackingSpecification.SETRANGE("Serial No.",TempEntrySummary."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:521` — `TrackingSpecification.SETRANGE("Lot No.",TempEntrySummary."Lot No.");`
- **record_validation** — IF (TrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:523-524` — `TrackingSpecification.VALIDATE("Quantity (Base)",
            TrackingSpecification."Quantity (Base)" + TempEntrySummary."Selected Quantity");`
- **record_write** — IF (TrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:527` — `TrackingSpecification.MODIFY;`
- **record_validation** — IF (TrackingSpecification.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:542` — `TrackingSpecification.VALIDATE("Quantity (Base)",TempEntrySummary."Selected Quantity");`
- **record_write** — IF (TrackingSpecification.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:543` — `TrackingSpecification.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:548` — `TrackingSpecification.RESET;`

---

### Codeunit 6501.AdjustForDoubleEntries

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.AdjustForDoubleEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 23

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 83 | REF | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1000` — `TempGlobalAdjustEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1001` — `TempGlobalAdjustEntry.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1003` — `TempGlobalTrackingSpec.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1004` — `TempGlobalTrackingSpec.DELETEALL;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1007` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1008` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1009` — `TempGlobalReservEntry.SETRANGE("Reservation Status",TempGlobalReservEntry."Reservation Status"::Prospect);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1010` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1011` — `TempGlobalReservEntry.SETRANGE("Source Subtype",5,6);`
- **exit** — IF (TempGlobalReservEntry.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1013` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1015` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1016` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1017` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1018` — `TempGlobalReservEntry.SETRANGE("Source Subtype",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1025` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1026` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1027` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Prod. Order Component");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1028` — `TempGlobalReservEntry.SETRANGE("Source Subtype",3);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1035` — `TempGlobalReservEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1036` — `TempGlobalReservEntry.SETCURRENTKEY("Source ID","Source Ref. No.","Source Type","Source Subtype","Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1037` — `TempGlobalReservEntry.SETRANGE("Reservation Status",TempGlobalReservEntry."Reservation Status"::Prospect);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1038` — `TempGlobalReservEntry.SETRANGE("Source Type",DATABASE::"Item Journal Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1039` — `TempGlobalReservEntry.SETRANGE("Source Subtype",5,6);`

---

### Codeunit 6501.RefreshBinContent

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.SetCurrentBinAndItemTrkgCode → Codeunit 6501.RefreshBinContent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:835` — `TempEntrySummary.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:842` — `TempEntrySummary.MODIFY;`

---

### Codeunit 6501.TransferItemLedgToTempRec

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.TransferItemLedgToTempRec
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 2 |
| Table 32 | REF | 1 |

---

### Codeunit 6501.TransferReservEntryToTempRec

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.TransferReservEntryToTempRec
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |

---

### Codeunit 6501.UpdateCurrentPendingQty

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.UpdateCurrentPendingQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:656` — `TempGlobalChangedEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:657` — `TempGlobalChangedEntrySummary.SETCURRENTKEY("Lot No.","Serial No.");`

---

### Page 6500.AutoSelectLotSerialNo

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Page 6500.AutoSelectLotSerialNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6500.GetSelected

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Page 6500.GetSelected
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 338 | DELETEALL | 1 |
| Table 338 | INSERT | 1 |
| Table 338 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6500.txt:247` — `EntrySummary.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6500.txt:248` — `EntrySummary.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6500.txt:253` — `EntrySummary.INSERT;`

---

### Page 6500.SetCurrentBinAndItemTrkgCode

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Page 6500.SetCurrentBinAndItemTrkgCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6500.SetMaxQuantity

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Page 6500.SetMaxQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6500.SetSelectionMode

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Page 6500.SetSelectionMode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 6500.SetSources

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Page 6500.SetSources
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 2 |
| Table 338 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6500.txt:183` — `TempReservEntry.RESET;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6500.txt:184` — `TempReservEntry.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6500.txt:188` — `TempReservEntry.INSERT;`

---

### Page 6510.NextEntryNo

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SetSource → Page 6510.AddToGlobalRecordSet → Page 6510.NextEntryNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page6510.txt:1226` — `EXIT(LastEntryNo);`

---

### Table 14.RequirePicking

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6500.ItemTrkgIsManagedByWhse → Table 14.RequirePicking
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

- Depth: 4
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6500.ItemTrkgIsManagedByWhse → Table 14.RequirePutaway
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

### Codeunit 6500.GetLotSNDataSet

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 50035.AddToGlobalRecordSet → Codeunit 6500.ExistingExpirationDate → Codeunit 6500.GetLotSNDataSet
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

### Codeunit 6501.AutoSelectLotSerialNo

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Page 6500.AutoSelectLotSerialNo → Codeunit 6501.AutoSelectLotSerialNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (SelectQty = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:465` — `EXIT;`
- **record_write** — IF (AvailableQty > 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:477` — `TempEntrySummary.MODIFY;`

---

### Codeunit 6501.CreateEntrySummary

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.TransferItemLedgToTempRec → Codeunit 6501.CreateEntrySummary
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6501.FindLastGlobalEntrySummary

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.UpdateCurrentPendingQty → Codeunit 6501.FindLastGlobalEntrySummary
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 338 | READ | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1261` — `GlobalChangedEntrySummary.SETRANGE("Lot No.",GlobalChangedEntrySummary."Lot No.");`

---

### Codeunit 6501.InsertAdjustmentEntries

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.AdjustForDoubleEntries → Codeunit 6501.InsertAdjustmentEntries
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1167` — `TempGlobalAdjustEntry.RESET;`
- **exit** — IF (NOT TempGlobalAdjustEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1169` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1174` — `TempGlobalReservEntry.INSERT;`

---

### Codeunit 6501.RelateJnlLineToTempTrkgSpec

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.AdjustForDoubleEntries → Codeunit 6501.RelateJnlLineToTempTrkgSpec
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | MODIFY | 1 |
| Table 83 | READ | 1 |
| Table 83 | REF | 1 |
| Table 337 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1081` — `ReservEntry.TESTFIELD("Reservation Status",ReservEntry."Reservation Status"::Prospect);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1082` — `ReservEntry.TESTFIELD("Source Type",DATABASE::"Item Journal Line");`
- **record_validation** — IF (NOT (ReservEntry."Source Subtype" IN [5,6])) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1084` — `ReservEntry.FIELDERROR("Source Subtype");`
- **exit** — IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",
           ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1089` — `EXIT;`
- **exit** — IF ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production) OR
         (ItemJnlLine."Order No." = '') OR
         (ItemJnlLine."Order Line No." = 0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1095` — `EXIT;`
- **record_write** — IF (FindRelatedParentTrkgSpec(ItemJnlLine,TempTrackingSpecification,
           ReservEntry."Serial No.",ReservEntry."Lot No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1107` — `ReservEntry.MODIFY;`
- **record_write** — IF (FindRelatedParentTrkgSpec(ItemJnlLine,TempTrackingSpecification,
           ReservEntry."Serial No.",ReservEntry."Lot No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1118` — `TempTrackingSpecification.MODIFY;`

---

### Codeunit 6501.SumUpTempTrkgSpec

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.AdjustForDoubleEntries → Codeunit 6501.SumUpTempTrkgSpec
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1054` — `TempTrackingSpecification.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1055` — `TempTrackingSpecification.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1056` — `TempTrackingSpecification.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1057` — `TempTrackingSpecification.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1058` — `TempTrackingSpecification.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1059` — `TempTrackingSpecification.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1060` — `TempTrackingSpecification.SETRANGE("Serial No.",ReservEntry."Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1061` — `TempTrackingSpecification.SETRANGE("Lot No.",ReservEntry."Lot No.");`
- **record_write** — IF (TempTrackingSpecification.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1064` — `TempTrackingSpecification.MODIFY;`
- **record_write** — IF (TempTrackingSpecification.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:1069` — `TempTrackingSpecification.INSERT;`

---

### Codeunit 6501.TransferExpDateFromSummary

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Codeunit 6501.AddSelectedLotSNToDataSet → Codeunit 6501.TransferExpDateFromSummary
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6501.UpdateBinContent

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.SetCurrentBinAndItemTrkgCode → Codeunit 6501.RefreshBinContent → Codeunit 6501.UpdateBinContent
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 7312 | READ | 8 |

**Source-level effects by branch**

- **exit** — IF (CurrBinCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:809` — `EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:810` — `CurrItemTrackingCode.TESTFIELD(Code);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:811` — `WarehouseEntry.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:812-814` — `WarehouseEntry.SETCURRENTKEY(
        "Item No.","Bin Code","Location Code","Variant Code",
        "Unit of Measure Code","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:815` — `WarehouseEntry.SETRANGE("Item No.",TempGlobalReservEntry."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:816` — `WarehouseEntry.SETRANGE("Bin Code",CurrBinCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:817` — `WarehouseEntry.SETRANGE("Location Code",TempGlobalReservEntry."Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:818` — `WarehouseEntry.SETRANGE("Variant Code",TempGlobalReservEntry."Variant Code");`
- **record_filter** — IF (CurrItemTrackingCode."SN Warehouse Tracking") THEN → IF (TempEntrySummary."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:821` — `WarehouseEntry.SETRANGE("Serial No.",TempEntrySummary."Serial No.");`
- **record_filter** — IF (CurrItemTrackingCode."Lot Warehouse Tracking") THEN → IF (TempEntrySummary."Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:824` — `WarehouseEntry.SETRANGE("Lot No.",TempEntrySummary."Lot No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:825` — `WarehouseEntry.CALCSUMS("Qty. (Base)");`

---

### Codeunit 6501.UpdateLotSNDataSetWithChange

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Codeunit 6501.AddSelectedLotSNToDataSet → Codeunit 6501.UpdateLotSNDataSetWithChange
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((TempItemTrackLineChanged."Serial No." = '') AND (TempItemTrackLineChanged."Lot No." = '')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:605` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:607` — `TempGlobalChangedEntrySummary.GET(LastEntryNo);`

---

### Codeunit 6501.UpdateTempSummaryWithChange

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 6501.RetrieveLookupData → Codeunit 6501.UpdateCurrentPendingQty → Codeunit 6501.UpdateTempSummaryWithChange
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 336 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:676` — `TempGlobalEntrySummary.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:680` — `TempGlobalEntrySummary.SETCURRENTKEY("Lot No.","Serial No.");`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:682` — `TempGlobalEntrySummary.SETRANGE("Serial No.",ChangedEntrySummary."Serial No.");`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:683` — `TempGlobalEntrySummary.SETRANGE("Lot No.",ChangedEntrySummary."Lot No.");`
- **record_write** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF (TempGlobalEntrySummary.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:688` — `TempGlobalEntrySummary.MODIFY;`
- **record_write** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF (TempGlobalEntrySummary.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:696` — `TempGlobalEntrySummary.INSERT;`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:700` — `TempGlobalEntrySummary.SETFILTER("Serial No.",'<>%1','');`
- **record_filter** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:701` — `TempGlobalEntrySummary.SETRANGE("Lot No.",ChangedEntrySummary."Lot No.");`
- **record_calculation** — IF (ChangedEntrySummary."Serial No." <> '') THEN → IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:702` — `TempGlobalEntrySummary.CALCSUMS("Current Pending Quantity","Current Requested Quantity");`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:709` — `TempGlobalEntrySummary.SETRANGE("Serial No.",'');`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:710` — `TempGlobalEntrySummary.SETRANGE("Lot No.",ChangedEntrySummary."Lot No.");`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (ChangedEntrySummary."Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:713` — `TempGlobalEntrySummary.SETRANGE("Table ID",0)`
- **record_filter** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (ChangedEntrySummary."Serial No." <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:715` — `TempGlobalEntrySummary.SETFILTER("Table ID",'<>%1',0);`
- **record_write** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (TempGlobalEntrySummary.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:726` — `TempGlobalEntrySummary.MODIFY;`
- **record_write** — IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) THEN → IF (TempGlobalEntrySummary.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6501.txt:738` — `TempGlobalEntrySummary.INSERT;`

---

### Codeunit 6520.SpecificTracking

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Codeunit 50035.SetSource → Codeunit 50035.AddToGlobalRecordSet → Codeunit 6500.ExistingExpirationDate → Codeunit 6520.SpecificTracking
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

### Page 6500.UpdateSelectedQuantity

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Page 6500.SetSources → Page 6500.UpdateSelectedQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (NOT "Selected QuantityVisible") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page6500.txt:237` — `EXIT;`

---

### Table 336.IsReclass

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Codeunit 6501.AddSelectedLotSNToDataSet → Table 336.IsReclass
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 83 | REF | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table336.txt:385` — `EXIT(("Source Type" = DATABASE::"Item Journal Line") AND ("Source Subtype" = 4));`

---

### Table 338.HasQuantity

- Depth: 5
- Call path: Codeunit 5706.AddLotNo → Codeunit 99000836.CallItemTrackingHSL → Page 6510.SelectEntries → Codeunit 6501.SelectMultipleLotSerialNo → Page 6500.SetSources → Table 338.HasQuantity
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table338.txt:94-98` — `EXIT(("Total Quantity" <> 0) OR
        ("Qty. Alloc. in Warehouse" <> 0) OR
        ("Total Requested Quantity" <> 0) OR
        ("Current Pending Quantity" <> 0) OR
        ("Double-entry Adjustment" <> 0));`

---

## 4. Condition-to-data lineage

### Codeunit 5706.AddLotNo

IF condition: TrnfLineRec.FIND('-')
- Source: Codeunit5706.txt:253
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry2.FINDLAST
- Source: Codeunit5706.txt:272
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrnfLineRec.FIND('-')) = True
    - Unresolved incoming values: ReservEntry2.FINDLAST
  - Incoming path 2: IF (TrnfLineRec.FIND('-')) = False
    - Unresolved incoming values: ReservEntry2.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgEntry.FIND('-')
- Source: Codeunit5706.txt:282
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrnfLineRec.FIND('-')) = True -> IF (ReservEntry2.FINDLAST) = True
  - Incoming path 2: IF (TrnfLineRec.FIND('-')) = False -> IF (ReservEntry2.FINDLAST) = True
  - Incoming path 3: IF (TrnfLineRec.FIND('-')) = True -> IF (ReservEntry2.FINDLAST) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (tempQty[2] > 0)
- Source: Codeunit5706.txt:286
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
- Source: Codeunit5706.txt:288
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
- Source: Codeunit5706.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemJournalLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)
- Source: Codeunit5706.txt:88
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJournalLine.FINDFIRST) = True
  - Incoming path 2: IF (ItemJournalLine.FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationRec.Ownership
- Source: Codeunit5706.txt:92
- Table field references:
  - LocationRec -> Table 14 (Location).Ownership [Field 50035, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True
    - Unresolved incoming values: LocationRec.Ownership
  - Incoming path 2: IF (ItemJournalLine.FINDFIRST) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True
    - Unresolved incoming values: LocationRec.Ownership
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "From Location Ownership" = ''
- Source: Codeunit5706.txt:93
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True
  - Incoming path 2: IF (ItemJournalLine.FINDFIRST) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine.FIND('-')
- Source: Codeunit5706.txt:98
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True
  - Incoming path 2: IF (ItemJournalLine.FINDFIRST) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")
- Source: Codeunit5706.txt:107
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True
  - Incoming path 2: IF (ItemJournalLine.FINDFIRST) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True
  - Incoming path 3: IF (ItemJournalLine.FINDFIRST) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = False
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LocationRec.Ownership
- Source: Codeunit5706.txt:111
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
- Source: Codeunit5706.txt:112
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True
  - Incoming path 2: IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True
  - Incoming path 3: IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::Loan)) = True -> IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine.FIND('-')
- Source: Codeunit5706.txt:117
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True
  - Incoming path 2: IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True
  - Incoming path 3: IF (LocationRec.Ownership) = True -> IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine.FIND('-')
- Source: Codeunit5706.txt:128
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True
  - Incoming path 2: IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True
  - Incoming path 3: IF ("From Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = False -> IF (("Transfer Type" = "Transfer Type"::Transfer) OR ("Transfer Type" = "Transfer Type"::"Return Loan")) = True -> IF (LocationRec.Ownership) = True -> IF ("To Location Ownership" = '') = True -> IF (TransLine.FIND('-')) = True
  - 47 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransLine."Quantity Received" < TransLine.Quantity) AND                (DefaultNumber = 0)
- Source: Codeunit5706.txt:134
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
- Source: Codeunit5706.txt:140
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
- Source: Codeunit5706.txt:143
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan"
- Source: Codeunit5706.txt:157
- Table field references:
  - TransHeader -> Table 5740 (Transfer Header).Transfer Type [Field 50014, Option]
- Option member: Transfer Type::Return Loan - resolved; allowed values: Transfer, Loan, Return Loan
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (DefaultNumber = 0) = False -> CASE  -> CASE Selection IN (1)
    - Unresolved incoming values: TransHeader."Transfer Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransLine.FIND('-')
- Source: Codeunit5706.txt:161
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (DefaultNumber = 0) = False -> CASE  -> CASE Selection IN (1) -> IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec_ReservEntry.FINDFIRST
- Source: Codeunit5706.txt:173
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (DefaultNumber = 0) = False -> CASE  -> CASE Selection IN (1) -> IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") = True -> IF (TransLine.FIND('-')) = True
    - Unresolved incoming values: Rec_ReservEntry.FINDFIRST
  - Incoming path 2: CASE  -> IF (DefaultNumber = 0) = False -> CASE  -> CASE Selection IN (1) -> IF (TransHeader."Transfer Type" = TransHeader."Transfer Type"::"Return Loan") = True -> IF (TransLine.FIND('-')) = False
    - Unresolved incoming values: Rec_ReservEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransLine."Appl.-to Item Entry" = 0) AND (TransLine."Qty. to Ship" > 0) AND Bol_NeedCheck
- Source: Codeunit5706.txt:176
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
- Source: Codeunit5706.txt:197
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (DefaultNumber = 0) = True -> CASE  -> CASE 
  - Incoming path 2: CASE  -> IF (DefaultNumber = 0) = True -> CASE  -> CASE 
  - Incoming path 3: CASE  -> IF (DefaultNumber = 0) = True -> CASE  -> CASE 
  - 120 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TransHeader."Transfer Type" = TransHeader."Transfer Type"::Loan)
- Source: Codeunit5706.txt:227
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
- Source: Codeunit5706.txt:228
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
- Source: Codeunit50035.txt:1621
- Assignment provenance: path_specific; symbolic only, not evaluated
    - MaxQuantity := UndefinedQtyArray[1] (source line 1620)
      - Upstream UndefinedQtyArray has no tracked assignment on this path
    - Unresolved incoming values: CurrentSignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Codeunit50035.txt:1626
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaxQuantity * CurrentSignFactor > 0) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (MaxQuantity * CurrentSignFactor > 0) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineInsert.GET("Entry No.")
- Source: Codeunit50035.txt:1633
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaxQuantity * CurrentSignFactor > 0) = True -> IF (FINDSET) = True
  - Incoming path 2: IF (MaxQuantity * CurrentSignFactor > 0) = False -> IF (FINDSET) = True
  - Incoming path 3: IF (MaxQuantity * CurrentSignFactor > 0) = True -> IF (FINDSET) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SetSource

IF condition: ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecification."Source Subtype") AND NOT (FormRunMode = FormRunMode::"Drop Shipment")
- Source: Codeunit50035.txt:120
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", TrackingSpecification."Source Subtype", FormRunMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABASE::"Item Journal Line",           DATABASE::"Job Journal Line",           //DATABASE::"BOM Journal Line",           //DATABASE::"Kit BOM Jou…
- Source: Codeunit50035.txt:127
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
- Source: Codeunit50035.txt:141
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
- Source: Codeunit50035.txt:160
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
- Source: Codeunit50035.txt:162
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
- Source: Codeunit50035.txt:182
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
- Source: Codeunit50035.txt:209
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - Incoming path 2: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - Incoming path 3: IF (ItemTrackingMgt.IsOrderNetworkEntity(TrackingSpecification."Source Type",         TrackingSpecifica…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Whse. Shipment No." <> ''
- Source: Codeunit50035.txt:211
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - Incoming path 2: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - Incoming path 3: IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = False -> IF ((TrackingSpecification."Source Type" IN           [DATABASE::"Item Ledger Entry",           DATABAS…) = True -> IF (FormRunMode = FormRunMode::"Combined Ship/Rcpt") = True -> IF (ItemTrackingMgt.ItemTrkgIsManagedByWhse(         TrackingSpecification."Source Type",         Track…) = True -> IF (CurrentSignFactor < 0) = True -> IF ("Whse. Shipment View") = True
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (FormRunMode <> FormRunMode::Transfer) AND          (TrackingSpecification."Source Subtype" = 1)
- Source: Codeunit50035.txt:220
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
- Source: Codeunit50035.txt:247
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
- Source: Codeunit50035.txt:254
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
- Source: Codeunit50035.txt:258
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
- Source: Codeunit50035.txt:259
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
- Source: Codeunit50035.txt:263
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
- Source: Codeunit50035.txt:270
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
- Source: Codeunit99000836.txt:527
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.SelectEntries

IF condition: MaxQuantity * CurrentSignFactor > 0
- Source: Page6510.txt:2171
- Assignment provenance: path_specific; symbolic only, not evaluated
    - MaxQuantity := UndefinedQtyArray[1] (source line 2170)
      - Upstream UndefinedQtyArray has no tracked assignment on this path
    - Unresolved incoming values: CurrentSignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Page6510.txt:2176
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (MaxQuantity * CurrentSignFactor > 0) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (MaxQuantity * CurrentSignFactor > 0) = False
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempItemTrackLineInsert.GET("Entry No.")
- Source: Page6510.txt:2183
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

### Codeunit 50035.AddReservEntriesToTempRecSet

IF condition: ReservEntry.FINDSET
- Source: Codeunit50035.txt:322
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')
- Source: Codeunit50035.txt:328
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: ReservEntry."Lot No.", ReservEntry."Serial No."
  - Incoming path 2: IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: ReservEntry."Lot No.", ReservEntry."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SwapSign
- Source: Codeunit50035.txt:332
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True
    - Unresolved incoming values: SwapSign
  - Incoming path 2: IF (ReservEntry.FINDSET) = False -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True
    - Unresolved incoming values: SwapSign
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Color <> 0
- Source: Codeunit50035.txt:334
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True -> IF (SwapSign) = True
    - Unresolved incoming values: Color
  - Incoming path 2: IF (ReservEntry.FINDSET) = False -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True -> IF (SwapSign) = True
    - Unresolved incoming values: Color
  - Incoming path 3: IF (ReservEntry.FINDSET) = True -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True -> IF (SwapSign) = False
    - Unresolved incoming values: Color
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.AddToGlobalRecordSet

IF condition: TempTrackingSpecification.FIND('-')
- Source: Codeunit50035.txt:356
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExpDate <> 0D
- Source: Codeunit50035.txt:378
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FIND('-')) = True
    - ExpDate := ItemTrackingMgt.ExistingExpirationDate(             "Item No.","Variant Code",             "Lot No.","Serial No.",FALSE,EntriesExist) (source line 374)
      - Upstream EntriesExist has no tracked assignment on this path
  - Incoming path 2: IF (TempTrackingSpecification.FIND('-')) = False
    - ExpDate := ItemTrackingMgt.ExistingExpirationDate(             "Item No.","Variant Code",             "Lot No.","Serial No.",FALSE,EntriesExist) (source line 374)
      - Upstream EntriesExist has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Buffer Status" = 0
- Source: Codeunit50035.txt:384
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FIND('-')) = True -> IF (ExpDate <> 0D) = True
  - Incoming path 2: IF (TempTrackingSpecification.FIND('-')) = False -> IF (ExpDate <> 0D) = True
  - Incoming path 3: IF (TempTrackingSpecification.FIND('-')) = True -> IF (ExpDate <> 0D) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.CollectPostedOutputEntries

IF condition: TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line"
- Source: Codeunit50035.txt:1116
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecification."Source Subtype" = 3)
- Source: Codeunit50035.txt:1119
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = False
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderRoutingLine.FIND('+')
- Source: Codeunit50035.txt:1125
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = False -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.CollectPostedTransferEntries

IF condition: TrackingSpecification."Source Type" <> DATABASE::"Transfer Line"
- Source: Codeunit50035.txt:1074
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TrackingSpecification."Source Subtype"
- Source: Codeunit50035.txt:1081
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemEntryRelation.FIND('-')
- Source: Codeunit50035.txt:1092
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" IN (0)
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" IN (1)
  - Incoming path 3: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" unmatched
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit50035.txt:450
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.Code <> Item."Item Tracking Code"
- Source: Codeunit50035.txt:453
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Code [Field 1, Code10]
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.SetFilters

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (TrackingSpecification."Source Subtype" = 1)
- Source: Codeunit50035.txt:468
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 50035.UpdateUndefinedQty

IF condition: ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")
- Source: Codeunit50035.txt:515
- Table field references:
  - TotalItemTrackingLine -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SourceQuantityArray[2]) < ABS(TotalItemTrackingLine."Qty. to Handle (Base)")
- Source: Codeunit50035.txt:523
- Table field references:
  - TotalItemTrackingLine -> Table 336 (Tracking Specification).Qty. to Handle (Base) [Field 50, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = True
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Handle (Base)"
  - Incoming path 2: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = False
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Handle (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(SourceQuantityArray[3]) < ABS(TotalItemTrackingLine."Qty. to Invoice (Base)")
- Source: Codeunit50035.txt:528
- Table field references:
  - TotalItemTrackingLine -> Table 336 (Tracking Specification).Qty. to Invoice (Base) [Field 51, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = True -> IF (ABS(SourceQuantityArray[2]) < ABS(TotalItemTrackingLine."Qty. to Handle (Base)")) = True
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Invoice (Base)"
  - Incoming path 2: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = False -> IF (ABS(SourceQuantityArray[2]) < ABS(TotalItemTrackingLine."Qty. to Handle (Base)")) = True
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Invoice (Base)"
  - Incoming path 3: IF (ABS(SourceQuantityArray[1]) < ABS(TotalItemTrackingLine."Quantity (Base)")) = True -> IF (ABS(SourceQuantityArray[2]) < ABS(TotalItemTrackingLine."Qty. to Handle (Base)")) = False
    - Unresolved incoming values: SourceQuantityArray, TotalItemTrackingLine."Qty. to Invoice (Base)"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6500.IsOrderNetworkEntity

CASE condition: Type
- Source: Codeunit6500.txt:1020
- Assignment provenance: no tracked prior explicit assignment found.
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

### Codeunit 6501.RetrieveLookupData

IF condition: ReservEntry.FINDLAST
- Source: Codeunit6501.txt:291
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FullDataSet
- Source: Codeunit6501.txt:308
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDLAST) = True
    - Unresolved incoming values: FullDataSet
  - Incoming path 2: IF (ReservEntry.FINDLAST) = False
    - Unresolved incoming values: FullDataSet
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.FIND('-')
- Source: Codeunit6501.txt:312
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDLAST) = True -> IF (FullDataSet) = False
  - Incoming path 2: IF (ReservEntry.FINDLAST) = False -> IF (FullDataSet) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.SelectMultipleLotSerialNo

IF condition: NOT FullGlobalDataSetExists
- Source: Codeunit6501.txt:173
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FullGlobalDataSetExists
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentSignFactor > 0
- Source: Codeunit6501.txt:180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FullGlobalDataSetExists) = True
    - Unresolved incoming values: CurrentSignFactor
  - Incoming path 2: IF (NOT FullGlobalDataSetExists) = False
    - Unresolved incoming values: CurrentSignFactor
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalEntrySummary.ISEMPTY
- Source: Codeunit6501.txt:186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FullGlobalDataSetExists) = True -> IF (CurrentSignFactor > 0) = True
    - Unresolved incoming values: TempGlobalEntrySummary.ISEMPTY
  - Incoming path 2: IF (NOT FullGlobalDataSetExists) = False -> IF (CurrentSignFactor > 0) = True
    - Unresolved incoming values: TempGlobalEntrySummary.ISEMPTY
  - Incoming path 3: IF (NOT FullGlobalDataSetExists) = True -> IF (CurrentSignFactor > 0) = False
    - Unresolved incoming values: TempGlobalEntrySummary.ISEMPTY
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT (ItemTrackingSummaryForm.RUNMODAL = ACTION::LookupOK)
- Source: Codeunit6501.txt:205
- Table field references:
  - ItemTrackingSummaryForm.RUNMODAL: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FullGlobalDataSetExists) = True -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalEntrySummary.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingSummaryForm.RUNMODAL, ACTION
  - Incoming path 2: IF (NOT FullGlobalDataSetExists) = False -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalEntrySummary.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingSummaryForm.RUNMODAL, ACTION
  - Incoming path 3: IF (NOT FullGlobalDataSetExists) = True -> IF (CurrentSignFactor > 0) = False -> IF (TempGlobalEntrySummary.ISEMPTY) = True
    - Unresolved incoming values: ItemTrackingSummaryForm.RUNMODAL, ACTION
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempEntrySummary.ISEMPTY
- Source: Codeunit6501.txt:208
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FullGlobalDataSetExists) = True -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalEntrySummary.ISEMPTY) = True -> IF (NOT (ItemTrackingSummaryForm.RUNMODAL = ACTION::LookupOK)) = True
    - Unresolved incoming values: TempEntrySummary.ISEMPTY
  - Incoming path 2: IF (NOT FullGlobalDataSetExists) = False -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalEntrySummary.ISEMPTY) = True -> IF (NOT (ItemTrackingSummaryForm.RUNMODAL = ACTION::LookupOK)) = True
    - Unresolved incoming values: TempEntrySummary.ISEMPTY
  - Incoming path 3: IF (NOT FullGlobalDataSetExists) = True -> IF (CurrentSignFactor > 0) = False -> IF (TempGlobalEntrySummary.ISEMPTY) = True -> IF (NOT (ItemTrackingSummaryForm.RUNMODAL = ACTION::LookupOK)) = True
    - Unresolved incoming values: TempEntrySummary.ISEMPTY
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrentSignFactor > 0
- Source: Codeunit6501.txt:212
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FullGlobalDataSetExists) = True -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalEntrySummary.ISEMPTY) = True -> IF (NOT (ItemTrackingSummaryForm.RUNMODAL = ACTION::LookupOK)) = True -> IF (TempEntrySummary.ISEMPTY) = True
    - Unresolved incoming values: CurrentSignFactor
  - Incoming path 2: IF (NOT FullGlobalDataSetExists) = False -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalEntrySummary.ISEMPTY) = True -> IF (NOT (ItemTrackingSummaryForm.RUNMODAL = ACTION::LookupOK)) = True -> IF (TempEntrySummary.ISEMPTY) = True
    - Unresolved incoming values: CurrentSignFactor
  - Incoming path 3: IF (NOT FullGlobalDataSetExists) = True -> IF (CurrentSignFactor > 0) = False -> IF (TempGlobalEntrySummary.ISEMPTY) = True -> IF (NOT (ItemTrackingSummaryForm.RUNMODAL = ACTION::LookupOK)) = True -> IF (TempEntrySummary.ISEMPTY) = True
    - Unresolved incoming values: CurrentSignFactor
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempEntrySummary.FIND('-')
- Source: Codeunit6501.txt:213
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FullGlobalDataSetExists) = True -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalEntrySummary.ISEMPTY) = True -> IF (NOT (ItemTrackingSummaryForm.RUNMODAL = ACTION::LookupOK)) = True -> IF (TempEntrySummary.ISEMPTY) = True -> IF (CurrentSignFactor > 0) = True
  - Incoming path 2: IF (NOT FullGlobalDataSetExists) = False -> IF (CurrentSignFactor > 0) = True -> IF (TempGlobalEntrySummary.ISEMPTY) = True -> IF (NOT (ItemTrackingSummaryForm.RUNMODAL = ACTION::LookupOK)) = True -> IF (TempEntrySummary.ISEMPTY) = True -> IF (CurrentSignFactor > 0) = True
  - Incoming path 3: IF (NOT FullGlobalDataSetExists) = True -> IF (CurrentSignFactor > 0) = False -> IF (TempGlobalEntrySummary.ISEMPTY) = True -> IF (NOT (ItemTrackingSummaryForm.RUNMODAL = ACTION::LookupOK)) = True -> IF (TempEntrySummary.ISEMPTY) = True -> IF (CurrentSignFactor > 0) = True
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.SetCurrentBinAndItemTrkgCode

IF condition: xBinCode <> BinCode
- Source: Codeunit6501.txt:799
- Assignment provenance: path_specific; symbolic only, not evaluated
    - xBinCode := CurrBinCode (source line 795)
      - Depends on CurrBinCode assigned BinCode at line 796
    - Unresolved incoming values: BinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PartialGlobalDataSetExists
- Source: Codeunit6501.txt:800
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (xBinCode <> BinCode) = True
    - Unresolved incoming values: PartialGlobalDataSetExists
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

### Page 6510.AddReservEntriesToTempRecSet

IF condition: ReservEntry.FINDSET
- Source: Page6510.txt:953
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')
- Source: Page6510.txt:959
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: ReservEntry."Lot No.", ReservEntry."Serial No."
  - Incoming path 2: IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: ReservEntry."Lot No.", ReservEntry."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SwapSign
- Source: Page6510.txt:963
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True
    - Unresolved incoming values: SwapSign
  - Incoming path 2: IF (ReservEntry.FINDSET) = False -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True
    - Unresolved incoming values: SwapSign
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Color <> 0
- Source: Page6510.txt:965
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True -> IF (SwapSign) = True
    - Unresolved incoming values: Color
  - Incoming path 2: IF (ReservEntry.FINDSET) = False -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True -> IF (SwapSign) = True
    - Unresolved incoming values: Color
  - Incoming path 3: IF (ReservEntry.FINDSET) = True -> IF ((ReservEntry."Lot No." <> '') OR (ReservEntry."Serial No." <> '')) = True -> IF (SwapSign) = False
    - Unresolved incoming values: Color
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.AddToGlobalRecordSet

IF condition: TempTrackingSpecification.FIND('-')
- Source: Page6510.txt:985
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification."Quantity (Base)" <> 0
- Source: Page6510.txt:991
- Table field references:
  - TempTrackingSpecification -> Table 336 (Tracking Specification).Quantity (Base) [Field 4, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FIND('-')) = True
    - Unresolved incoming values: TempTrackingSpecification."Quantity (Base)"
  - Incoming path 2: IF (TempTrackingSpecification.FIND('-')) = False
    - Unresolved incoming values: TempTrackingSpecification."Quantity (Base)"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExpDate <> 0D
- Source: Page6510.txt:1008
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FIND('-')) = True -> IF (TempTrackingSpecification."Quantity (Base)" <> 0) = True
    - ExpDate := ItemTrackingMgt.ExistingExpirationDate(                 "Item No.","Variant Code",                 "Lot No.","Serial No.",FALSE,EntriesExist) (source line 1004)
      - Upstream EntriesExist has no tracked assignment on this path
  - Incoming path 2: IF (TempTrackingSpecification.FIND('-')) = False -> IF (TempTrackingSpecification."Quantity (Base)" <> 0) = True
    - ExpDate := ItemTrackingMgt.ExistingExpirationDate(                 "Item No.","Variant Code",                 "Lot No.","Serial No.",FALSE,EntriesExist) (source line 1004)
      - Upstream EntriesExist has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Buffer Status" = 0
- Source: Page6510.txt:1015
- Table field references:
  - Rec -> Table 336 (Tracking Specification).Buffer Status [Field 70, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FIND('-')) = True -> IF (TempTrackingSpecification."Quantity (Base)" <> 0) = True -> IF (ExpDate <> 0D) = True
  - Incoming path 2: IF (TempTrackingSpecification.FIND('-')) = False -> IF (TempTrackingSpecification."Quantity (Base)" <> 0) = True -> IF (ExpDate <> 0D) = True
  - Incoming path 3: IF (TempTrackingSpecification.FIND('-')) = True -> IF (TempTrackingSpecification."Quantity (Base)" <> 0) = True -> IF (ExpDate <> 0D) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.CollectPostedAssemblyEntries

IF condition: (TrackingSpecification."Source Type" <> DATABASE::"Assembly Line") AND          (TrackingSpecification."Source Type" <> DATABASE::"Assembly Header")
- Source: Page6510.txt:1716
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification."Source Type" = DATABASE::"Assembly Line"
- Source: Page6510.txt:1724
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TrackingSpecification."Source Type" <> DATABASE::"Assembly Line") AND          (TrackingSpecificat…) = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
  - Incoming path 2: IF ((TrackingSpecification."Source Type" <> DATABASE::"Assembly Line") AND          (TrackingSpecificat…) = False
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemEntryRelation.FIND('-')
- Source: Page6510.txt:1729
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((TrackingSpecification."Source Type" <> DATABASE::"Assembly Line") AND          (TrackingSpecificat…) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Assembly Line") = True
  - Incoming path 2: IF ((TrackingSpecification."Source Type" <> DATABASE::"Assembly Line") AND          (TrackingSpecificat…) = False -> IF (TrackingSpecification."Source Type" = DATABASE::"Assembly Line") = True
  - Incoming path 3: IF ((TrackingSpecification."Source Type" <> DATABASE::"Assembly Line") AND          (TrackingSpecificat…) = True -> IF (TrackingSpecification."Source Type" = DATABASE::"Assembly Line") = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.CollectPostedOutputEntries

IF condition: TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line"
- Source: Page6510.txt:1753
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecification."Source Subtype" = 3)
- Source: Page6510.txt:1756
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = True
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = False
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderRoutingLine.FINDLAST
- Source: Page6510.txt:1762
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True
    - Unresolved incoming values: ProdOrderRoutingLine.FINDLAST
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = False -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True
    - Unresolved incoming values: ProdOrderRoutingLine.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemLedgerEntry.FIND('-')
- Source: Page6510.txt:1773
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True -> IF (ProdOrderRoutingLine.FINDLAST) = True
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = False -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True -> IF (ProdOrderRoutingLine.FINDLAST) = True
  - Incoming path 3: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True -> IF (ProdOrderRoutingLine.FINDLAST) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: BackwardFlushing
- Source: Page6510.txt:1787
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True -> IF (ProdOrderRoutingLine.FINDLAST) = True -> IF (ItemLedgerEntry.FIND('-')) = True
    - BackwardFlushing := ProdOrderRoutingLine."Flushing Method" = ProdOrderRoutingLine."Flushing Method"::Backward (source line 1763)
      - Upstream ProdOrderRoutingLine."Flushing Method" has no tracked assignment on this path
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = False -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True -> IF (ProdOrderRoutingLine.FINDLAST) = True -> IF (ItemLedgerEntry.FIND('-')) = True
    - BackwardFlushing := ProdOrderRoutingLine."Flushing Method" = ProdOrderRoutingLine."Flushing Method"::Backward (source line 1763)
      - Upstream ProdOrderRoutingLine."Flushing Method" has no tracked assignment on this path
  - Incoming path 3: IF (TrackingSpecification."Source Type" <> DATABASE::"Prod. Order Line") = True -> IF ((TrackingSpecification."Source Type" = DATABASE::"Prod. Order Line") AND          (TrackingSpecific…) = True -> IF (ProdOrderRoutingLine.FINDLAST) = False -> IF (ItemLedgerEntry.FIND('-')) = True
    - Unresolved incoming values: BackwardFlushing
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.CollectPostedTransferEntries

IF condition: TrackingSpecification."Source Type" <> DATABASE::"Transfer Line"
- Source: Page6510.txt:1679
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TrackingSpecification."Source Subtype"
- Source: Page6510.txt:1686
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemEntryRelation.FIND('-')
- Source: Page6510.txt:1693
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" IN (0)
  - Incoming path 2: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" IN (1)
  - Incoming path 3: IF (TrackingSpecification."Source Type" <> DATABASE::"Transfer Line") = True -> CASE TrackingSpecification."Source Subtype" unmatched
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.GetItem

IF condition: Item."No." <> ItemNo
- Source: Page6510.txt:1078
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ItemTrackingCode.Code <> Item."Item Tracking Code"
- Source: Page6510.txt:1081
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).Code [Field 1, Code10]
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Item."No." <> ItemNo) = True
    - Unresolved incoming values: ItemTrackingCode.Code, Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.SetControls

CASE condition: Controls
- Source: Page6510.txt:1029
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6510.SetFilters

IF condition: (TrackingSpecification."Source Type" = DATABASE::"Transfer Line") AND          (TrackingSpecification."Source Subtype" = 1)
- Source: Page6510.txt:1094
- Table field references:
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Type [Field 10, Integer]
  - TrackingSpecification -> Table 336 (Tracking Specification).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TrackingSpecification."Source Type", DATABASE, TrackingSpecification."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.TextCaption

CASE condition: "Source Type"
- Source: Table337.txt:179
- Assignment provenance: no tracked prior explicit assignment found.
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

### Codeunit 6501.AddSelectedLotSNToDataSet

IF condition: TempEntrySummary.ISEMPTY
- Source: Codeunit6501.txt:498
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempEntrySummary.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.FINDLAST
- Source: Codeunit6501.txt:515
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempEntrySummary.ISEMPTY) = True
    - Unresolved incoming values: TrackingSpecification.FINDLAST
  - Incoming path 2: IF (TempEntrySummary.ISEMPTY) = False
    - Unresolved incoming values: TrackingSpecification.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.FINDFIRST
- Source: Codeunit6501.txt:522
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempEntrySummary.ISEMPTY) = True -> IF (TrackingSpecification.FINDLAST) = True
    - Unresolved incoming values: TrackingSpecification.FINDFIRST
  - Incoming path 2: IF (TempEntrySummary.ISEMPTY) = False -> IF (TrackingSpecification.FINDLAST) = True
    - Unresolved incoming values: TrackingSpecification.FINDFIRST
  - Incoming path 3: IF (TempEntrySummary.ISEMPTY) = True -> IF (TrackingSpecification.FINDLAST) = False
    - Unresolved incoming values: TrackingSpecification.FINDFIRST
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.IsReclass
- Source: Codeunit6501.txt:537
- Table field references:
  - TrackingSpecification.IsReclass: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempEntrySummary.ISEMPTY) = True -> IF (TrackingSpecification.FINDLAST) = True -> IF (TrackingSpecification.FINDFIRST) = False
    - Unresolved incoming values: TrackingSpecification.IsReclass
  - Incoming path 2: IF (TempEntrySummary.ISEMPTY) = False -> IF (TrackingSpecification.FINDLAST) = True -> IF (TrackingSpecification.FINDFIRST) = False
    - Unresolved incoming values: TrackingSpecification.IsReclass
  - Incoming path 3: IF (TempEntrySummary.ISEMPTY) = True -> IF (TrackingSpecification.FINDLAST) = False -> IF (TrackingSpecification.FINDFIRST) = False
    - Unresolved incoming values: TrackingSpecification.IsReclass
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.AdjustForDoubleEntries

IF condition: TempGlobalReservEntry.ISEMPTY
- Source: Codeunit6501.txt:1012
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGlobalReservEntry.ISEMPTY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.FINDSET
- Source: Codeunit6501.txt:1019
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalReservEntry.ISEMPTY) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - Incoming path 2: IF (TempGlobalReservEntry.ISEMPTY) = False
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.FINDSET
- Source: Codeunit6501.txt:1029
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalReservEntry.ISEMPTY) = True -> IF (TempGlobalReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - Incoming path 2: IF (TempGlobalReservEntry.ISEMPTY) = False -> IF (TempGlobalReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - Incoming path 3: IF (TempGlobalReservEntry.ISEMPTY) = True -> IF (TempGlobalReservEntry.FINDSET) = False
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.FINDSET
- Source: Codeunit6501.txt:1041
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalReservEntry.ISEMPTY) = True -> IF (TempGlobalReservEntry.FINDSET) = True -> IF (TempGlobalReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - Incoming path 2: IF (TempGlobalReservEntry.ISEMPTY) = False -> IF (TempGlobalReservEntry.FINDSET) = True -> IF (TempGlobalReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - Incoming path 3: IF (TempGlobalReservEntry.ISEMPTY) = True -> IF (TempGlobalReservEntry.FINDSET) = False -> IF (TempGlobalReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.FINDSET
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.RefreshBinContent

IF condition: TempEntrySummary.FINDSET
- Source: Codeunit6501.txt:836
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempEntrySummary.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.TransferItemLedgToTempRec

IF condition: ItemLedgEntry.FINDSET
- Source: Codeunit6501.txt:334
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.Positive
- Source: Codeunit6501.txt:350
- Table field references:
  - TempGlobalReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.FINDSET) = True
    - TempGlobalReservEntry.Positive := ItemLedgEntry.Positive (source line 340)
      - Upstream ItemLedgEntry.Positive has no tracked assignment on this path
  - Incoming path 2: IF (ItemLedgEntry.FINDSET) = False
    - TempGlobalReservEntry.Positive := ItemLedgEntry.Positive (source line 340)
      - Upstream ItemLedgEntry.Positive has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.INSERT
- Source: Codeunit6501.txt:357
- Table field references:
  - TempGlobalReservEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ItemLedgEntry.FINDSET) = True -> IF (TempGlobalReservEntry.Positive) = True
    - Unresolved incoming values: TempGlobalReservEntry.INSERT
  - Incoming path 2: IF (ItemLedgEntry.FINDSET) = False -> IF (TempGlobalReservEntry.Positive) = True
    - Unresolved incoming values: TempGlobalReservEntry.INSERT
  - Incoming path 3: IF (ItemLedgEntry.FINDSET) = True -> IF (TempGlobalReservEntry.Positive) = False
    - Unresolved incoming values: TempGlobalReservEntry.INSERT
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.TransferReservEntryToTempRec

IF condition: ReservEntry.FINDSET
- Source: Codeunit6501.txt:365
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalReservEntry.INSERT
- Source: Codeunit6501.txt:369
- Table field references:
  - TempGlobalReservEntry.INSERT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: TempGlobalReservEntry.INSERT
  - Incoming path 2: IF (ReservEntry.FINDSET) = False
    - Unresolved incoming values: TempGlobalReservEntry.INSERT
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.UpdateCurrentPendingQty

IF condition: TempGlobalChangedEntrySummary.FINDSET
- Source: Codeunit6501.txt:658
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGlobalChangedEntrySummary.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6500.GetSelected

IF condition: FINDSET
- Source: Page6500.txt:250
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 6500.SetSources

IF condition: ReservEntry.FIND('-')
- Source: Page6500.txt:185
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntrySummary.FINDSET
- Source: Page6500.txt:194
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FIND('-')) = True
    - Unresolved incoming values: EntrySummary.FINDSET
  - Incoming path 2: IF (ReservEntry.FIND('-')) = False
    - Unresolved incoming values: EntrySummary.FINDSET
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

### Codeunit 6501.AutoSelectLotSerialNo

IF condition: SelectQty = 0
- Source: Codeunit6501.txt:464
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SelectQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempEntrySummary.FINDSET
- Source: Codeunit6501.txt:467
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SelectQty = 0) = True
    - Unresolved incoming values: TempEntrySummary.FINDSET
  - Incoming path 2: IF (SelectQty = 0) = False
    - Unresolved incoming values: TempEntrySummary.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailableQty > 0
- Source: Codeunit6501.txt:474
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SelectQty = 0) = True -> IF (TempEntrySummary.FINDSET) = True
    - Unresolved incoming values: AvailableQty
  - Incoming path 2: IF (SelectQty = 0) = False -> IF (TempEntrySummary.FINDSET) = True
    - Unresolved incoming values: AvailableQty
  - Incoming path 3: IF (SelectQty = 0) = True -> IF (TempEntrySummary.FINDSET) = False
    - AvailableQty := TempEntrySummary."Total Available Quantity" (source line 472)
      - Upstream TempEntrySummary."Total Available Quantity" has no tracked assignment on this path
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.FindLastGlobalEntrySummary

IF condition: GlobalChangedEntrySummary.FINDLAST
- Source: Codeunit6501.txt:1262
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GlobalChangedEntrySummary.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.InsertAdjustmentEntries

IF condition: NOT TempGlobalAdjustEntry.FINDSET
- Source: Codeunit6501.txt:1168
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGlobalAdjustEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.RelateJnlLineToTempTrkgSpec

IF condition: NOT (ReservEntry."Source Subtype" IN [5,6])
- Source: Codeunit6501.txt:1083
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry."Source Ref. No.")
- Source: Codeunit6501.txt:1086
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Source Batch Name [Field 13, Code10]
  - ReservEntry -> Table 337 (Reservation Entry).Source Ref. No. [Field 15, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = True
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
  - Incoming path 2: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = False
    - Unresolved incoming values: ReservEntry."Source ID", ReservEntry."Source Batch Name", ReservEntry."Source Ref. No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production) OR          (ItemJnlLine."Order No." = '') OR          (ItemJnlLine."Order Line No." = 0)
- Source: Codeunit6501.txt:1091
- Table field references:
  - ItemJnlLine -> Table 83 (Item Journal Line).Order Type [Field 90, Option]
  - ItemJnlLine -> Table 83 (Item Journal Line).Order No. [Field 91, Code20]
  - ItemJnlLine -> Table 83 (Item Journal Line).Order Line No. [Field 92, Integer]
- Option member: Order Type::Production - resolved; allowed values: [, Production, Transfer, Service, Assembly]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = True -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = True
    - Unresolved incoming values: ItemJnlLine."Order Type", ItemJnlLine."Order No.", ItemJnlLine."Order Line No."
  - Incoming path 2: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = False -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = True
    - Unresolved incoming values: ItemJnlLine."Order Type", ItemJnlLine."Order No.", ItemJnlLine."Order Line No."
  - Incoming path 3: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = True -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = False
    - Unresolved incoming values: ItemJnlLine."Order Type", ItemJnlLine."Order No.", ItemJnlLine."Order Line No."
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FindRelatedParentTrkgSpec(ItemJnlLine,TempTrackingSpecification,            ReservEntry."Serial No.",ReservEntry."Lot No.")
- Source: Codeunit6501.txt:1101
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Serial No. [Field 24, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Lot No. [Field 5400, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = True -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = True -> IF ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production) OR          (ItemJnlLine."Order …) = True
    - Unresolved incoming values: ItemJnlLine, TempTrackingSpecification, ReservEntry."Serial No.", ReservEntry."Lot No."
  - Incoming path 2: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = False -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = True -> IF ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production) OR          (ItemJnlLine."Order …) = True
    - Unresolved incoming values: ItemJnlLine, TempTrackingSpecification, ReservEntry."Serial No.", ReservEntry."Lot No."
  - Incoming path 3: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = True -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = False -> IF ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production) OR          (ItemJnlLine."Order …) = True
    - Unresolved incoming values: ItemJnlLine, TempTrackingSpecification, ReservEntry."Serial No.", ReservEntry."Lot No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (RemainingQty <> 0) AND (RemainingQty * QtyOnJnlLine > 0)
- Source: Codeunit6501.txt:1109
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = True -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = True -> IF ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production) OR          (ItemJnlLine."Order …) = True -> IF (FindRelatedParentTrkgSpec(ItemJnlLine,TempTrackingSpecification,            ReservEntry."Serial No.…) = True
    - Unresolved incoming values: RemainingQty, QtyOnJnlLine
  - Incoming path 2: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = False -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = True -> IF ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production) OR          (ItemJnlLine."Order …) = True -> IF (FindRelatedParentTrkgSpec(ItemJnlLine,TempTrackingSpecification,            ReservEntry."Serial No.…) = True
    - Unresolved incoming values: RemainingQty, QtyOnJnlLine
  - Incoming path 3: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = True -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = False -> IF ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production) OR          (ItemJnlLine."Order …) = True -> IF (FindRelatedParentTrkgSpec(ItemJnlLine,TempTrackingSpecification,            ReservEntry."Serial No.…) = True
    - Unresolved incoming values: RemainingQty, QtyOnJnlLine
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyOnJnlLine) <= ABS(RemainingQty)
- Source: Codeunit6501.txt:1110
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = True -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = True -> IF ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production) OR          (ItemJnlLine."Order …) = True -> IF (FindRelatedParentTrkgSpec(ItemJnlLine,TempTrackingSpecification,            ReservEntry."Serial No.…) = True -> IF ((RemainingQty <> 0) AND (RemainingQty * QtyOnJnlLine > 0)) = True
    - Unresolved incoming values: QtyOnJnlLine, RemainingQty
  - Incoming path 2: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = False -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = True -> IF ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production) OR          (ItemJnlLine."Order …) = True -> IF (FindRelatedParentTrkgSpec(ItemJnlLine,TempTrackingSpecification,            ReservEntry."Serial No.…) = True -> IF ((RemainingQty <> 0) AND (RemainingQty * QtyOnJnlLine > 0)) = True
    - Unresolved incoming values: QtyOnJnlLine, RemainingQty
  - Incoming path 3: IF (NOT (ReservEntry."Source Subtype" IN [5,6])) = True -> IF (NOT ItemJnlLine.GET(ReservEntry."Source ID",            ReservEntry."Source Batch Name",ReservEntry…) = False -> IF ((ItemJnlLine."Order Type" <> ItemJnlLine."Order Type"::Production) OR          (ItemJnlLine."Order …) = True -> IF (FindRelatedParentTrkgSpec(ItemJnlLine,TempTrackingSpecification,            ReservEntry."Serial No.…) = True -> IF ((RemainingQty <> 0) AND (RemainingQty * QtyOnJnlLine > 0)) = True
    - Unresolved incoming values: QtyOnJnlLine, RemainingQty
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.SumUpTempTrkgSpec

IF condition: TempTrackingSpecification.FINDFIRST
- Source: Codeunit6501.txt:1062
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempTrackingSpecification.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservEntry.Positive
- Source: Codeunit6501.txt:1067
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Positive [Field 28, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempTrackingSpecification.FINDFIRST) = False
    - Unresolved incoming values: ReservEntry.Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.TransferExpDateFromSummary

IF condition: TempEntrySummary."Total Quantity" <> 0
- Source: Codeunit6501.txt:849
- Table field references:
  - TempEntrySummary -> Table 338 (Entry Summary).Total Quantity [Field 4, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempEntrySummary."Total Quantity"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TrackingSpecification.IsReclass
- Source: Codeunit6501.txt:852
- Table field references:
  - TrackingSpecification.IsReclass: unresolved (field_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (TempEntrySummary."Total Quantity" <> 0) = True
    - Unresolved incoming values: TrackingSpecification.IsReclass
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.UpdateBinContent

IF condition: CurrBinCode = ''
- Source: Codeunit6501.txt:808
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrBinCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrItemTrackingCode."SN Warehouse Tracking"
- Source: Codeunit6501.txt:819
- Table field references:
  - CurrItemTrackingCode -> Table 6502 (Item Tracking Code).SN Warehouse Tracking [Field 15, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrBinCode = '') = True
    - Unresolved incoming values: CurrItemTrackingCode."SN Warehouse Tracking"
  - Incoming path 2: IF (CurrBinCode = '') = False
    - Unresolved incoming values: CurrItemTrackingCode."SN Warehouse Tracking"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempEntrySummary."Serial No." <> ''
- Source: Codeunit6501.txt:820
- Table field references:
  - TempEntrySummary -> Table 338 (Entry Summary).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrBinCode = '') = True -> IF (CurrItemTrackingCode."SN Warehouse Tracking") = True
    - Unresolved incoming values: TempEntrySummary."Serial No."
  - Incoming path 2: IF (CurrBinCode = '') = False -> IF (CurrItemTrackingCode."SN Warehouse Tracking") = True
    - Unresolved incoming values: TempEntrySummary."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CurrItemTrackingCode."Lot Warehouse Tracking"
- Source: Codeunit6501.txt:822
- Table field references:
  - CurrItemTrackingCode -> Table 6502 (Item Tracking Code).Lot Warehouse Tracking [Field 45, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrBinCode = '') = True -> IF (CurrItemTrackingCode."SN Warehouse Tracking") = True -> IF (TempEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: CurrItemTrackingCode."Lot Warehouse Tracking"
  - Incoming path 2: IF (CurrBinCode = '') = False -> IF (CurrItemTrackingCode."SN Warehouse Tracking") = True -> IF (TempEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: CurrItemTrackingCode."Lot Warehouse Tracking"
  - Incoming path 3: IF (CurrBinCode = '') = True -> IF (CurrItemTrackingCode."SN Warehouse Tracking") = True -> IF (TempEntrySummary."Serial No." <> '') = False
    - Unresolved incoming values: CurrItemTrackingCode."Lot Warehouse Tracking"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempEntrySummary."Lot No." <> ''
- Source: Codeunit6501.txt:823
- Table field references:
  - TempEntrySummary -> Table 338 (Entry Summary).Lot No. [Field 6501, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CurrBinCode = '') = True -> IF (CurrItemTrackingCode."SN Warehouse Tracking") = True -> IF (TempEntrySummary."Serial No." <> '') = True -> IF (CurrItemTrackingCode."Lot Warehouse Tracking") = True
    - Unresolved incoming values: TempEntrySummary."Lot No."
  - Incoming path 2: IF (CurrBinCode = '') = False -> IF (CurrItemTrackingCode."SN Warehouse Tracking") = True -> IF (TempEntrySummary."Serial No." <> '') = True -> IF (CurrItemTrackingCode."Lot Warehouse Tracking") = True
    - Unresolved incoming values: TempEntrySummary."Lot No."
  - Incoming path 3: IF (CurrBinCode = '') = True -> IF (CurrItemTrackingCode."SN Warehouse Tracking") = True -> IF (TempEntrySummary."Serial No." <> '') = False -> IF (CurrItemTrackingCode."Lot Warehouse Tracking") = True
    - Unresolved incoming values: TempEntrySummary."Lot No."
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.UpdateLotSNDataSetWithChange

IF condition: (TempItemTrackLineChanged."Serial No." = '') AND (TempItemTrackLineChanged."Lot No." = '')
- Source: Codeunit6501.txt:604
- Table field references:
  - TempItemTrackLineChanged -> Table 336 (Tracking Specification).Serial No. [Field 24, Code20]
  - TempItemTrackLineChanged -> Table 336 (Tracking Specification).Lot No. [Field 5400, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempItemTrackLineChanged."Serial No.", TempItemTrackLineChanged."Lot No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6501.UpdateTempSummaryWithChange

IF condition: TempGlobalEntrySummary.FINDLAST
- Source: Codeunit6501.txt:677
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TempGlobalEntrySummary.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ChangedEntrySummary."Serial No." <> ''
- Source: Codeunit6501.txt:681
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalEntrySummary.FINDFIRST
- Source: Codeunit6501.txt:684
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot
- Source: Codeunit6501.txt:699
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Lot No. [Field 6501, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - Incoming path 3: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot
- Source: Codeunit6501.txt:708
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Lot No. [Field 6501, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - Incoming path 3: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Lot No.", SkipLot
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ChangedEntrySummary."Serial No." <> ''
- Source: Codeunit6501.txt:712
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 3: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempGlobalEntrySummary.FINDFIRST
- Source: Codeunit6501.txt:717
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
  - Incoming path 2: IF (TempGlobalEntrySummary.FINDLAST) = False -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
  - Incoming path 3: IF (TempGlobalEntrySummary.FINDLAST) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True
    - Unresolved incoming values: TempGlobalEntrySummary.FINDFIRST
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ChangedEntrySummary."Serial No." <> ''
- Source: Codeunit6501.txt:718
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 2: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 3: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - 17 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ChangedEntrySummary."Serial No." <> ''
- Source: Codeunit6501.txt:731
- Table field references:
  - ChangedEntrySummary -> Table 338 (Entry Summary).Serial No. [Field 6500, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 2: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - Incoming path 3: IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF ((ChangedEntrySummary."Lot No." <> '') AND NOT SkipLot) = True -> IF (ChangedEntrySummary."Serial No." <> '') = True -> IF (TempGlobalEntrySummary.FINDFIRST) = False
    - Unresolved incoming values: ChangedEntrySummary."Serial No."
  - 17 additional incoming paths omitted.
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

### Page 6500.UpdateSelectedQuantity

IF condition: NOT "Selected QuantityVisible"
- Source: Page6500.txt:236
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MODIFY
- Source: Page6500.txt:238
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT "Selected QuantityVisible") = True
    - Unresolved incoming values: MODIFY
  - Incoming path 2: IF (NOT "Selected QuantityVisible") = False
    - Unresolved incoming values: MODIFY
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 337 — Reservation Entry | DELETE | 1 | 0 |
| Table 6520 — Item Tracing Buffer | DELETE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETE | 2 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 1 | 0 |
| Table 337 — Reservation Entry | DELETEALL | 2 | 0 |
| Table 338 — Entry Summary | DELETEALL | 1 | 0 |
| Table 5742 — Transfer Route | DELETEALL | 2 | 0 |
| Table 6506 — Item Tracking Comment | DELETEALL | 1 | 0 |
| Table 6507 — Item Entry Relation | DELETEALL | 1 | 0 |
| Table 6508 — Value Entry Relation | DELETEALL | 1 | 0 |
| Table 6520 — Item Tracing Buffer | DELETEALL | 4 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 7300 — Zone | DELETEALL | 1 | 0 |
| Table 7301 — Warehouse Employee | DELETEALL | 1 | 0 |
| Table 7302 — Bin Content | DELETEALL | 1 | 0 |
| Table 7354 — Bin | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 2 | 0 |
| Table 337 — Reservation Entry | INSERT | 14 | 1 |
| Table 338 — Entry Summary | INSERT | 1 | 0 |
| Table 6504 — Serial No. Information | INSERT | 1 | 0 |
| Table 6505 — Lot No. Information | INSERT | 1 | 0 |
| Table 6506 — Item Tracking Comment | INSERT | 1 | 0 |
| Table 6520 — Item Tracing Buffer | INSERT | 3 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 5 | 0 |
| Table 336 — Tracking Specification | MODIFY | 3 | 1 |
| Table 337 — Reservation Entry | MODIFY | 24 | 1 |
| Table 37 — Sales Line | MODIFY | 3 | 1 |
| Table 39 — Purchase Line | MODIFY | 1 | 0 |
| Table 6504 — Serial No. Information | MODIFY | 1 | 0 |
| Table 6505 — Lot No. Information | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 3 | 0 |
| Table 99000754 — Work Center | MODIFY | 1 | 0 |
| Table 337 — Reservation Entry | MODIFYALL | 3 | 1 |
| Table 110 — Sales Shipment Header | READ | 1 | 0 |
| Table 111 — Sales Shipment Line | READ | 4 | 0 |
| Table 112 — Sales Invoice Header | READ | 1 | 0 |
| Table 113 — Sales Invoice Line | READ | 4 | 0 |
| Table 114 — Sales Cr.Memo Header | READ | 1 | 0 |
| Table 120 — Purch. Rcpt. Header | READ | 1 | 0 |
| Table 122 — Purch. Inv. Header | READ | 1 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | READ | 1 | 0 |
| Table 14 — Location | READ | 9 | 1 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 23 — Vendor | READ | 1 | 0 |
| Table 27 — Item | READ | 20 | 1 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 0 |
| Table 32 — Item Ledger Entry | READ | 148 | 1 |
| Table 336 — Tracking Specification | READ | 91 | 1 |
| Table 337 — Reservation Entry | READ | 270 | 1 |
| Table 338 — Entry Summary | READ | 4 | 0 |
| Table 339 — Item Application Entry | READ | 25 | 0 |
| Table 36 — Sales Header | READ | 1 | 1 |
| Table 37 — Sales Line | READ | 11 | 0 |
| Table 39 — Purchase Line | READ | 9 | 0 |
| Table 5405 — Production Order | READ | 3 | 0 |
| Table 5409 — Prod. Order Routing Line | READ | 9 | 1 |
| Table 5741 — Transfer Line | READ | 29 | 1 |
| Table 5742 — Transfer Route | READ | 2 | 0 |
| Table 5744 — Transfer Shipment Header | READ | 4 | 1 |
| Table 5746 — Transfer Receipt Header | READ | 1 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 16 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 12 | 0 |
| Table 5769 — Warehouse Setup | READ | 5 | 0 |
| Table 5773 — Registered Whse. Activity Line | READ | 20 | 0 |
| Table 5802 — Value Entry | READ | 4 | 0 |
| Table 5902 — Service Line | READ | 5 | 0 |
| Table 5990 — Service Shipment Header | READ | 1 | 0 |
| Table 5991 — Service Shipment Line | READ | 4 | 0 |
| Table 5992 — Service Invoice Header | READ | 1 | 0 |
| Table 5993 — Service Invoice Line | READ | 4 | 0 |
| Table 5994 — Service Cr.Memo Header | READ | 1 | 0 |
| Table 6502 — Item Tracking Code | READ | 7 | 1 |
| Table 6504 — Serial No. Information | READ | 5 | 0 |
| Table 6505 — Lot No. Information | READ | 5 | 0 |
| Table 6506 — Item Tracking Comment | READ | 12 | 0 |
| Table 6507 — Item Entry Relation | READ | 86 | 1 |
| Table 6508 — Value Entry Relation | READ | 7 | 0 |
| Table 6509 — Whse. Item Entry Relation | READ | 21 | 0 |
| Table 6520 — Item Tracing Buffer | READ | 17 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 72 | 0 |
| Table 6650 — Return Shipment Header | READ | 1 | 0 |
| Table 6660 — Return Receipt Header | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7301 — Warehouse Employee | READ | 1 | 0 |
| Table 7302 — Bin Content | READ | 7 | 0 |
| Table 7309 — Warehouse Journal Template | READ | 3 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 6 | 0 |
| Table 7312 — Warehouse Entry | READ | 25 | 0 |
| Table 7316 — Warehouse Receipt Header | READ | 12 | 0 |
| Table 7319 — Posted Whse. Receipt Line | READ | 3 | 0 |
| Table 7320 — Warehouse Shipment Header | READ | 12 | 0 |
| Table 7321 — Warehouse Shipment Line | READ | 10 | 0 |
| Table 7326 — Whse. Worksheet Line | READ | 8 | 0 |
| Table 7328 — Whse. Worksheet Template | READ | 1 | 0 |
| Table 7354 — Bin | READ | 1 | 0 |
| Table 800 — Online Map Setup | READ | 1 | 0 |
| Table 83 — Item Journal Line | READ | 10 | 1 |
| Table 910 — Posted Assembly Header | READ | 1 | 0 |
| Table 911 — Posted Assembly Line | READ | 3 | 0 |
| Table 99000754 — Work Center | READ | 3 | 0 |
| Table 99000849 — Action Message Entry | READ | 2 | 0 |
| Table 1003 — Job Planning Line | REF | 2 | 0 |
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
| Table 14 — Location | REF | 7 | 0 |
| Table 210 — Job Journal Line | REF | 9 | 1 |
| Table 246 — Requisition Line | REF | 8 | 1 |
| Table 32 — Item Ledger Entry | REF | 19 | 1 |
| Table 336 — Tracking Specification | REF | 2 | 0 |
| Table 36 — Sales Header | REF | 1 | 0 |
| Table 37 — Sales Line | REF | 24 | 1 |
| Table 38 — Purchase Header | REF | 1 | 0 |
| Table 39 — Purchase Line | REF | 18 | 1 |
| Table 5405 — Production Order | REF | 2 | 0 |
| Table 5406 — Prod. Order Line | REF | 21 | 1 |
| Table 5407 — Prod. Order Component | REF | 26 | 1 |
| Table 5741 — Transfer Line | REF | 33 | 1 |
| Table 5744 — Transfer Shipment Header | REF | 1 | 0 |
| Table 5745 — Transfer Shipment Line | REF | 4 | 1 |
| Table 5746 — Transfer Receipt Header | REF | 1 | 0 |
| Table 5747 — Transfer Receipt Line | REF | 3 | 1 |
| Table 5900 — Service Header | REF | 1 | 0 |
| Table 5902 — Service Line | REF | 12 | 1 |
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
| Table 7317 — Warehouse Receipt Line | REF | 2 | 1 |
| Table 7319 — Posted Whse. Receipt Line | REF | 7 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 8 | 1 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 7332 — Whse. Internal Put-away Line | REF | 2 | 0 |
| Table 7334 — Whse. Internal Pick Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 21 | 1 |
| Table 900 — Assembly Header | REF | 11 | 0 |
| Table 901 — Assembly Line | REF | 16 | 0 |
| Table 910 — Posted Assembly Header | REF | 3 | 0 |
| Table 911 — Posted Assembly Line | REF | 4 | 0 |
| Table 99000829 — Planning Component | REF | 3 | 0 |
| Table 14 — Location | RELATION | 15 | 0 |
| Table 2000000120 — User | RELATION | 2 | 0 |
| Table 225 — Post Code | RELATION | 4 | 0 |
| Table 27 — Item | RELATION | 6 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 3 | 0 |
| Table 337 — Reservation Entry | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 7307 — Put-away Template Header | RELATION | 1 | 0 |
| Table 7354 — Bin | RELATION | 12 | 0 |
| Table 7600 — Base Calendar | RELATION | 1 | 0 |
| Table 336 — Tracking Specification | SOURCE | 1 | 0 |
| Table 338 — Entry Summary | SOURCE | 1 | 0 |
| Table 5740 — Transfer Header | SOURCE | 1 | 0 |
| Table 336 — Tracking Specification | VALIDATE | 5 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 27 | 1 |
| Table 37 — Sales Line | VALIDATE | 1 | 0 |
| Table 39 — Purchase Line | VALIDATE | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | VALIDATE | 5 | 0 |
| Table 99000754 — Work Center | VALIDATE | 1 | 0 |
| Table 110 — Sales Shipment Header | VAR | 2 | 0 |
| Table 111 — Sales Shipment Line | VAR | 1 | 0 |
| Table 112 — Sales Invoice Header | VAR | 2 | 0 |
| Table 113 — Sales Invoice Line | VAR | 1 | 0 |
| Table 114 — Sales Cr.Memo Header | VAR | 2 | 0 |
| Table 120 — Purch. Rcpt. Header | VAR | 2 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 2 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 2 | 0 |
| Table 14 — Location | VAR | 13 | 1 |
| Table 167 — Job | VAR | 1 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 210 — Job Journal Line | VAR | 1 | 0 |
| Table 225 — Post Code | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 1 | 0 |
| Table 27 — Item | VAR | 22 | 1 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 45 | 1 |
| Table 336 — Tracking Specification | VAR | 76 | 1 |
| Table 337 — Reservation Entry | VAR | 118 | 1 |
| Table 338 — Entry Summary | VAR | 9 | 0 |
| Table 339 — Item Application Entry | VAR | 3 | 0 |
| Table 36 — Sales Header | VAR | 1 | 1 |
| Table 37 — Sales Line | VAR | 9 | 0 |
| Table 39 — Purchase Line | VAR | 6 | 0 |
| Table 50014 — P2B Line | VAR | 1 | 1 |
| Table 5405 — Production Order | VAR | 3 | 0 |
| Table 5406 — Prod. Order Line | VAR | 1 | 0 |
| Table 5407 — Prod. Order Component | VAR | 1 | 0 |
| Table 5409 — Prod. Order Routing Line | VAR | 3 | 1 |
| Table 5740 — Transfer Header | VAR | 3 | 0 |
| Table 5741 — Transfer Line | VAR | 32 | 0 |
| Table 5742 — Transfer Route | VAR | 1 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 3 | 1 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 6 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 4 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5773 — Registered Whse. Activity Line | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 4 | 0 |
| Table 5990 — Service Shipment Header | VAR | 2 | 0 |
| Table 5991 — Service Shipment Line | VAR | 1 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5993 — Service Invoice Line | VAR | 1 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6502 — Item Tracking Code | VAR | 12 | 1 |
| Table 6504 — Serial No. Information | VAR | 4 | 0 |
| Table 6505 — Lot No. Information | VAR | 4 | 0 |
| Table 6506 — Item Tracking Comment | VAR | 2 | 0 |
| Table 6507 — Item Entry Relation | VAR | 10 | 1 |
| Table 6508 — Value Entry Relation | VAR | 2 | 0 |
| Table 6509 — Whse. Item Entry Relation | VAR | 4 | 0 |
| Table 6520 — Item Tracing Buffer | VAR | 34 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 12 | 0 |
| Table 6650 — Return Shipment Header | VAR | 2 | 0 |
| Table 6660 — Return Receipt Header | VAR | 2 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7301 — Warehouse Employee | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 2 | 0 |
| Table 7309 — Warehouse Journal Template | VAR | 1 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 3 | 0 |
| Table 7312 — Warehouse Entry | VAR | 9 | 0 |
| Table 7316 — Warehouse Receipt Header | VAR | 4 | 0 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 4 | 0 |
| Table 7321 — Warehouse Shipment Line | VAR | 4 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 9 | 0 |
| Table 7328 — Whse. Worksheet Template | VAR | 1 | 0 |
| Table 7354 — Bin | VAR | 2 | 0 |
| Table 800 — Online Map Setup | VAR | 1 | 0 |
| Table 83 — Item Journal Line | VAR | 11 | 1 |
| Table 900 — Assembly Header | VAR | 2 | 0 |
| Table 901 — Assembly Line | VAR | 1 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 1 | 0 |
| Table 910 — Posted Assembly Header | VAR | 3 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 99000754 — Work Center | VAR | 1 | 0 |
| Table 99000849 — Action Message Entry | VAR | 1 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 336 — Tracking Specification | WRITE | 6 | 1 |
| Table 337 — Reservation Entry | WRITE | 44 | 1 |
| Table 338 — Entry Summary | WRITE | 2 | 0 |
| Table 37 — Sales Line | WRITE | 3 | 1 |
| Table 39 — Purchase Line | WRITE | 1 | 0 |
| Table 5742 — Transfer Route | WRITE | 2 | 0 |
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
| Table 99000754 — Work Center | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 1 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 50035.AddToGlobalRecordSet | CUSTOM | Codeunit 6500.ExistingExpirationDate | MODIFIED_STANDARD |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 6500.ComposeRowID | MODIFIED_STANDARD |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 6500.IsOrderNetworkEntity | MODIFIED_STANDARD |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 6500.ItemTrkgIsManagedByWhse | MODIFIED_STANDARD |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 6501.RetrieveLookupData | STANDARD_UNCHANGED |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 6501.SetCurrentBinAndItemTrkgCode | STANDARD_UNCHANGED |
| Codeunit 50035.SetSource | CUSTOM | Codeunit 99000830.SignFactor | STANDARD_UNCHANGED |
| Codeunit 50035.SetSource | CUSTOM | Table 337.TextCaption | MODIFIED_STANDARD |
| Codeunit 5706.Code | CHANGED | Codeunit 5706.AddLotNo | ADDED |
| Codeunit 6500.ExistingExpirationDate | MODIFIED_STANDARD | Codeunit 6520.SpecificTracking | STANDARD_UNCHANGED |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Codeunit 50035.OpenForm | CUSTOM |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Codeunit 50035.SelectEntries | CUSTOM |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Codeunit 50035.SetSource | CUSTOM |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Codeunit 99000836.InitTrackingSpecification | MODIFIED_STANDARD |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Page 6510.SelectEntries | MODIFIED_STANDARD |
| Codeunit 99000836.CallItemTrackingHSL | ADDED | Page 6510.SetSource | MODIFIED_STANDARD |
| Page 6510.SelectEntries | MODIFIED_STANDARD | Codeunit 6501.SelectMultipleLotSerialNo | STANDARD_UNCHANGED |
| Page 6510.SetSource | MODIFIED_STANDARD | Codeunit 6501.RetrieveLookupData | STANDARD_UNCHANGED |
| Page 6510.SetSource | MODIFIED_STANDARD | Codeunit 6501.SetCurrentBinAndItemTrkgCode | STANDARD_UNCHANGED |
| Page 6510.SetSource | MODIFIED_STANDARD | Codeunit 99000830.SignFactor | STANDARD_UNCHANGED |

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

# NAV Business Process: Report 50230

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Report 50230`
- Maximum call depth: `5`
- Procedures discovered: `53`
- CALL edges: `76`
- Procedures with condition analysis: `53`
- Table metadata loaded: `71`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 53 |
| Call edges | 76 |
| Tables referenced | 69 |
| Unresolved call targets | 0 |
| Table usage DELETE | 1 |
| Table usage DELETEALL | 4 |
| Table usage INSERT | 10 |
| Table usage MODIFY | 9 |
| Table usage MODIFYALL | 1 |
| Table usage READ | 177 |
| Table usage REF | 5 |
| Table usage RELATION | 2 |
| Table usage SOURCE | 2 |
| Table usage VALIDATE | 2 |
| Table usage VAR | 197 |
| Table usage WRITE | 25 |
| Source effect commit | 3 |
| Source effect error | 7 |
| Source effect exit | 44 |
| Source effect record_calculation | 6 |
| Source effect record_filter | 40 |
| Source effect record_lookup | 34 |
| Source effect record_validation | 10 |
| Source effect record_write | 23 |

## 3. Procedure call paths

### Report 50230.AddBufferEntry

- Depth: 0
- Call path: Report 50230.AddBufferEntry
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1173` — `SalesShipmentBuffer.SETRANGE("Document No.",SalesCrMemoLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1174` — `SalesShipmentBuffer.SETRANGE("Line No.",SalesCrMemoLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1175` — `SalesShipmentBuffer.SETRANGE("Posting Date",PostingDate);`
- **record_write** — IF (SalesShipmentBuffer.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1178` — `SalesShipmentBuffer.MODIFY;`
- **exit** — IF (SalesShipmentBuffer.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1179` — `EXIT;`

---

### Report 50230.CorrectShipment

- Depth: 0
- Call path: Report 50230.CorrectShipment
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 115 | READ | 5 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1162` — `SalesCrMemoLine.SETCURRENTKEY("Return Receipt No.","Return Receipt Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1163` — `SalesCrMemoLine.SETRANGE("Return Receipt No.",ReturnReceiptLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1164` — `SalesCrMemoLine.SETRANGE("Return Receipt Line No.",ReturnReceiptLine."Line No.");`

---

### Report 50230.DocumentCaption

- Depth: 0
- Call path: Report 50230.DocumentCaption
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Sales Cr.Memo Header"."Prepayment Credit Memo") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1199` — `EXIT(Text011);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1200` — `EXIT(Text005);`

---

### Report 50230.FindPostedShipmentDate

- Depth: 0
- Call path: Report 50230.FindPostedShipmentDate
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 13

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 6660 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') THEN → IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1034` — `EXIT(ReturnReceiptHeader."Posting Date");`
- **exit** — IF ("Sales Cr.Memo Header"."Return Order No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1036` — `EXIT("Sales Cr.Memo Header"."Posting Date");`
- **exit** — CASE ("Sales Cr.Memo Line".Type) = "Sales Cr.Memo Line".Type::" " (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1045` — `EXIT(0D);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1048` — `SalesShipmentBuffer.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1049` — `SalesShipmentBuffer.SETRANGE("Document No.","Sales Cr.Memo Line"."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1050` — `SalesShipmentBuffer.SETRANGE("Line No." ,"Sales Cr.Memo Line"."Line No.");`
- **record_lookup** — IF (SalesShipmentBuffer.FIND('-')) THEN → IF (SalesShipmentBuffer.NEXT = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1055-1056` — `SalesShipmentBuffer.GET(
            SalesShipmentBuffer2."Document No.",SalesShipmentBuffer2."Line No.",SalesShipmentBuffer2."Entry No.");`
- **record_write** — IF (SalesShipmentBuffer.FIND('-')) THEN → IF (SalesShipmentBuffer.NEXT = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1057` — `SalesShipmentBuffer.DELETE;`
- **exit** — IF (SalesShipmentBuffer.FIND('-')) THEN → IF (SalesShipmentBuffer.NEXT = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1058` — `EXIT(SalesShipmentBuffer2."Posting Date");`
- **record_calculation** — IF (SalesShipmentBuffer.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1060` — `SalesShipmentBuffer.CALCSUMS(Quantity);`
- **record_write** — IF (SalesShipmentBuffer.FIND('-')) THEN → IF (SalesShipmentBuffer.Quantity <> "Sales Cr.Memo Line".Quantity) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1062` — `SalesShipmentBuffer.DELETEALL;`
- **exit** — IF (SalesShipmentBuffer.FIND('-')) THEN → IF (SalesShipmentBuffer.Quantity <> "Sales Cr.Memo Line".Quantity) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1063` — `EXIT("Sales Cr.Memo Header"."Posting Date");`
- **exit** — IF (SalesShipmentBuffer.FIND('-')) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1066` — `EXIT("Sales Cr.Memo Header"."Posting Date");`

---

### Report 50230.GenerateBufferFromShipment

- Depth: 0
- Call path: Report 50230.GenerateBufferFromShipment
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 114 | READ | 5 |
| Table 115 | READ | 7 |
| Table 6660 | READ | 1 |
| Table 6661 | READ | 10 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1109` — `SalesCrMemoHeader.SETCURRENTKEY("Return Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1110` — `SalesCrMemoHeader.SETFILTER("No.",'..%1',"Sales Cr.Memo Header"."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1111` — `SalesCrMemoHeader.SETRANGE("Return Order No.","Sales Cr.Memo Header"."Return Order No.");`
- **record_filter** — IF (SalesCrMemoHeader.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1113-1114` — `REPEAT
          SalesCrMemoLine2.SETRANGE("Document No.",SalesCrMemoHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1115` — `SalesCrMemoLine2.SETRANGE("Line No.",SalesCrMemoLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1116` — `SalesCrMemoLine2.SETRANGE(Type,SalesCrMemoLine.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1117` — `SalesCrMemoLine2.SETRANGE("No.",SalesCrMemoLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1118` — `SalesCrMemoLine2.SETRANGE("Unit of Measure Code",SalesCrMemoLine."Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1125` — `ReturnReceiptLine.SETCURRENTKEY("Return Order No.","Return Order Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1126` — `ReturnReceiptLine.SETRANGE("Return Order No.","Sales Cr.Memo Header"."Return Order No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1127` — `ReturnReceiptLine.SETRANGE("Return Order Line No.",SalesCrMemoLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1128` — `ReturnReceiptLine.SETRANGE("Line No.",SalesCrMemoLine."Line No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1129` — `ReturnReceiptLine.SETRANGE(Type,SalesCrMemoLine.Type);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1130` — `ReturnReceiptLine.SETRANGE("No.",SalesCrMemoLine."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1131` — `ReturnReceiptLine.SETRANGE("Unit of Measure Code",SalesCrMemoLine."Unit of Measure Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1132` — `ReturnReceiptLine.SETFILTER(Quantity,'<>%1',0);`

---

### Report 50230.GenerateBufferFromValueEntry

- Depth: 0
- Call path: Report 50230.GenerateBufferFromValueEntry
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 1 |
| Table 5802 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1077` — `ValueEntry.SETCURRENTKEY("Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1078` — `ValueEntry.SETRANGE("Document No.",SalesCrMemoLine2."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1079` — `ValueEntry.SETRANGE("Posting Date","Sales Cr.Memo Header"."Posting Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1080` — `ValueEntry.SETRANGE("Item Charge No.",'');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1081` — `ValueEntry.SETFILTER("Entry No.",'%1..',FirstValueEntryNo);`
- **record_lookup** — IF (ValueEntry.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Report50230.txt:1083-1086` — `REPEAT
          IF ItemLedgerEntry.GET(ValueEntry."Item Ledger Entry No.") THEN BEGIN
            IF SalesCrMemoLine2."Qty. per Unit of Measure" <> 0 THEN
              Quantity := ValueEntry."Invoiced Quantity" / SalesCrMemoLine2."Qty. per Unit of Measure"`

---

### Report 50230.InitializeRequest

- Depth: 0
- Call path: Report 50230.InitializeRequest
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Report 50230.InitLogInteraction

- Depth: 0
- Call path: Report 50230.InitLogInteraction
- Object origin: CUSTOM
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.Company

- Depth: 1
- Call path: Report 50230 → Codeunit 365.Company
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.RespCenter

- Depth: 1
- Call path: Report 50230 → Codeunit 365.RespCenter
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesCrMemoBillTo

- Depth: 1
- Call path: Report 50230 → Codeunit 365.SalesCrMemoBillTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 365.SalesCrMemoShipTo

- Depth: 1
- Call path: Report 50230 → Codeunit 365.SalesCrMemoShipTo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5051.FindInteractTmplCode

- Depth: 1
- Call path: Report 50230.InitLogInteraction → Codeunit 5051.FindInteractTmplCode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5122 | READ | 1 |

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:380` — `EXIT(InteractTmplCode);`

---

### Codeunit 5051.LogDocument

- Depth: 1
- Call path: Report 50230 → Codeunit 5051.LogDocument
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5077 | INSERT | 1 |
| Table 5077 | MODIFY | 1 |
| Table 5050 | READ | 1 |
| Table 5064 | READ | 1 |
| Table 5103 | READ | 2 |
| Table 18 | REF | 1 |
| Table 23 | REF | 1 |
| Table 5050 | REF | 1 |
| Table 5077 | VALIDATE | 2 |
| Table 5077 | WRITE | 2 |

**Source-level effects by branch**

- **exit** — IF (InteractTmplCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:265` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:267` — `InteractTmpl.GET(InteractTmplCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:269` — `InteractTmplLanguage.SETRANGE("Interaction Template Code",InteractTmplCode);`
- **error** — IF (InteractTmplLanguage.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:271` — `ERROR(Text003,InteractTmplCode,InteractTmplLanguage."Language Code");`
- **exit** — IF (NOT FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:292` — `EXIT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:295-298` — `DATABASE::Contact:
          BEGIN
            IF NOT Cont.GET(AccountNo) THEN
              EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:295-298` — `DATABASE::Contact:
          BEGIN
            IF NOT Cont.GET(AccountNo) THEN
              EXIT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:310` — `SegLine.VALIDATE("Contact No.",ContNo);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:316` — `SegLine.INSERT;`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:317` — `SegLine.VALIDATE("Interaction Template Code",InteractTmpl.Code);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:320` — `SegLine.MODIFY;`

---

### Table 330.FindCurrency

- Depth: 1
- Call path: Report 50230 → Table 330.FindCurrency
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 560.TranslateDescription

- Depth: 1
- Call path: Report 50230 → Table 560.TranslateDescription
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 561 | READ | 1 |

---

### Table 8.GetLanguageID

- Depth: 1
- Call path: Report 50230 → Table 8.GetLanguageID
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (LanguageCode <> '') THEN → IF (GET(LanguageCode)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table8.txt:55` — `EXIT("Windows Language ID");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table8.txt:57` — `EXIT("Windows Language ID");`

---

### Codeunit 365.FormatAddr

- Depth: 2
- Call path: Report 50230 → Codeunit 365.Company → Codeunit 365.FormatAddr
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 9 | READ | 1 |
| Table 98 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (CountryCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:38` — `GLSetup.GET;`
- **record_lookup** — IF (CountryCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit365.txt:43` — `Country.GET(CountryCode);`

---

### Codeunit 5051.LogInteraction

- Depth: 2
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5123 | DELETEALL | 1 |
| Table 5065 | INSERT | 1 |
| Table 5072 | INSERT | 1 |
| Table 5123 | INSERT | 1 |
| Table 5065 | MODIFY | 1 |
| Table 5065 | READ | 2 |
| Table 5072 | READ | 6 |
| Table 5079 | READ | 1 |
| Table 5123 | READ | 3 |
| Table 5065 | WRITE | 2 |
| Table 5072 | WRITE | 1 |
| Table 5123 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:164` — `CampaignEntry.SETCURRENTKEY("Campaign No.",Date,"Document Type");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:165` — `CampaignEntry.SETRANGE("Document Type",SegLine."Document Type");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:166` — `CampaignEntry.SETRANGE("Campaign No.",SegLine."Campaign No.");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:167` — `CampaignEntry.SETRANGE("Segment No.",SegLine."Segment No.");`
- **record_filter** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN → IF (CampaignEntry.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:171` — `CampaignEntry.RESET;`
- **record_write** — IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) THEN → IF (CampaignEntry.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:179` — `CampaignEntry.INSERT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:198` — `MarketingSetup.GET;`
- **record_filter** — IF (SegLine."Line No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:209` — `InteractLogEntry.RESET;`
- **record_write** — IF (SegLine."Line No." = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:220` — `InteractLogEntry.INSERT`
- **record_lookup** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:222` — `InteractLogEntry.GET(SegLine."Line No.");`
- **record_write** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:225` — `InteractLogEntry.MODIFY;`
- **record_filter** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:226` — `InterLogEntryCommentLine.SETRANGE("Entry No.",InteractLogEntry."Entry No.");`
- **record_write** — IF (SegLine."Line No." = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:227` — `InterLogEntryCommentLine.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:235` — `InterLogEntryCommentLine.INSERT;`
- **record_write** — IF (Deliver AND (SegLine."Correspondence Type" <> 0) AND (NOT Postponed)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:246` — `DeliverySorterTemp.INSERT;`

---

### Codeunit 365.GeneratePostCodeCity

- Depth: 3
- Call path: Report 50230 → Codeunit 365.Company → Codeunit 365.FormatAddr → Codeunit 365.GeneratePostCodeCity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5051.CopyFieldsToCampaignEntry

- Depth: 3
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.CopyFieldsToCampaignEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5076 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (SegLine."Segment No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:467` — `SegHeader.GET(SegLine."Segment No.");`

---

### Codeunit 5051.CopyFieldsToInteractLogEntry

- Depth: 3
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.CopyFieldsToInteractLogEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5051.TestFields

- Depth: 3
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.TestFields
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 10

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 13 | READ | 1 |
| Table 5050 | READ | 1 |
| Table 5051 | READ | 2 |
| Table 5064 | READ | 1 |
| Table 5071 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:394` — `Cont.GET("Contact No.");`
- **record_lookup** — IF ("Document Type" = "Document Type"::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:397` — `Salesperson.GET("Salesperson Code");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:400` — `InteractTmpl.GET("Interaction Template Code");`
- **record_lookup** — IF ("Campaign No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:402` — `Campaign.GET("Campaign No.");`
- **record_lookup** — CASE ("Correspondence Type") = "Correspondence Type"::"E-Mail" → IF ("Contact Alt. Address Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:406` — `ContAltAddr.GET("Contact No.","Contact Alt. Address Code");`
- **record_validation** — CASE ("Correspondence Type") = "Correspondence Type"::"E-Mail" → IF ("Contact Alt. Address Code" <> '') THEN → IF (ContAltAddr."E-Mail" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:408` — `Cont.TESTFIELD("E-Mail");`
- **record_validation** — CASE ("Correspondence Type") = "Correspondence Type"::"E-Mail" → IF ("Contact Alt. Address Code" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:410` — `Cont.TESTFIELD("E-Mail");`
- **record_lookup** — CASE ("Correspondence Type") = "Correspondence Type"::Fax → IF ("Contact Alt. Address Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:413` — `ContAltAddr.GET("Contact No.","Contact Alt. Address Code");`
- **record_validation** — CASE ("Correspondence Type") = "Correspondence Type"::Fax → IF ("Contact Alt. Address Code" <> '') THEN → IF (ContAltAddr."Fax No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:415` — `Cont.TESTFIELD("Fax No.");`
- **record_validation** — CASE ("Correspondence Type") = "Correspondence Type"::Fax → IF ("Contact Alt. Address Code" <> '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:417` — `Cont.TESTFIELD("Fax No.");`

---

### Codeunit 5052.Send

- Depth: 3
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5065 | MODIFY | 2 |
| Table 5050 | READ | 1 |
| Table 5062 | READ | 3 |
| Table 5065 | READ | 1 |
| Table 5074 | READ | 3 |
| Table 5065 | WRITE | 2 |

**Source-level effects by branch**

- **record_lookup** — IF (DeliverySorter.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:71` — `NoOfAttachments := DeliverySorter.COUNT;`
- **record_validation** — IF (DeliverySorter.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:72-73` — `REPEAT
          DeliverySorter.TESTFIELD("Correspondence Type");`
- **error** — IF (DeliverySorter.FIND('-')) THEN → IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:75` — `ERROR(Text008);`
- **record_write** — IF (DeliverySorter.FIND('-')) THEN → IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:80` — `TempDeliverySorterWord.INSERT;`
- **record_write** — IF (DeliverySorter.FIND('-')) THEN → IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:83` — `TempDeliverySorterOther.INSERT;`
- **record_lookup** — IF (TempDeliverySorterOther.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:97` — `NoOfAttachments := TempDeliverySorterOther.COUNT;`
- **record_lookup** — IF (TempDeliverySorterOther.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:100` — `InteractLogEntry.GET(TempDeliverySorterOther."No.");`
- **record_lookup** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:102` — `Attachment.GET(TempDeliverySorterOther."Attachment No.");`
- **record_validation** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:103` — `Attachment.TESTFIELD("File Extension");`
- **record_calculation** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:104` — `Attachment.CALCFIELDS(Attachment);`
- **record_lookup** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:115` — `Contact.GET(InteractLogEntry."Contact No.");`
- **record_write** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:120` — `InteractLogEntry.MODIFY;`
- **commit** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:121` — `COMMIT;`
- **record_write** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:127` — `InteractLogEntry.MODIFY;`
- **commit** — IF (TempDeliverySorterOther.FIND('-')) THEN → IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:128` — `COMMIT;`

---

### Table 5062.ConstDiskFileName

- Depth: 3
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ConstDiskFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 5062.ExportAttachmentToServerFile

- Depth: 3
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5079 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5062.txt:224` — `RMSetup.GET;`
- **record_validation** — IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5062.txt:226` — `RMSetup.TESTFIELD("Attachment Storage Location");`
- **exit** — CASE ("Storage Type") = "Storage Type"::Embedded → IF (Attachment.HASVALUE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5062.txt:236` — `EXIT(TRUE);`
- **exit** — CASE ("Storage Type") = "Storage Type"::Embedded (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5062.txt:238` — `EXIT(FALSE);`
- **exit** — CASE ("Storage Type") = "Storage Type"::"Disk File" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5062.txt:245` — `EXIT(TRUE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5062.txt:249` — `EXIT(FALSE);`

---

### Codeunit 397.NewMessage

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 397.NewMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit397.txt:34` — `EXIT(CreateAndSendMessage(ToAddresses,CcAddresses,BccAddresses,Subject,Body,AttachFilename,ShowNewMailDialogOnSend,TRUE));`

---

### Codeunit 419.BLOBExportToServerFile

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.BLOBExportToServerFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — IF (FILE.EXISTS(FilePath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:491` — `ERROR(Text013,FilePath);`

---

### Codeunit 419.ClientTempFileName

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:135` — `ClientFileHelper.Delete(ClientTempPath + '\' + PathHelper.GetFileName(ClientFileName));`

---

### Codeunit 419.CombinePath

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CombinePath
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:465` — `EXIT(PathHelper.Combine(BasePath,Suffix));`

---

### Codeunit 419.CopyServerFile

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.CopyServerFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.CreateClientTempSubDirectory

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CreateClientTempSubDirectory
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.DeleteClientDirectory

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.DeleteClientDirectory
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **record_write** — IF (ClientDirectoryExists(DirectoryPath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:318` — `DirectoryHelper.Delete(DirectoryPath,TRUE);`

---

### Codeunit 419.GetFileName

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.GetFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:419` — `EXIT(PathHelper.GetFileName(FilePath));`

---

### Codeunit 419.MoveFile

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.MoveFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **error** — IF (NOT ClientFileHelper.Exists(SourceFileName)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:359` — `ERROR(Text004,SourceFileName);`
- **exit** — IF (UPPERCASE(SourceFileName) = UPPERCASE(TargetFileName)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:362` — `EXIT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:368` — `ClientFileHelper.Delete(SourceFileName);`

---

### Codeunit 419.ServerTempFileName

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Table 5062.ExportAttachmentToServerFile → Codeunit 419.ServerTempFileName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5051.FindInteractTmplSetupCaption

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5051.CopyFieldsToCampaignEntry → Codeunit 5051.FindInteractTmplSetupCaption
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5122 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:482` — `InteractionTmplSetup.GET;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5051.txt:535` — `EXIT(InteractTmplSetupCaption);`

---

### Codeunit 5052.InteractionEMail

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5052.InteractionEMail
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5050 | READ | 2 |
| Table 5051 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (InteractLogEntry."Contact Alt. Address Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:187` — `Cont.GET(InteractLogEntry."Contact No.");`
- **exit** — IF (InteractLogEntry."Contact Alt. Address Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:188` — `EXIT(Cont."E-Mail");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:190` — `ContAltAddr.GET(InteractLogEntry."Contact No.",InteractLogEntry."Contact Alt. Address Code");`
- **exit** — IF (ContAltAddr."E-Mail" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:192` — `EXIT(ContAltAddr."E-Mail");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:194` — `Cont.GET(InteractLogEntry."Contact No.");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5052.txt:195` — `EXIT(Cont."E-Mail");`

---

### Codeunit 5054.IsWordDocumentExtension

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.IsWordDocumentExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ((UPPERCASE(FileExtension) <> 'DOC') AND
         (UPPERCASE(FileExtension) <> 'DOCX') AND
         (UPPERCASE(FileExtension) <> '.DOC') AND
         (UPPERCASE(FileExtension) <> '.DOCX')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:949` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:951` — `EXIT(TRUE);`

---

### Codeunit 5054.Merge

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:148-149` — `TempDeliverySorter.SETCURRENTKEY(
        "Attachment No.","Correspondence Type",Subject,"Send Word Docs. as Attmt.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:150` — `TempDeliverySorter.SETFILTER("Correspondence Type",'<>0');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:151` — `NoOfRecords := TempDeliverySorter.COUNT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:152` — `TempDeliverySorter.FIND('-');`
- **record_write** — IF (NOT FirstRecord AND
           ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR
            (TempDeliverySorter."Correspondence Type" <> LastCorrType) OR
            (TempDeliverySorter.Subject <> LastSubject) OR
            (TempDeliverySorter."Send Word Docs. as Attmt." <> LastSendWordDocsAsAttmt))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:173` — `TempDeliverySorter2.DELETEALL;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:179` — `TempDeliverySorter2.INSERT;`

---

### Table 5062.ExportAttachmentToClientFile

- Depth: 4
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Table 5062.ExportAttachmentToClientFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5079 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5062.txt:151` — `RMSetup.GET;`
- **record_validation** — IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table5062.txt:153` — `RMSetup.TESTFIELD("Attachment Storage Location");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table5062.txt:167` — `EXIT(Success)`

---

### Codeunit 397.CreateAndSendMessage

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 397.NewMessage → Codeunit 397.CreateAndSendMessage
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit397.txt:44` — `EXIT(Send);`

---

### Codeunit 419.ClientDirectoryExists

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.DeleteClientDirectory → Codeunit 419.ClientDirectoryExists
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:306` — `EXIT(DirectoryHelper.Exists(DirectoryPath));`

---

### Codeunit 419.CreateClientDirectory

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CreateClientTempSubDirectory → Codeunit 419.CreateClientDirectory
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.CreateFileNameWithExtension

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName → Codeunit 419.CreateFileNameWithExtension
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 419.DeleteClientFile

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.CreateClientTempSubDirectory → Codeunit 419.DeleteClientFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT ClientFileHelper.Exists(FilePath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:288` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:290` — `ClientFileHelper.Delete(FilePath);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:291` — `EXIT(TRUE);`

---

### Codeunit 419.DeleteServerFile

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Table 5062.ExportAttachmentToClientFile → Codeunit 419.DeleteServerFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (NOT EXISTS(FilePath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:384` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:386` — `ServerFileHelper.Delete(FilePath);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:387` — `EXIT(TRUE);`

---

### Codeunit 419.DownloadTempFile

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName → Codeunit 419.DownloadTempFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:163` — `EXIT(FileName);`

---

### Codeunit 419.GetDirectoryName

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.ClientTempFileName → Codeunit 419.GetDirectoryName
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (FileName = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:430` — `EXIT(FileName);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:433` — `EXIT(PathHelper.GetDirectoryName(FileName));`

---

### Codeunit 419.Magicpath

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Table 5062.ExportAttachmentToClientFile → Codeunit 419.Magicpath
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:227` — `EXIT('<TEMP>');`

---

### Codeunit 419.ValidateClientPath

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 419.MoveFile → Codeunit 419.ValidateClientPath
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (FilePath = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:677` — `EXIT;`
- **exit** — IF (DirectoryHelper.Exists(FilePath)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:679` — `EXIT;`
- **error** — IF (CONFIRM(CreatePathQst,TRUE,FilePath)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit419.txt:684` — `ERROR('');`

---

### Codeunit 5054.ExecuteMerge

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ExecuteMerge
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 12

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5062 | READ | 5 |
| Table 5065 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (TempDeliverySorter.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:237` — `NoOfRecords := TempDeliverySorter.COUNT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:239` — `Attachment.GET(TempDeliverySorter."Attachment No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:240` — `Attachment.CALCFIELDS(Attachment);`
- **exit** — IF (NOT DocumentContainMergefields(Attachment)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:245` — `EXIT;`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:255` — `TempDeliverySorter.FIND('-');`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:256` — `Attachment.GET(TempDeliverySorter."Attachment No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:257` — `Attachment.CALCFIELDS(Attachment);`
- **error** — IF (NOT IsWordDocumentExtension(Attachment."File Extension")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:259` — `ERROR(STRSUBSTNO(Text010,Attachment.TABLECAPTION,Attachment."No.",Attachment.FIELDCAPTION("File Extension")));`
- **error** — IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:262` — `ERROR(Text011);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:265` — `Attachment.CALCFIELDS("Merge Source");`
- **record_lookup** — IF (Attachment."Merge Source".HASVALUE) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:279-280` — `REPEAT
          InteractLogEntry.GET(TempDeliverySorter."No.");`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:354` — `COMMIT;`

---

### Codeunit 5054.ImportMergeSourceFile

- Depth: 5
- Call path: Report 50230 → Codeunit 5051.LogDocument → Codeunit 5051.LogInteraction → Codeunit 5052.Send → Codeunit 5054.Merge → Codeunit 5054.ImportMergeSourceFile
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5062 | MODIFY | 1 |
| Table 5062 | READ | 2 |
| Table 5062 | WRITE | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:821` — `Attachment.GET(AttachmentNo);`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:822` — `Attachment.CALCFIELDS("Merge Source");`
- **exit** — IF (NOT Attachment."Merge Source".HASVALUE) THEN → IF (NOT DocumentContainMergefields(Attachment)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:825` — `EXIT;`
- **record_write** — IF (NOT Attachment."Merge Source".HASVALUE) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5054.txt:831` — `Attachment.MODIFY;`

---

## 4. Condition-to-data lineage

### Report 50230.AddBufferEntry

IF condition: SalesShipmentBuffer.FIND('-')
- Source: Report50230.txt:1176
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50230.CorrectShipment

IF condition: SalesCrMemoLine.FIND('-')
- Source: Report50230.txt:1165
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50230.DocumentCaption

IF condition: "Sales Cr.Memo Header"."Prepayment Credit Memo"
- Source: Report50230.txt:1198
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50230.FindPostedShipmentDate

IF condition: "Sales Cr.Memo Line"."Return Receipt No." <> ''
- Source: Report50230.txt:1032
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")
- Source: Report50230.txt:1033
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Sales Cr.Memo Header"."Return Order No." = ''
- Source: Report50230.txt:1035
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True -> IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) = True
  - Incoming path 2: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True -> IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) = False
  - Incoming path 3: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Sales Cr.Memo Line".Type
- Source: Report50230.txt:1038
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesShipmentBuffer.FIND('-')
- Source: Report50230.txt:1052
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True -> IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) = True -> IF ("Sales Cr.Memo Header"."Return Order No." = '') = True -> CASE "Sales Cr.Memo Line".Type IN ("Sales Cr.Memo Line".Type::Item)
  - Incoming path 2: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True -> IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) = True -> IF ("Sales Cr.Memo Header"."Return Order No." = '') = True -> CASE "Sales Cr.Memo Line".Type IN ("Sales Cr.Memo Line".Type::"G/L Account","Sales Cr.Memo Line".Type::R…
  - Incoming path 3: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True -> IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) = True -> IF ("Sales Cr.Memo Header"."Return Order No." = '') = True -> CASE "Sales Cr.Memo Line".Type IN ("Sales Cr.Memo Line".Type::" ")
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesShipmentBuffer.NEXT = 0
- Source: Report50230.txt:1054
- Table field references:
  - SalesShipmentBuffer.NEXT: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True -> IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) = True -> IF ("Sales Cr.Memo Header"."Return Order No." = '') = True -> CASE "Sales Cr.Memo Line".Type IN ("Sales Cr.Memo Line".Type::Item) -> IF (SalesShipmentBuffer.FIND('-')) = True
    - Unresolved incoming values: SalesShipmentBuffer.NEXT
  - Incoming path 2: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True -> IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) = True -> IF ("Sales Cr.Memo Header"."Return Order No." = '') = True -> CASE "Sales Cr.Memo Line".Type IN ("Sales Cr.Memo Line".Type::"G/L Account","Sales Cr.Memo Line".Type::R… -> IF (SalesShipmentBuffer.FIND('-')) = True
    - Unresolved incoming values: SalesShipmentBuffer.NEXT
  - Incoming path 3: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True -> IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) = True -> IF ("Sales Cr.Memo Header"."Return Order No." = '') = True -> CASE "Sales Cr.Memo Line".Type IN ("Sales Cr.Memo Line".Type::" ") -> IF (SalesShipmentBuffer.FIND('-')) = True
    - Unresolved incoming values: SalesShipmentBuffer.NEXT
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesShipmentBuffer.Quantity <> "Sales Cr.Memo Line".Quantity
- Source: Report50230.txt:1061
- Table field references:
  - SalesShipmentBuffer -> Table 7190 (Sales Shipment Buffer).Quantity [Field 7, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True -> IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) = True -> IF ("Sales Cr.Memo Header"."Return Order No." = '') = True -> CASE "Sales Cr.Memo Line".Type IN ("Sales Cr.Memo Line".Type::Item) -> IF (SalesShipmentBuffer.FIND('-')) = True -> IF (SalesShipmentBuffer.NEXT = 0) = True
    - Unresolved incoming values: SalesShipmentBuffer.Quantity
  - Incoming path 2: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True -> IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) = True -> IF ("Sales Cr.Memo Header"."Return Order No." = '') = True -> CASE "Sales Cr.Memo Line".Type IN ("Sales Cr.Memo Line".Type::"G/L Account","Sales Cr.Memo Line".Type::R… -> IF (SalesShipmentBuffer.FIND('-')) = True -> IF (SalesShipmentBuffer.NEXT = 0) = True
    - Unresolved incoming values: SalesShipmentBuffer.Quantity
  - Incoming path 3: IF ("Sales Cr.Memo Line"."Return Receipt No." <> '') = True -> IF (ReturnReceiptHeader.GET("Sales Cr.Memo Line"."Return Receipt No.")) = True -> IF ("Sales Cr.Memo Header"."Return Order No." = '') = True -> CASE "Sales Cr.Memo Line".Type IN ("Sales Cr.Memo Line".Type::" ") -> IF (SalesShipmentBuffer.FIND('-')) = True -> IF (SalesShipmentBuffer.NEXT = 0) = True
    - Unresolved incoming values: SalesShipmentBuffer.Quantity
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50230.GenerateBufferFromShipment

IF condition: SalesCrMemoHeader.FIND('-')
- Source: Report50230.txt:1112
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesCrMemoLine2.FIND('-')
- Source: Report50230.txt:1119
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesCrMemoHeader.FIND('-')) = True
  - Incoming path 2: IF (SalesCrMemoHeader.FIND('-')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnReceiptLine.FIND('-')
- Source: Report50230.txt:1134
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesCrMemoHeader.FIND('-')) = True -> IF (SalesCrMemoLine2.FIND('-')) = True
  - Incoming path 2: IF (SalesCrMemoHeader.FIND('-')) = False -> IF (SalesCrMemoLine2.FIND('-')) = True
  - Incoming path 3: IF (SalesCrMemoHeader.FIND('-')) = True -> IF (SalesCrMemoLine2.FIND('-')) = False
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ReturnReceiptLine.Quantity) <= ABS(TotalQuantity - SalesCrMemoLine.Quantity)
- Source: Report50230.txt:1138
- Table field references:
  - ReturnReceiptLine -> Table 6661 (Return Receipt Line).Quantity [Field 15, Decimal]
  - SalesCrMemoLine -> Table 115 (Sales Cr.Memo Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesCrMemoHeader.FIND('-')) = True -> IF (SalesCrMemoLine2.FIND('-')) = True -> IF (ReturnReceiptLine.FIND('-')) = True
    - Unresolved incoming values: ReturnReceiptLine.Quantity, TotalQuantity, SalesCrMemoLine.Quantity
  - Incoming path 2: IF (SalesCrMemoHeader.FIND('-')) = False -> IF (SalesCrMemoLine2.FIND('-')) = True -> IF (ReturnReceiptLine.FIND('-')) = True
    - Unresolved incoming values: ReturnReceiptLine.Quantity, TotalQuantity, SalesCrMemoLine.Quantity
  - Incoming path 3: IF (SalesCrMemoHeader.FIND('-')) = True -> IF (SalesCrMemoLine2.FIND('-')) = False -> IF (ReturnReceiptLine.FIND('-')) = True
    - Unresolved incoming values: ReturnReceiptLine.Quantity, TotalQuantity, SalesCrMemoLine.Quantity
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ReturnReceiptLine.Quantity) > ABS(TotalQuantity)
- Source: Report50230.txt:1141
- Table field references:
  - ReturnReceiptLine -> Table 6661 (Return Receipt Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesCrMemoHeader.FIND('-')) = True -> IF (SalesCrMemoLine2.FIND('-')) = True -> IF (ReturnReceiptLine.FIND('-')) = True -> IF (ABS(ReturnReceiptLine.Quantity) <= ABS(TotalQuantity - SalesCrMemoLine.Quantity)) = False
    - Unresolved incoming values: ReturnReceiptLine.Quantity, TotalQuantity
  - Incoming path 2: IF (SalesCrMemoHeader.FIND('-')) = False -> IF (SalesCrMemoLine2.FIND('-')) = True -> IF (ReturnReceiptLine.FIND('-')) = True -> IF (ABS(ReturnReceiptLine.Quantity) <= ABS(TotalQuantity - SalesCrMemoLine.Quantity)) = False
    - Unresolved incoming values: ReturnReceiptLine.Quantity, TotalQuantity
  - Incoming path 3: IF (SalesCrMemoHeader.FIND('-')) = True -> IF (SalesCrMemoLine2.FIND('-')) = False -> IF (ReturnReceiptLine.FIND('-')) = True -> IF (ABS(ReturnReceiptLine.Quantity) <= ABS(TotalQuantity - SalesCrMemoLine.Quantity)) = False
    - Unresolved incoming values: ReturnReceiptLine.Quantity, TotalQuantity
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReturnReceiptHeader.GET(ReturnReceiptLine."Document No.")
- Source: Report50230.txt:1149
- Table field references:
  - ReturnReceiptLine -> Table 6661 (Return Receipt Line).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesCrMemoHeader.FIND('-')) = True -> IF (SalesCrMemoLine2.FIND('-')) = True -> IF (ReturnReceiptLine.FIND('-')) = True -> IF (ABS(ReturnReceiptLine.Quantity) <= ABS(TotalQuantity - SalesCrMemoLine.Quantity)) = False -> IF (ABS(ReturnReceiptLine.Quantity) > ABS(TotalQuantity)) = True
    - Unresolved incoming values: ReturnReceiptLine."Document No."
  - Incoming path 2: IF (SalesCrMemoHeader.FIND('-')) = False -> IF (SalesCrMemoLine2.FIND('-')) = True -> IF (ReturnReceiptLine.FIND('-')) = True -> IF (ABS(ReturnReceiptLine.Quantity) <= ABS(TotalQuantity - SalesCrMemoLine.Quantity)) = False -> IF (ABS(ReturnReceiptLine.Quantity) > ABS(TotalQuantity)) = True
    - Unresolved incoming values: ReturnReceiptLine."Document No."
  - Incoming path 3: IF (SalesCrMemoHeader.FIND('-')) = True -> IF (SalesCrMemoLine2.FIND('-')) = False -> IF (ReturnReceiptLine.FIND('-')) = True -> IF (ABS(ReturnReceiptLine.Quantity) <= ABS(TotalQuantity - SalesCrMemoLine.Quantity)) = False -> IF (ABS(ReturnReceiptLine.Quantity) > ABS(TotalQuantity)) = True
    - Unresolved incoming values: ReturnReceiptLine."Document No."
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Report 50230.GenerateBufferFromValueEntry

IF condition: ValueEntry.FIND('-')
- Source: Report50230.txt:1082
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5051.FindInteractTmplCode

IF condition: InteractionTmplSetup.GET
- Source: Codeunit5051.txt:327
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InteractionTmplSetup.GET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: DocumentType
- Source: Codeunit5051.txt:328
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5051.LogDocument

IF condition: InteractTmplCode = ''
- Source: Codeunit5051.txt:264
- Assignment provenance: path_specific; symbolic only, not evaluated
    - InteractTmplCode := FindInteractTmplCode(DocumentType) (source line 263)
      - Upstream DocumentType has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InteractTmplLanguage.FINDFIRST
- Source: Codeunit5051.txt:270
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True
    - Unresolved incoming values: InteractTmplLanguage.FINDFIRST
  - Incoming path 2: IF (InteractTmplCode = '') = False
    - Unresolved incoming values: InteractTmplLanguage.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Description = ''
- Source: Codeunit5051.txt:273
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True
    - Unresolved incoming values: Description
  - Incoming path 2: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True
    - Unresolved incoming values: Description
  - Incoming path 3: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = False
    - Unresolved incoming values: Description
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: AccountTableNo
- Source: Codeunit5051.txt:276
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FINDFIRST
- Source: Codeunit5051.txt:291
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer)
    - Unresolved incoming values: FINDFIRST
  - Incoming path 2: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo unmatched
    - Unresolved incoming values: FINDFIRST
  - Incoming path 3: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer)
    - Unresolved incoming values: FINDFIRST
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalespersonCode = ''
- Source: Codeunit5051.txt:299
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True
    - Unresolved incoming values: SalespersonCode
  - Incoming path 2: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo unmatched -> IF (NOT FINDFIRST) = True
    - Unresolved incoming values: SalespersonCode
  - Incoming path 3: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True
    - Unresolved incoming values: SalespersonCode
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CampaignNo <> ''
- Source: Codeunit5051.txt:318
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True -> IF (SalespersonCode = '') = True
    - Unresolved incoming values: CampaignNo
  - Incoming path 2: IF (InteractTmplCode = '') = True -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo unmatched -> IF (NOT FINDFIRST) = True -> IF (SalespersonCode = '') = True
    - Unresolved incoming values: CampaignNo
  - Incoming path 3: IF (InteractTmplCode = '') = False -> IF (InteractTmplLanguage.FINDFIRST) = True -> IF (Description = '') = True -> CASE AccountTableNo IN (DATABASE::Customer) -> IF (NOT FINDFIRST) = True -> IF (SalespersonCode = '') = True
    - Unresolved incoming values: CampaignNo
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 330.FindCurrency

IF condition: (CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)
- Source: Table330.txt:323
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CurrencyCode2, CacheNo, CurrencyCode, Date2, Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Date = 0D
- Source: Table330.txt:326
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ((CurrencyCode2[CacheNo] = CurrencyCode) AND (Date2[CacheNo] = Date)) = False
    - Unresolved incoming values: Date
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 560.TranslateDescription

IF condition: VATClauseTranslation.GET(Code,Language)
- Source: Table560.txt:47
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Code, Language
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATClauseTranslation.Description <> ''
- Source: Table560.txt:48
- Table field references:
  - VATClauseTranslation -> Table 561 (VAT Clause Translation).Description [Field 3, Text250]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (VATClauseTranslation.GET(Code,Language)) = True
    - Unresolved incoming values: VATClauseTranslation.Description
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: VATClauseTranslation."Description 2" <> ''
- Source: Table560.txt:50
- Table field references:
  - VATClauseTranslation -> Table 561 (VAT Clause Translation).Description 2 [Field 4, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (VATClauseTranslation.GET(Code,Language)) = True -> IF (VATClauseTranslation.Description <> '') = True
    - Unresolved incoming values: VATClauseTranslation."Description 2"
  - Incoming path 2: IF (VATClauseTranslation.GET(Code,Language)) = True -> IF (VATClauseTranslation.Description <> '') = False
    - Unresolved incoming values: VATClauseTranslation."Description 2"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 8.GetLanguageID

IF condition: LanguageCode <> ''
- Source: Table8.txt:53
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GET(LanguageCode)
- Source: Table8.txt:54
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode <> '') = True
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 365.FormatAddr

IF condition: CountryCode = ''
- Source: Codeunit365.txt:37
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CountryCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Country."Contact Address Format"
- Source: Codeunit365.txt:45
- Table field references:
  - Country -> Table 9 (Country/Region).Contact Address Format [Field 9, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Country."Address Format"
- Source: Codeunit365.txt:86
- Table field references:
  - Country -> Table 9 (Country/Region).Address Format [Field 8, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContLineNo < PostCodeCityLineNo
- Source: Codeunit365.txt:98
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (CountryCode = '') = False -> CASE Country."Contact Address Format" unmatched -> CASE Country."Address Format" IN (Country."Address Format"::"Blank Line+Post Code+City")
    - Unresolved incoming values: ContLineNo, PostCodeCityLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5051.LogInteraction

IF condition: NOT Postponed
- Source: Codeunit5051.txt:160
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Postponed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SegLine."Campaign No." <> '') AND (NOT Postponed)
- Source: Codeunit5051.txt:162
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Campaign No. [Field 4, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True
    - Unresolved incoming values: SegLine."Campaign No.", Postponed
  - Incoming path 2: IF (NOT Postponed) = False
    - Unresolved incoming values: SegLine."Campaign No.", Postponed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CampaignEntry.FINDFIRST
- Source: Codeunit5051.txt:168
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True
    - Unresolved incoming values: CampaignEntry.FINDFIRST
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True
    - Unresolved incoming values: CampaignEntry.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CampaignEntry.FINDLAST
- Source: Codeunit5051.txt:172
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False
    - Unresolved incoming values: CampaignEntry.FINDLAST
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False
    - Unresolved incoming values: CampaignEntry.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AttachmentTemp.Attachment.HASVALUE
- Source: Codeunit5051.txt:184
- Table field references:
  - AttachmentTemp -> Table 5062 (Attachment).Attachment [Field 2, BLOB]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True
    - Unresolved incoming values: AttachmentTemp.Attachment
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True
    - Unresolved incoming values: AttachmentTemp.Attachment
  - Incoming path 3: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True
    - Unresolved incoming values: AttachmentTemp.Attachment
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")
- Source: Codeunit5051.txt:187
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Line No. [Field 2, Integer]
  - SegLine -> Table 5077 (Segment Line).Attachment No. [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True
    - Unresolved incoming values: SegLine."Line No.", SegLine."Attachment No."
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True
    - Unresolved incoming values: SegLine."Line No.", SegLine."Attachment No."
  - Incoming path 3: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True
    - Unresolved incoming values: SegLine."Line No.", SegLine."Attachment No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File"
- Source: Codeunit5051.txt:199
- Table field references:
  - MarketingSetup -> Table 5079 (Marketing Setup).Attachment Storage Type [Field 35, Option]
- Option member: Attachment Storage Type::Disk File - resolved; allowed values: Embedded, Disk File
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True
    - Unresolved incoming values: MarketingSetup."Attachment Storage Type"
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True
    - Unresolved incoming values: MarketingSetup."Attachment Storage Type"
  - Incoming path 3: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True
    - Unresolved incoming values: MarketingSetup."Attachment Storage Type"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Attachment."No." <> 0
- Source: Codeunit5051.txt:200
- Table field references:
  - Attachment -> Table 5062 (Attachment).No. [Field 1, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Postponed) = True -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True
    - Unresolved incoming values: Attachment."No."
  - Incoming path 2: IF (NOT Postponed) = False -> IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True
    - Unresolved incoming values: Attachment."No."
  - Incoming path 3: IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True
    - Unresolved incoming values: Attachment."No."
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FileName <> ''
- Source: Codeunit5051.txt:202
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True
    - FileName := Attachment.ConstDiskFileName (source line 201)
      - Upstream Attachment.ConstDiskFileName has no tracked assignment on this path
  - Incoming path 2: IF ((SegLine."Campaign No." <> '') AND (NOT Postponed)) = True -> IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True
    - FileName := Attachment.ConstDiskFileName (source line 201)
      - Upstream Attachment.ConstDiskFileName has no tracked assignment on this path
  - Incoming path 3: IF (CampaignEntry.FINDFIRST) = False -> IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True
    - FileName := Attachment.ConstDiskFileName (source line 201)
      - Upstream Attachment.ConstDiskFileName has no tracked assignment on this path
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SegLine."Line No." = 0
- Source: Codeunit5051.txt:208
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Line No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True
    - Unresolved incoming values: SegLine."Line No."
  - Incoming path 2: IF (CampaignEntry.FINDFIRST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True
    - Unresolved incoming values: SegLine."Line No."
  - Incoming path 3: IF (CampaignEntry.FINDLAST) = True -> IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True
    - Unresolved incoming values: SegLine."Line No."
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InteractLogEntry.FINDLAST
- Source: Codeunit5051.txt:211
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True -> IF (SegLine."Line No." = 0) = True
    - Unresolved incoming values: InteractLogEntry.FINDLAST
  - Incoming path 2: IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True -> IF (SegLine."Line No." = 0) = True
    - Unresolved incoming values: InteractLogEntry.FINDLAST
  - Incoming path 3: IF (AttachmentTemp.Attachment.HASVALUE) = True -> IF ((SegLine."Line No." <> 0) AND GET(SegLine."Attachment No.")) = True -> IF (MarketingSetup."Attachment Storage Type" = MarketingSetup."Attachment Storage Type"::"Disk File") = True -> IF (Attachment."No." <> 0) = True -> IF (FileName <> '') = True -> IF (SegLine."Line No." = 0) = True
    - Unresolved incoming values: InteractLogEntry.FINDLAST
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InterLogEntryCommentLineTmp.FINDSET
- Source: Codeunit5051.txt:230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE 
    - Unresolved incoming values: InterLogEntryCommentLineTmp.FINDSET
  - Incoming path 2: CASE  -> CASE 
    - Unresolved incoming values: InterLogEntryCommentLineTmp.FINDSET
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: InterLogEntryCommentLineTmp.FINDSET
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Deliver AND (SegLine."Correspondence Type" <> 0) AND (NOT Postponed)
- Source: Codeunit5051.txt:238
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Correspondence Type [Field 6, Option]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (InterLogEntryCommentLineTmp.FINDSET) = True -> CASE 
    - Unresolved incoming values: Deliver, SegLine."Correspondence Type", Postponed
  - Incoming path 2: CASE  -> CASE  -> IF (InterLogEntryCommentLineTmp.FINDSET) = True -> CASE 
    - Unresolved incoming values: Deliver, SegLine."Correspondence Type", Postponed
  - Incoming path 3: CASE  -> CASE  -> IF (InterLogEntryCommentLineTmp.FINDSET) = True -> CASE 
    - Unresolved incoming values: Deliver, SegLine."Correspondence Type", Postponed
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 365.GeneratePostCodeCity

CASE condition: Country."Address Format"
- Source: Codeunit365.txt:143
- Table field references:
  - Country -> Table 9 (Country/Region).Address Format [Field 8, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode <> ''
- Source: Codeunit365.txt:146
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"Post Code+City")
    - Unresolved incoming values: PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (County <> '') AND (PostCode <> '')
- Source: Codeunit365.txt:154
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+County+Post Code")
    - Unresolved incoming values: County, PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode = ''
- Source: Codeunit365.txt:159
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+County+Post Code") -> IF ((County <> '') AND (PostCode <> '')) = False
    - Unresolved incoming values: PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (County = '') AND (PostCode <> '')
- Source: Codeunit365.txt:163
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+County+Post Code") -> IF ((County <> '') AND (PostCode <> '')) = False -> IF (PostCode = '') = False
    - Unresolved incoming values: County, PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode <> ''
- Source: Codeunit365.txt:168
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"City+Post Code")
    - Unresolved incoming values: PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PostCode <> ''
- Source: Codeunit365.txt:176
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE Country."Address Format" IN (Country."Address Format"::"Blank Line+Post Code+City")
    - Unresolved incoming values: PostCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5051.CopyFieldsToCampaignEntry

IF condition: SegLine."Segment No." <> ''
- Source: Codeunit5051.txt:466
- Table field references:
  - SegLine -> Table 5077 (Segment Line).Segment No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SegLine."Segment No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CampaignEntry.Description = ''
- Source: Codeunit5051.txt:472
- Table field references:
  - CampaignEntry -> Table 5072 (Campaign Entry).Description [Field 3, Text50]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SegLine."Segment No." <> '') = False
    - CampaignEntry.Description := COPYSTR(FindInteractTmplSetupCaption(SegLine."Document Type"),1,MAXSTRLEN(CampaignEntry.Description)) (source line 470)
      - Upstream SegLine."Document Type" has no tracked assignment on this path
      - Depends on CampaignEntry.Description assigned COPYSTR(FindInteractTmplSetupCaption(SegLine."Document Type"),1,MAXSTRLEN(CampaignEntry.Description)) at line 470
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5051.TestFields

IF condition: "Document Type" = "Document Type"::" "
- Source: Codeunit5051.txt:395
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Campaign No." <> ''
- Source: Codeunit5051.txt:401
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::" ") = True
  - Incoming path 2: IF ("Document Type" = "Document Type"::" ") = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Correspondence Type"
- Source: Codeunit5051.txt:403
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Contact Alt. Address Code" <> ''
- Source: Codeunit5051.txt:405
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::" ") = False -> IF ("Campaign No." <> '') = False -> CASE "Correspondence Type" IN ("Correspondence Type"::"E-Mail")
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContAltAddr."E-Mail" = ''
- Source: Codeunit5051.txt:407
- Table field references:
  - ContAltAddr -> Table 5051 (Contact Alt. Address).E-Mail [Field 17, Text80]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::" ") = False -> IF ("Campaign No." <> '') = False -> CASE "Correspondence Type" IN ("Correspondence Type"::"E-Mail") -> IF ("Contact Alt. Address Code" <> '') = True
    - Unresolved incoming values: ContAltAddr."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Contact Alt. Address Code" <> ''
- Source: Codeunit5051.txt:412
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::" ") = False -> IF ("Campaign No." <> '') = False -> CASE "Correspondence Type" IN ("Correspondence Type"::Fax)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContAltAddr."Fax No." = ''
- Source: Codeunit5051.txt:414
- Table field references:
  - ContAltAddr -> Table 5051 (Contact Alt. Address).Fax No. [Field 19, Text30]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF ("Document Type" = "Document Type"::" ") = False -> IF ("Campaign No." <> '') = False -> CASE "Correspondence Type" IN ("Correspondence Type"::Fax) -> IF ("Contact Alt. Address Code" <> '') = True
    - Unresolved incoming values: ContAltAddr."Fax No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5052.Send

IF condition: DeliverySorter.FIND('-')
- Source: Codeunit5052.txt:70
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Attachment.GET(DeliverySorter."Attachment No.")
- Source: Codeunit5052.txt:74
- Table field references:
  - DeliverySorter -> Table 5074 (Delivery Sorter).Attachment No. [Field 2, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True
    - Unresolved incoming values: DeliverySorter."Attachment No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WordManagement.IsWordDocumentExtension(Attachment."File Extension")
- Source: Codeunit5052.txt:77
- Table field references:
  - Attachment -> Table 5062 (Attachment).File Extension [Field 5, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True
    - Unresolved incoming values: Attachment."File Extension"
  - Incoming path 2: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = False
    - Unresolved incoming values: Attachment."File Extension"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorterWord.FINDFIRST
- Source: Codeunit5052.txt:91
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True
    - Unresolved incoming values: TempDeliverySorterWord.FINDFIRST
  - Incoming path 2: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = False -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True
    - Unresolved incoming values: TempDeliverySorterWord.FINDFIRST
  - Incoming path 3: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = False
    - Unresolved incoming values: TempDeliverySorterWord.FINDFIRST
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorterOther.FIND('-')
- Source: Codeunit5052.txt:95
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True
  - Incoming path 2: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = False -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True
  - Incoming path 3: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = False -> IF (TempDeliverySorterWord.FINDFIRST) = True
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-Mail"
- Source: Codeunit5052.txt:101
- Table field references:
  - TempDeliverySorterOther -> Table 5074 (Delivery Sorter).Correspondence Type [Field 3, Option]
- Option member: Correspondence Type::E-Mail - resolved; allowed values: [, Hard Copy, E-Mail, Fax]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True
    - Unresolved incoming values: TempDeliverySorterOther."Correspondence Type"
  - Incoming path 2: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = False -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True
    - Unresolved incoming values: TempDeliverySorterOther."Correspondence Type"
  - Incoming path 3: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = False -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True
    - Unresolved incoming values: TempDeliverySorterOther."Correspondence Type"
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Mail.NewMessage(InteractionEMail(InteractLogEntry),'','',TempDeliverySorterOther.Subject,'',AttachmentFileFullName,FALSE)
- Source: Codeunit5052.txt:116
- Table field references:
  - TempDeliverySorterOther -> Table 5074 (Delivery Sorter).Subject [Field 4, Text50]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True -> IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-M…) = True
    - Unresolved incoming values: InteractLogEntry, TempDeliverySorterOther.Subject, AttachmentFileFullName
  - Incoming path 2: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = False -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True -> IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-M…) = True
    - Unresolved incoming values: InteractLogEntry, TempDeliverySorterOther.Subject, AttachmentFileFullName
  - Incoming path 3: IF (DeliverySorter.FIND('-')) = True -> IF (NOT Attachment.GET(DeliverySorter."Attachment No.")) = True -> IF (WordManagement.IsWordDocumentExtension(Attachment."File Extension")) = False -> IF (TempDeliverySorterWord.FINDFIRST) = True -> IF (TempDeliverySorterOther.FIND('-')) = True -> IF (TempDeliverySorterOther."Correspondence Type" = TempDeliverySorterOther."Correspondence Type"::"E-M…) = True
    - Unresolved incoming values: InteractLogEntry, TempDeliverySorterOther.Subject, AttachmentFileFullName
  - 7 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5062.ExportAttachmentToServerFile

IF condition: RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File"
- Source: Table5062.txt:225
- Table field references:
  - RMSetup -> Table 5079 (Marketing Setup).Attachment Storage Type [Field 35, Option]
- Option member: Attachment Storage Type::Disk File - resolved; allowed values: Embedded, Disk File
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RMSetup."Attachment Storage Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: "Storage Type"
- Source: Table5062.txt:228
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Attachment.HASVALUE
- Source: Table5062.txt:231
- Table field references:
  - Attachment.HASVALUE: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") = False -> CASE "Storage Type" IN ("Storage Type"::Embedded)
    - Unresolved incoming values: Attachment.HASVALUE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExportToFile = ''
- Source: Table5062.txt:233
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") = False -> CASE "Storage Type" IN ("Storage Type"::Embedded) -> IF (Attachment.HASVALUE) = True
    - Unresolved incoming values: ExportToFile
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExportToFile = ''
- Source: Table5062.txt:242
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") = False -> CASE "Storage Type" IN ("Storage Type"::"Disk File")
    - Unresolved incoming values: ExportToFile
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.BLOBExportToServerFile

IF condition: FILE.EXISTS(FilePath)
- Source: Codeunit419.txt:490
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.ClientTempFileName

IF condition: ERASE(ClientFileName)
- Source: Codeunit419.txt:134
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ClientFileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.CreateClientTempSubDirectory

IF condition: ERASE(ServerFileName)
- Source: Codeunit419.txt:149
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ServerFileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.DeleteClientDirectory

IF condition: ClientDirectoryExists(DirectoryPath)
- Source: Codeunit419.txt:317
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectoryPath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.MoveFile

IF condition: NOT ClientFileHelper.Exists(SourceFileName)
- Source: Codeunit419.txt:358
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SourceFileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: UPPERCASE(SourceFileName) = UPPERCASE(TargetFileName)
- Source: Codeunit419.txt:361
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ClientFileHelper.Exists(SourceFileName)) = True
    - Unresolved incoming values: SourceFileName, TargetFileName
  - Incoming path 2: IF (NOT ClientFileHelper.Exists(SourceFileName)) = False
    - Unresolved incoming values: SourceFileName, TargetFileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5051.FindInteractTmplSetupCaption

CASE condition: DocumentType
- Source: Codeunit5051.txt:483
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5052.InteractionEMail

IF condition: InteractLogEntry."Contact Alt. Address Code" = ''
- Source: Codeunit5052.txt:186
- Table field references:
  - InteractLogEntry -> Table 5065 (Interaction Log Entry).Contact Alt. Address Code [Field 28, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: InteractLogEntry."Contact Alt. Address Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ContAltAddr."E-Mail" <> ''
- Source: Codeunit5052.txt:191
- Table field references:
  - ContAltAddr -> Table 5051 (Contact Alt. Address).E-Mail [Field 17, Text80]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (InteractLogEntry."Contact Alt. Address Code" = '') = True
    - Unresolved incoming values: ContAltAddr."E-Mail"
  - Incoming path 2: IF (InteractLogEntry."Contact Alt. Address Code" = '') = False
    - Unresolved incoming values: ContAltAddr."E-Mail"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.IsWordDocumentExtension

IF condition: (UPPERCASE(FileExtension) <> 'DOC') AND          (UPPERCASE(FileExtension) <> 'DOCX') AND          (UPPERCASE(FileExtension) <> '.DOC') AND          (UPPERCASE(FileExtension) <> '.DOCX')
- Source: Codeunit5054.txt:944
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FileExtension
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.Merge

IF condition: WordApplication.Documents.Count > 0
- Source: Codeunit5054.txt:155
- Table field references:
  - WordApplication.Documents: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: WordApplication.Documents
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR             (TempDeliverySorter."Correspondence Type" <> LastCorrType) OR             (TempDeliverySorter.Subject <> LastSubject) OR             (…
- Source: Codeunit5054.txt:166
- Table field references:
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Attachment No. [Field 2, Integer]
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Correspondence Type [Field 3, Option]
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Subject [Field 4, Text50]
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Send Word Docs. as Attmt. [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WordApplication.Documents.Count > 0) = True
    - Unresolved incoming values: FirstRecord, TempDeliverySorter."Attachment No.", LastAttachmentNo, TempDeliverySorter."Correspondence Type", LastCorrType, TempDeliverySorter.Subject, LastSubject, TempDeliverySorter."Send Word Docs. as Attmt." (+1 more)
  - Incoming path 2: IF (WordApplication.Documents.Count > 0) = False
    - Unresolved incoming values: FirstRecord, TempDeliverySorter."Attachment No.", LastAttachmentNo, TempDeliverySorter."Correspondence Type", LastCorrType, TempDeliverySorter.Subject, LastSubject, TempDeliverySorter."Send Word Docs. as Attmt." (+1 more)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorter."Attachment No." <> LastAttachmentNo
- Source: Codeunit5054.txt:174
- Table field references:
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Attachment No. [Field 2, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True
    - Unresolved incoming values: TempDeliverySorter."Attachment No.", LastAttachmentNo
  - Incoming path 2: IF (WordApplication.Documents.Count > 0) = False -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True
    - Unresolved incoming values: TempDeliverySorter."Attachment No.", LastAttachmentNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorter2.FIND('-')
- Source: Codeunit5054.txt:188
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True
  - Incoming path 2: IF (WordApplication.Documents.Count > 0) = False -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True
  - Incoming path 3: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WordHided
- Source: Codeunit5054.txt:193
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True -> IF (TempDeliverySorter2.FIND('-')) = True
    - Unresolved incoming values: WordHided
  - Incoming path 2: IF (WordApplication.Documents.Count > 0) = False -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True -> IF (TempDeliverySorter2.FIND('-')) = True
    - Unresolved incoming values: WordHided
  - Incoming path 3: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = False -> IF (TempDeliverySorter2.FIND('-')) = True
    - Unresolved incoming values: WordHided
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WordApplication.BackgroundPrintingStatus <> 0
- Source: Codeunit5054.txt:197
- Table field references:
  - WordApplication.BackgroundPrintingStatus: unresolved (record_variable_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True -> IF (TempDeliverySorter2.FIND('-')) = True -> IF (WordHided) = False
    - Unresolved incoming values: WordApplication.BackgroundPrintingStatus
  - Incoming path 2: IF (WordApplication.Documents.Count > 0) = False -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = True -> IF (TempDeliverySorter2.FIND('-')) = True -> IF (WordHided) = False
    - Unresolved incoming values: WordApplication.BackgroundPrintingStatus
  - Incoming path 3: IF (WordApplication.Documents.Count > 0) = True -> IF (NOT FirstRecord AND            ((TempDeliverySorter."Attachment No." <> LastAttachmentNo) OR       …) = True -> IF (TempDeliverySorter."Attachment No." <> LastAttachmentNo) = False -> IF (TempDeliverySorter2.FIND('-')) = True -> IF (WordHided) = False
    - Unresolved incoming values: WordApplication.BackgroundPrintingStatus
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 5062.ExportAttachmentToClientFile

IF condition: RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File"
- Source: Table5062.txt:152
- Table field references:
  - RMSetup -> Table 5079 (Marketing Setup).Attachment Storage Type [Field 35, Option]
- Option member: Attachment Storage Type::Disk File - resolved; allowed values: Embedded, Disk File
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RMSetup."Attachment Storage Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExportToFile = ''
- Source: Table5062.txt:159
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") = True
    - Unresolved incoming values: ExportToFile
  - Incoming path 2: IF (RMSetup."Attachment Storage Type" = RMSetup."Attachment Storage Type"::"Disk File") = False
    - Unresolved incoming values: ExportToFile
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.CreateClientDirectory

IF condition: NOT ClientDirectoryExists(DirectoryPath)
- Source: Codeunit419.txt:311
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: DirectoryPath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.CreateFileNameWithExtension

IF condition: Extension <> ''
- Source: Codeunit419.txt:690
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Extension
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Extension[1] <> '.'
- Source: Codeunit419.txt:691
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (Extension <> '') = True
    - Unresolved incoming values: Extension
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.DeleteClientFile

IF condition: NOT ClientFileHelper.Exists(FilePath)
- Source: Codeunit419.txt:287
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.DeleteServerFile

IF condition: NOT EXISTS(FilePath)
- Source: Codeunit419.txt:383
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.GetDirectoryName

IF condition: FileName = ''
- Source: Codeunit419.txt:429
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FileName
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 419.ValidateClientPath

IF condition: FilePath = ''
- Source: Codeunit419.txt:676
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DirectoryHelper.Exists(FilePath)
- Source: Codeunit419.txt:678
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FilePath = '') = True
    - Unresolved incoming values: FilePath
  - Incoming path 2: IF (FilePath = '') = False
    - Unresolved incoming values: FilePath
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(CreatePathQst,TRUE,FilePath)
- Source: Codeunit419.txt:681
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FilePath = '') = True -> IF (DirectoryHelper.Exists(FilePath)) = True
    - Unresolved incoming values: CreatePathQst, FilePath
  - Incoming path 2: IF (FilePath = '') = False -> IF (DirectoryHelper.Exists(FilePath)) = True
    - Unresolved incoming values: CreatePathQst, FilePath
  - Incoming path 3: IF (FilePath = '') = True -> IF (DirectoryHelper.Exists(FilePath)) = False
    - Unresolved incoming values: CreatePathQst, FilePath
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.ExecuteMerge

IF condition: TempDeliverySorter.FIND('-')
- Source: Codeunit5054.txt:236
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DocumentContainMergefields(Attachment)
- Source: Codeunit5054.txt:243
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True
    - Unresolved incoming values: Attachment
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False
    - Unresolved incoming values: Attachment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsWordDocumentExtension(Attachment."File Extension")
- Source: Codeunit5054.txt:258
- Table field references:
  - Attachment -> Table 5062 (Attachment).File Extension [Field 5, Text250]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = True
    - Unresolved incoming values: Attachment."File Extension"
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False -> IF (NOT DocumentContainMergefields(Attachment)) = True
    - Unresolved incoming values: Attachment."File Extension"
  - Incoming path 3: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = False
    - Unresolved incoming values: Attachment."File Extension"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Attachment.ExportAttachmentToClientFile(MainFileName)
- Source: Codeunit5054.txt:261
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True
    - Unresolved incoming values: MainFileName
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True
    - Unresolved incoming values: MainFileName
  - Incoming path 3: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = False -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True
    - Unresolved incoming values: MainFileName
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Attachment."Merge Source".HASVALUE
- Source: Codeunit5054.txt:266
- Table field references:
  - Attachment -> Table 5062 (Attachment).Merge Source [Field 13, BLOB]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - Incoming path 3: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = False -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TempDeliverySorter."Correspondence Type"
- Source: Codeunit5054.txt:283
- Table field references:
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Correspondence Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(WordInlineShape)
- Source: Codeunit5054.txt:309
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True
    - Unresolved incoming values: WordInlineShape
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True
    - Unresolved incoming values: WordInlineShape
  - Incoming path 3: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = False -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True
    - Unresolved incoming values: WordInlineShape
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(WordOLEFormat)
- Source: Codeunit5054.txt:312
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True
    - WordOLEFormat := WordInlineShape.OLEFormat (source line 311)
      - Upstream WordInlineShape.OLEFormat has no tracked assignment on this path
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = False -> IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True
    - WordOLEFormat := WordInlineShape.OLEFormat (source line 311)
      - Upstream WordInlineShape.OLEFormat has no tracked assignment on this path
  - Incoming path 3: IF (TempDeliverySorter.FIND('-')) = True -> IF (NOT DocumentContainMergefields(Attachment)) = False -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True
    - WordOLEFormat := WordInlineShape.OLEFormat (source line 311)
      - Upstream WordInlineShape.OLEFormat has no tracked assignment on this path
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(WordLinkFormat)
- Source: Codeunit5054.txt:314
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True -> IF (NOT ISNULL(WordOLEFormat)) = True
    - WordLinkFormat := WordInlineShape.LinkFormat (source line 310)
      - Upstream WordInlineShape.LinkFormat has no tracked assignment on this path
  - Incoming path 2: IF (NOT DocumentContainMergefields(Attachment)) = True -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True -> IF (NOT ISNULL(WordOLEFormat)) = True
    - WordLinkFormat := WordInlineShape.LinkFormat (source line 310)
      - Upstream WordInlineShape.LinkFormat has no tracked assignment on this path
  - Incoming path 3: IF (NOT DocumentContainMergefields(Attachment)) = False -> IF (NOT IsWordDocumentExtension(Attachment."File Extension")) = True -> IF (NOT Attachment.ExportAttachmentToClientFile(MainFileName)) = True -> IF (Attachment."Merge Source".HASVALUE) = True -> IF (NOT ISNULL(WordInlineShape)) = True -> IF (NOT ISNULL(WordOLEFormat)) = True
    - WordLinkFormat := WordInlineShape.LinkFormat (source line 310)
      - Upstream WordInlineShape.LinkFormat has no tracked assignment on this path
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: TempDeliverySorter."Correspondence Type"
- Source: Codeunit5054.txt:319
- Table field references:
  - TempDeliverySorter -> Table 5074 (Delivery Sorter).Correspondence Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempDeliverySorter.FIND('-')
- Source: Codeunit5054.txt:345
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE 
  - Incoming path 2: CASE  -> CASE  -> CASE 
  - Incoming path 3: CASE  -> CASE  -> CASE 
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Attachment."Merge Source".HASVALUE
- Source: Codeunit5054.txt:359
- Table field references:
  - Attachment -> Table 5062 (Attachment).Merge Source [Field 13, BLOB]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> CASE  -> IF (TempDeliverySorter.FIND('-')) = True -> CASE 
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - Incoming path 2: CASE  -> CASE  -> CASE  -> IF (TempDeliverySorter.FIND('-')) = True -> CASE 
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - Incoming path 3: CASE 
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(WordLinkFormat)
- Source: Codeunit5054.txt:364
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> CASE  -> IF (TempDeliverySorter.FIND('-')) = True -> CASE  -> IF (NOT Attachment."Merge Source".HASVALUE) = True -> CASE 
    - Unresolved incoming values: WordLinkFormat
  - Incoming path 2: CASE 
    - Unresolved incoming values: WordLinkFormat
  - Incoming path 3: CASE  -> CASE  -> IF (TempDeliverySorter.FIND('-')) = True -> CASE  -> IF (NOT Attachment."Merge Source".HASVALUE) = True -> CASE 
    - Unresolved incoming values: WordLinkFormat
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ISNULL(WordOLEFormat)
- Source: Codeunit5054.txt:366
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: WordOLEFormat
  - Incoming path 2: IF (TempDeliverySorter.FIND('-')) = True -> CASE  -> IF (NOT Attachment."Merge Source".HASVALUE) = True -> CASE  -> IF (NOT ISNULL(WordLinkFormat)) = True -> CASE 
    - Unresolved incoming values: WordOLEFormat
  - Incoming path 3: CASE 
    - Unresolved incoming values: WordOLEFormat
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5054.ImportMergeSourceFile

IF condition: NOT Attachment."Merge Source".HASVALUE
- Source: Codeunit5054.txt:823
- Table field references:
  - Attachment -> Table 5062 (Attachment).Merge Source [Field 13, BLOB]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NAVFIELDREF0.HASVALUE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DocumentContainMergefields(Attachment)
- Source: Codeunit5054.txt:824
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Attachment."Merge Source".HASVALUE) = True
    - Unresolved incoming values: Attachment
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 5076 — Segment Header | DELETE | 1 | 0 |
| Table 5100 — Communication Method | DELETEALL | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | DELETEALL | 1 | 0 |
| Table 561 — VAT Clause Translation | DELETEALL | 1 | 0 |
| Table 823 — Name/Value Buffer | DELETEALL | 1 | 0 |
| Table 5062 — Attachment | INSERT | 1 | 0 |
| Table 5065 — Interaction Log Entry | INSERT | 2 | 0 |
| Table 5072 — Campaign Entry | INSERT | 2 | 0 |
| Table 5075 — Logged Segment | INSERT | 1 | 0 |
| Table 5076 — Segment Header | INSERT | 1 | 0 |
| Table 5077 — Segment Line | INSERT | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | INSERT | 1 | 0 |
| Table 823 — Name/Value Buffer | INSERT | 1 | 0 |
| Table 5062 — Attachment | MODIFY | 3 | 0 |
| Table 5065 — Interaction Log Entry | MODIFY | 3 | 0 |
| Table 5077 — Segment Line | MODIFY | 3 | 0 |
| Table 325 — VAT Posting Setup | MODIFYALL | 1 | 0 |
| Table 112 — Sales Invoice Header | READ | 1 | 1 |
| Table 114 — Sales Cr.Memo Header | READ | 5 | 1 |
| Table 115 — Sales Cr.Memo Line | READ | 12 | 1 |
| Table 13 — Salesperson/Purchaser | READ | 3 | 1 |
| Table 2000000110 — Active Session | READ | 3 | 0 |
| Table 2000000120 — User | READ | 2 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 1 | 1 |
| Table 32 — Item Ledger Entry | READ | 1 | 1 |
| Table 325 — VAT Posting Setup | READ | 1 | 0 |
| Table 4 — Currency | READ | 1 | 0 |
| Table 480 — Dimension Set Entry | READ | 6 | 1 |
| Table 5050 — Contact | READ | 12 | 0 |
| Table 5051 — Contact Alt. Address | READ | 5 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | READ | 6 | 0 |
| Table 5062 — Attachment | READ | 18 | 0 |
| Table 5064 — Interaction Template | READ | 3 | 0 |
| Table 5065 — Interaction Log Entry | READ | 8 | 0 |
| Table 5071 — Campaign | READ | 1 | 0 |
| Table 5072 — Campaign Entry | READ | 12 | 0 |
| Table 5074 — Delivery Sorter | READ | 3 | 0 |
| Table 5075 — Logged Segment | READ | 4 | 0 |
| Table 5076 — Segment Header | READ | 1 | 0 |
| Table 5077 — Segment Line | READ | 10 | 0 |
| Table 5079 — Marketing Setup | READ | 10 | 0 |
| Table 5100 — Communication Method | READ | 1 | 0 |
| Table 5103 — Interaction Tmpl. Language | READ | 2 | 0 |
| Table 5122 — Interaction Template Setup | READ | 2 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | READ | 3 | 0 |
| Table 5201 — Alternative Address | READ | 1 | 0 |
| Table 560 — VAT Clause | READ | 1 | 1 |
| Table 561 — VAT Clause Translation | READ | 2 | 0 |
| Table 5714 — Responsibility Center | READ | 1 | 1 |
| Table 5802 — Value Entry | READ | 7 | 1 |
| Table 6660 — Return Receipt Header | READ | 2 | 1 |
| Table 6661 — Return Receipt Line | READ | 10 | 1 |
| Table 79 — Company Information | READ | 8 | 1 |
| Table 9 — Country/Region | READ | 3 | 0 |
| Table 91 — User Setup | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 3 | 1 |
| Table 18 — Customer | REF | 2 | 1 |
| Table 23 — Vendor | REF | 1 | 0 |
| Table 5050 — Contact | REF | 2 | 1 |
| Table 4 — Currency | RELATION | 2 | 0 |
| Table 114 — Sales Cr.Memo Header | SOURCE | 1 | 1 |
| Table 115 — Sales Cr.Memo Line | SOURCE | 1 | 1 |
| Table 5077 — Segment Line | VALIDATE | 2 | 0 |
| Table 110 — Sales Shipment Header | VAR | 3 | 0 |
| Table 112 — Sales Invoice Header | VAR | 4 | 1 |
| Table 114 — Sales Cr.Memo Header | VAR | 4 | 1 |
| Table 115 — Sales Cr.Memo Line | VAR | 5 | 1 |
| Table 120 — Purch. Rcpt. Header | VAR | 3 | 0 |
| Table 122 — Purch. Inv. Header | VAR | 3 | 0 |
| Table 124 — Purch. Cr. Memo Hdr. | VAR | 3 | 0 |
| Table 13 — Salesperson/Purchaser | VAR | 3 | 1 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 2000000110 — Active Session | VAR | 3 | 0 |
| Table 2000000120 — User | VAR | 1 | 0 |
| Table 23 — Vendor | VAR | 1 | 0 |
| Table 270 — Bank Account | VAR | 1 | 0 |
| Table 287 — Customer Bank Account | VAR | 1 | 0 |
| Table 288 — Vendor Bank Account | VAR | 1 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 1 | 1 |
| Table 32 — Item Ledger Entry | VAR | 1 | 1 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 3 | 0 |
| Table 38 — Purchase Header | VAR | 3 | 0 |
| Table 4 — Currency | VAR | 1 | 0 |
| Table 409 — SMTP Mail Setup | VAR | 1 | 0 |
| Table 480 — Dimension Set Entry | VAR | 2 | 1 |
| Table 50043 — Bayangan Sales Invoice Header | VAR | 2 | 1 |
| Table 5050 — Contact | VAR | 11 | 0 |
| Table 5051 — Contact Alt. Address | VAR | 5 | 0 |
| Table 5052 — Contact Alt. Addr. Date Range | VAR | 1 | 0 |
| Table 5054 — Contact Business Relation | VAR | 1 | 0 |
| Table 5062 — Attachment | VAR | 19 | 0 |
| Table 5064 — Interaction Template | VAR | 3 | 0 |
| Table 5065 — Interaction Log Entry | VAR | 9 | 0 |
| Table 5071 — Campaign | VAR | 1 | 0 |
| Table 5072 — Campaign Entry | VAR | 3 | 0 |
| Table 5074 — Delivery Sorter | VAR | 1 | 0 |
| Table 5075 — Logged Segment | VAR | 1 | 0 |
| Table 5076 — Segment Header | VAR | 2 | 0 |
| Table 5077 — Segment Line | VAR | 9 | 0 |
| Table 5079 — Marketing Setup | VAR | 5 | 0 |
| Table 5100 — Communication Method | VAR | 3 | 0 |
| Table 5103 — Interaction Tmpl. Language | VAR | 1 | 0 |
| Table 5107 — Sales Header Archive | VAR | 2 | 0 |
| Table 5109 — Purchase Header Archive | VAR | 3 | 0 |
| Table 5122 — Interaction Template Setup | VAR | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | VAR | 2 | 0 |
| Table 5200 — Employee | VAR | 3 | 0 |
| Table 5201 — Alternative Address | VAR | 2 | 0 |
| Table 560 — VAT Clause | VAR | 1 | 1 |
| Table 561 — VAT Clause Translation | VAR | 2 | 0 |
| Table 5714 — Responsibility Center | VAR | 2 | 1 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5744 — Transfer Shipment Header | VAR | 2 | 0 |
| Table 5746 — Transfer Receipt Header | VAR | 2 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 1 |
| Table 5900 — Service Header | VAR | 5 | 0 |
| Table 5965 — Service Contract Header | VAR | 2 | 0 |
| Table 5990 — Service Shipment Header | VAR | 3 | 0 |
| Table 5992 — Service Invoice Header | VAR | 2 | 0 |
| Table 5994 — Service Cr.Memo Header | VAR | 2 | 0 |
| Table 6650 — Return Shipment Header | VAR | 3 | 0 |
| Table 6660 — Return Receipt Header | VAR | 5 | 1 |
| Table 6661 — Return Receipt Line | VAR | 2 | 1 |
| Table 79 — Company Information | VAR | 6 | 1 |
| Table 8 — Language | VAR | 2 | 1 |
| Table 823 — Name/Value Buffer | VAR | 1 | 0 |
| Table 9 — Country/Region | VAR | 4 | 0 |
| Table 91 — User Setup | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 1 |
| Table 99008535 — TempBlob | VAR | 4 | 0 |
| Table 325 — VAT Posting Setup | WRITE | 1 | 0 |
| Table 5062 — Attachment | WRITE | 4 | 0 |
| Table 5065 — Interaction Log Entry | WRITE | 5 | 0 |
| Table 5072 — Campaign Entry | WRITE | 2 | 0 |
| Table 5075 — Logged Segment | WRITE | 1 | 0 |
| Table 5076 — Segment Header | WRITE | 2 | 0 |
| Table 5077 — Segment Line | WRITE | 4 | 0 |
| Table 5100 — Communication Method | WRITE | 1 | 0 |
| Table 5123 — Inter. Log Entry Comment Line | WRITE | 2 | 0 |
| Table 561 — VAT Clause Translation | WRITE | 1 | 0 |
| Table 823 — Name/Value Buffer | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 365.Company | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.Company | MODIFIED_STANDARD |
| Codeunit 365.FormatAddr | CHANGED | Codeunit 365.GeneratePostCodeCity | MODIFIED_STANDARD |
| Codeunit 365.RespCenter | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesCrMemoBillTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Codeunit 365.SalesCrMemoShipTo | MODIFIED_STANDARD | Codeunit 365.FormatAddr | CHANGED |
| Report 50230.InitLogInteraction | CUSTOM | Codeunit 5051.FindInteractTmplCode | STANDARD_UNCHANGED |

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

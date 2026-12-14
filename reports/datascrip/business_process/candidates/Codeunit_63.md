# NAV Business Process: Codeunit 63

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 63`
- Maximum call depth: `5`
- Procedures discovered: `107`
- CALL edges: `160`
- Procedures with condition analysis: `107`
- Table metadata loaded: `140`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 107 |
| Call edges | 160 |
| Tables referenced | 139 |
| Unresolved call targets | 0 |
| Table usage DELETE | 27 |
| Table usage DELETEALL | 18 |
| Table usage INSERT | 42 |
| Table usage MODIFY | 48 |
| Table usage READ | 1576 |
| Table usage REF | 461 |
| Table usage RELATION | 159 |
| Table usage SOURCE | 4 |
| Table usage VALIDATE | 69 |
| Table usage VAR | 997 |
| Table usage WRITE | 135 |
| Source effect commit | 2 |
| Source effect error | 7 |
| Source effect exit | 86 |
| Source effect record_calculation | 45 |
| Source effect record_filter | 224 |
| Source effect record_lookup | 34 |
| Source effect record_validation | 21 |
| Source effect record_write | 15 |

## 3. Procedure call paths

### Codeunit 63.ExplodeBOMCompLines

- Depth: 0
- Call path: Codeunit 63.ExplodeBOMCompLines
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 19

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 37 | MODIFY | 1 |
| Table 27 | READ | 1 |
| Table 30 | READ | 1 |
| Table 37 | READ | 3 |
| Table 90 | READ | 3 |
| Table 37 | VALIDATE | 8 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:104-105` — `WITH SalesLine DO BEGIN
        ToSalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:106` — `ToSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:107` — `ToSalesLine.SETRANGE("Document No.","Document No.");`
- **error** — IF (ToSalesLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:112` — `ERROR(Text003);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:116` — `FromBOMComp.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:117` — `FromBOMComp.SETRANGE("Parent Item No.","No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:118` — `FromBOMComp.FINDSET;`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:133` — `FromBOMComp.TESTFIELD("No.");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:134` — `ToSalesLine.VALIDATE("No.",FromBOMComp."No.");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (SalesHeader."Location Code" <> "Location Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:136` — `ToSalesLine.VALIDATE("Location Code","Location Code");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (FromBOMComp."Variant Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:138` — `ToSalesLine.VALIDATE("Variant Code",FromBOMComp."Variant Code");`
- **record_lookup** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (ToSalesLine.Type = ToSalesLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:141` — `Item.GET(FromBOMComp."No.");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (ToSalesLine.Type = ToSalesLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:142` — `ToSalesLine.VALIDATE("Unit of Measure Code",FromBOMComp."Unit of Measure Code");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (ToSalesLine.Type = ToSalesLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:144` — `ToSalesLine.VALIDATE(Owner, Owner);`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (ToSalesLine.Type = ToSalesLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:145-150` — `ToSalesLine.VALIDATE(Quantity,
                ROUND(
                  "Quantity (Base)" * FromBOMComp."Quantity per" *
                  UOMMgt.GetQtyPerUnitOfMeasure(Item,ToSalesLine."Unit of Measure Code") /
                  ToSalesLine."Qty. per Unit of Measure",
                  0.00001));`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (ToSalesLine.Type = ToSalesLine.Type::Item) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:152` — `ToSalesLine.VALIDATE(Quantity,"Quantity (Base)" * FromBOMComp."Quantity per");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (SalesHeader."Shipment Date" <> "Shipment Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:155` — `ToSalesLine.VALIDATE("Shipment Date","Shipment Date");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:164` — `ToSalesLine.INSERT;`
- **record_write** — IF (Selection = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit63.txt:173` — `ToSalesLine.MODIFY;`

---

### Codeunit 311.RaiseUpdateInterruptedError

- Depth: 1
- Call path: Codeunit 63 → Codeunit 311.RaiseUpdateInterruptedError
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **error** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:467` — `ERROR(Text000);`

---

### Codeunit 311.SalesLineCheck

- Depth: 1
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 378.InsertSalesExtText

- Depth: 1
- Call path: Codeunit 63.ExplodeBOMCompLines → Codeunit 378.InsertSalesExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | INSERT | 1 |
| Table 37 | READ | 3 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:233` — `ToSalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:234` — `ToSalesLine.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:235` — `ToSalesLine.SETRANGE("Document No.",SalesLine."Document No.");`
- **error** — IF (ToSalesLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:242` — `ERROR(Text000);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:248` — `TmpExtTextLine.RESET;`
- **record_write** — IF (TmpExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:258` — `ToSalesLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:262` — `TmpExtTextLine.DELETEALL;`

---

### Codeunit 378.SalesCheckIfAnyExtText

- Depth: 1
- Call path: Codeunit 63.ExplodeBOMCompLines → Codeunit 378.SalesCheckIfAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 156 | READ | 1 |
| Table 27 | READ | 1 |
| Table 279 | READ | 8 |
| Table 36 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:63` — `SalesLine.TESTFIELD("Document No.");`
- **record_lookup** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:64` — `SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.");`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:65` — `ExtTextHeader.SETRANGE("Table Name",SalesLine.Type);`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:66` — `ExtTextHeader.SETRANGE("No.",SalesLine."No.");`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:69` — `ExtTextHeader.SETRANGE("Sales Quote",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:71` — `ExtTextHeader.SETRANGE("Sales Blanket Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:73` — `ExtTextHeader.SETRANGE("Sales Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:75` — `ExtTextHeader.SETRANGE("Sales Invoice",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:77` — `ExtTextHeader.SETRANGE("Sales Return Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:79` — `ExtTextHeader.SETRANGE("Sales Credit Memo",TRUE);`
- **exit** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:81` — `EXIT(ReadLines(ExtTextHeader,SalesHeader."Document Date",SalesHeader."Language Code"));`

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 1
- Call path: Codeunit 63.ExplodeBOMCompLines → Codeunit 5402.GetQtyPerUnitOfMeasure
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

### Table 37.AutoReserve

- Depth: 1
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **commit** — IF (QtyToReserveBase <> 0) THEN → IF (NOT FullAutoReservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3336` — `COMMIT;`

---

### Codeunit 311.SalesLineShowWarning

- Depth: 2
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 2 |
| Table 79 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (SalesLine."Drop Shipment") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:121` — `EXIT(FALSE);`
- **exit** — IF (SalesLine.IsServiceItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:123` — `EXIT(FALSE);`
- **exit** — IF (SalesLine.FullQtyIsForAsmToOrder) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:125` — `EXIT(FALSE);`
- **exit** — IF (NOT ShowWarningForThisItem(SalesLine."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:127` — `EXIT(FALSE);`
- **record_lookup** — IF (OldSalesLine.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:132` — `CompanyInfo.GET;`
- **record_calculation** — IF (OldSalesLine.FIND) THEN → IF ((OldSalesLine."Document Type" = OldSalesLine."Document Type"::Order) AND
           (OldSalesLine."No." = SalesLine."No.") AND
           (OldSalesLine."Variant Code" = SalesLine."Variant Code") AND
           (OldSalesLine."Location Code" = SalesLine."Location Code") AND
           (OldSalesLine."Bin Code" = SalesLine."Bin Code") AND
           NOT OldSalesLine."Drop Shipment" AND
           (OldSalesLine."Shipment Date" <= LookAheadDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:146` — `OldSalesLine.CALCFIELDS("Reserved Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:155-165` — `EXIT(
        ShowWarning(
          SalesLine."No.",
          SalesLine."Variant Code",
          SalesLine."Location Code",
          SalesLine."Unit of Measure Code",
          SalesLine."Qty. per Unit of Measure",
          -SalesLine."Outstanding Quantity",
          OldItemNetChange,
          SalesLine."Shipment Date",
          OldSalesLine."Shipment Date",Recalculate));`

---

### Codeunit 311.ShowAndHandleAvailabilityPage

- Depth: 2
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAndHandleAvailabilityPage
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NOT GUIALLOWED) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:486` — `EXIT(FALSE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:495` — `COMMIT;`

---

### Codeunit 311.ShowAsmWarningYesNo

- Depth: 2
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAsmWarningYesNo
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 378.DeleteSalesLines

- Depth: 2
- Call path: Codeunit 63.ExplodeBOMCompLines → Codeunit 378.SalesCheckIfAnyExtText → Codeunit 378.DeleteSalesLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | DELETE | 1 |
| Table 37 | READ | 5 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:377` — `SalesLine2.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:378` — `SalesLine2.SETRANGE("Document No.",SalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:379` — `SalesLine2.SETRANGE("Attached to Line No.",SalesLine."Line No.");`
- **record_write** — IF (SalesLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:382-383` — `REPEAT
          SalesLine2.DELETE(TRUE);`
- **exit** — IF (SalesLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:385` — `EXIT(TRUE);`

---

### Codeunit 378.ReadLines

- Depth: 2
- Call path: Codeunit 63.ExplodeBOMCompLines → Codeunit 378.SalesCheckIfAnyExtText → Codeunit 378.ReadLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 279 | READ | 10 |
| Table 280 | READ | 6 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:444-445` — `ExtTextHeader.SETCURRENTKEY(
        "Table Name","No.","Language Code","All Language Codes","Starting Date","Ending Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:446` — `ExtTextHeader.SETRANGE("Starting Date",0D,DocDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:447` — `ExtTextHeader.SETFILTER("Ending Date",'%1..|%2',DocDate,0D);`
- **record_filter** — IF (LanguageCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:449` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:451` — `EXIT;`
- **record_filter** — IF (LanguageCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:453` — `ExtTextHeader.SETRANGE("Language Code",LanguageCode);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:455` — `ExtTextHeader.SETRANGE("All Language Codes",TRUE);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:456` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:458` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:462` — `ExtTextLine.SETRANGE("Table Name",ExtTextHeader."Table Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:463` — `ExtTextLine.SETRANGE("No.",ExtTextHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:464` — `ExtTextLine.SETRANGE("Language Code",ExtTextHeader."Language Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:465` — `ExtTextLine.SETRANGE("Text No.",ExtTextHeader."Text No.");`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:467` — `TmpExtTextLine.DELETEALL;`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:470` — `TmpExtTextLine.INSERT;`
- **exit** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit378.txt:472` — `EXIT(TRUE);`

---

### Codeunit 99000832.ReservQuantity

- Depth: 2
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000832.ReservQuantity
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.AutoReserve

- Depth: 2
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 3 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1204` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (StopReservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1226` — `EXIT;`
- **exit** — IF (RemainingQtyToReserveBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1244` — `EXIT;`

---

### Codeunit 99000845.SetSalesLine

- Depth: 2
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:125` — `TempTrackingSpecification.DELETEALL;`

---

### Table 37.ShowReservation

- Depth: 2
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Table 37.ShowReservation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 904.SalesLineCheckAvailShowWarning

- Depth: 2
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 311 | READ | 1 |
| Table 901 | READ | 3 |

**Source-level effects by branch**

- **exit** — IF (SalesLine."Qty. to Assemble to Order" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:766` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:768` — `SalesSetup.GET;`
- **exit** — IF (NOT SalesSetup."Stockout Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:770` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:777` — `TempAsmHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:779` — `AsmLine.SETRANGE("Document Type",AsmHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:780` — `AsmLine.SETRANGE("Document No.",AsmHeader."No.");`
- **exit** — IF (SalesLine.AsmToOrderExists(AsmHeader) AND NOT AsmLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table904.txt:782` — `EXIT(TransAvailAsmLinesToAsmLines(AsmHeader,TempAsmHeader,TempAsmLine,FALSE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:783` — `EXIT(TransAvailBOMCompToAsmLines(TempAsmHeader,TempAsmLine));`

---

### Codeunit 311.FetchCalculation

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAndHandleAvailabilityPage → Codeunit 311.FetchCalculation
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.ShowWarning

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Codeunit 311.ShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (NewItemNetChange >= 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:180` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:184` — `EXIT(InitialQtyAvailable + ItemNetChange - OldItemNetResChange < 0);`

---

### Codeunit 311.ShowWarningForThisItem

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Codeunit 311.ShowWarningForThisItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 6

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 311 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT Item.GET(ItemNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:506` — `EXIT(FALSE);`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::No (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:509` — `EXIT(FALSE);`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Yes (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:511` — `EXIT(TRUE);`
- **record_lookup** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Default (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:514` — `SalesSetup.GET;`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Default → IF (SalesSetup."Stockout Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:516` — `EXIT(TRUE);`
- **exit** — CASE (Item."Stockout Warning") = Item."Stockout Warning"::Default (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:517` — `EXIT(FALSE);`

---

### Codeunit 5790.AdjustedEndingDate

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Codeunit 5790.AdjustedEndingDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Source-level effects by branch**

- **exit** — IF (PeriodType = PeriodType::Day) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:379` — `EXIT(PeriodEnd);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:381` — `Date.SETRANGE("Period Type",PeriodType);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:382` — `Date.SETRANGE("Period Start",0D,PeriodEnd);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:383` — `Date.FINDLAST;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit5790.txt:384` — `EXIT(NORMALDATE(Date."Period End"));`

---

### Codeunit 905.ShowAvailability

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 905 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:515` — `AssemblySetup.GET;`
- **exit** — IF (NOT GUIALLOWED OR
         TempAssemblyLine.ISEMPTY OR
         (NOT AssemblySetup."Stockout Warning" AND NOT ShowPageEvenIfEnoughComponentsAvailable) OR
         NOT GetWarningMode) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:521` — `EXIT(FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:522` — `TmpAssemblyHeader.TESTFIELD("Item No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:523` — `Item.GET(TmpAssemblyHeader."Item No.");`

---

### Codeunit 99000830.SignFactor

- Depth: 3
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000830.SignFactor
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

### Codeunit 99000845.AutoReserveOneLine

- Depth: 3
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1259` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (RemainingQtyToReserveBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1262` — `EXIT;`

---

### Codeunit 99000845.CalculateRemainingQty

- Depth: 3
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.CalculateRemainingQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 14

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | READ | 1 |
| Table 246 | READ | 1 |
| Table 37 | READ | 1 |
| Table 39 | READ | 1 |
| Table 5406 | READ | 1 |
| Table 5407 | READ | 1 |
| Table 5741 | READ | 2 |
| Table 5902 | READ | 1 |
| Table 900 | READ | 1 |
| Table 901 | READ | 1 |
| Table 99000829 | READ | 1 |
| Table 1003 | REF | 1 |
| Table 246 | REF | 1 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5406 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 5902 | REF | 1 |
| Table 900 | REF | 1 |
| Table 901 | REF | 1 |
| Table 99000829 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2070` — `CalcReservEntry.TESTFIELD("Source Type");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2075` — `ForSalesLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Requisition Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2081` — `ForReqLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2087` — `ForPurchLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2093` — `ForProdOrderLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2099` — `ForProdOrderComp.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2105` — `ForAssemblyHeader.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2111` — `ForAssemblyLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2117` — `ForPlanningComponent.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Transfer Line" → CASE (CalcReservEntry."Source Subtype") = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2125` — `ForTransLine.CALCFIELDS("Reserved Quantity Outbnd.","Reserved Qty. Outbnd. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Transfer Line" → CASE (CalcReservEntry."Source Subtype") = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2131` — `ForTransLine.CALCFIELDS("Reserved Quantity Inbnd.","Reserved Qty. Inbnd. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2138` — `ForServiceLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_calculation** — CASE (CalcReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2144` — `ForJobPlanningLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **error** — CASE (CalcReservEntry."Source Type") ELSE (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2149` — `ERROR(Text003);`

---

### Codeunit 99000845.CallCalcReservedQtyOnPick

- Depth: 3
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000845.CallCalcReservedQtyOnPick
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |

---

### Codeunit 99000845.GetItemSetup

- Depth: 3
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000845.GetItemSetup
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 6502 | READ | 1 |
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3044` — `Item.GET(ReservEntry."Item No.");`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN → IF (Item."Item Tracking Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3046` — `ItemTrackingCode.GET(Item."Item Tracking Code")`
- **record_lookup** — IF (ReservEntry."Item No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3051` — `MfgSetup.GET;`

---

### Codeunit 99000845.SetPointerFilter

- Depth: 3
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000845.SetPointerFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2499-2502` — `ReservEntry.SETCURRENTKEY(
        "Source ID","Source Ref. No.","Source Type","Source Subtype",
        "Source Batch Name","Source Prod. Order Line","Reservation Status",
        "Shipment Date","Expected Receipt Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2503` — `ReservEntry.SETRANGE("Source ID",ReservEntry."Source ID");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2504` — `ReservEntry.SETRANGE("Source Ref. No.",ReservEntry."Source Ref. No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2505` — `ReservEntry.SETRANGE("Source Type",ReservEntry."Source Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2506` — `ReservEntry.SETRANGE("Source Subtype",ReservEntry."Source Subtype");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2507` — `ReservEntry.SETRANGE("Source Batch Name",ReservEntry."Source Batch Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2508` — `ReservEntry.SETRANGE("Source Prod. Order Line",ReservEntry."Source Prod. Order Line");`

---

### Codeunit 99000845.SetValueArray

- Depth: 3
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.SetValueArray
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Source-level effects by branch**

- **exit** — CASE (EntryStatus) = 0 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2457` — `EXIT(15);`
- **exit** — CASE (EntryStatus) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2479` — `EXIT(18);`
- **exit** — CASE (EntryStatus) = 2 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2486` — `EXIT(3);`
- **exit** — CASE (EntryStatus) = 3 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2492` — `EXIT(2);`

---

### Page 342.SetValues

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAndHandleAvailabilityPage → Page 342.SetValues
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 498.SetSalesLine

- Depth: 3
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Table 37.ShowReservation → Page 498.SetSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page498.txt:344` — `CurrentSalesLine.TESTFIELD("Job No.",'');`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page498.txt:345` — `CurrentSalesLine.TESTFIELD("Drop Shipment",FALSE);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page498.txt:346` — `CurrentSalesLine.TESTFIELD(Type,CurrentSalesLine.Type::Item);`
- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page498.txt:347` — `CurrentSalesLine.TESTFIELD("Shipment Date");`

---

### Table 37.AsmToOrderExists

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 37.AsmToOrderExists
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 1 |

**Source-level effects by branch**

- **exit** — IF (NOT ATOLink.AsmExistsForSalesLine(Rec)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4902` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4903` — `EXIT(AsmHeader.GET(ATOLink."Assembly Document Type",ATOLink."Assembly Document No."));`

---

### Table 37.FullQtyIsForAsmToOrder

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Table 37.FullQtyIsForAsmToOrder
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF ("Qty. to Asm. to Order (Base)" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4909` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4910` — `EXIT("Quantity (Base)" = "Qty. to Asm. to Order (Base)");`

---

### Table 37.IsServiceItem

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Table 37.IsServiceItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Source-level effects by branch**

- **exit** — IF (Type <> Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:5185` — `EXIT(FALSE);`
- **exit** — IF ("No." = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:5187` — `EXIT(FALSE);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:5189` — `EXIT(Item.Type = Item.Type::Service);`

---

### Table 37.QtyBaseOnATO

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Table 37.QtyBaseOnATO
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **exit** — IF (AsmToOrderExists(AsmHeader)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:4926` — `EXIT(AsmHeader."Quantity (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table37.txt:4927` — `EXIT(0);`

---

### Table 904.TransAvailAsmLinesToAsmLines

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | INSERT | 1 |
| Table 901 | READ | 5 |
| Table 901 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:849` — `FromAsmLine.SETRANGE("Document Type",FromAsmHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:850` — `FromAsmLine.SETRANGE("Document No.",FromAsmHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:851` — `FromAsmLine.SETRANGE(Type,FromAsmLine.Type::Item);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:864` — `ToAsmLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:867` — `EXIT(ShowAsmWarning);`

---

### Table 904.TransAvailBOMCompToAsmLines

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailBOMCompToAsmLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 4

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | INSERT | 1 |
| Table 90 | READ | 4 |
| Table 901 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:875` — `BOMComponent.SETRANGE("Parent Item No.",ToAsmHeader."Item No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:876` — `BOMComponent.SETRANGE(Type,BOMComponent.Type::Item);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:887` — `ToAsmLine.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:890` — `EXIT(ShowAsmWarning);`

---

### Table 904.TransAvailSalesLineToAsmHeader

- Depth: 3
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.AsmOrderCalculate

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 311.AsmOrderCalculate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |
| Table 900 | READ | 2 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:425` — `CompanyInfo.GET;`
- **record_calculation** — IF (OldAssemblyHeader.FIND) THEN → IF ((OldAssemblyHeader."Document Type" = OldAssemblyHeader."Document Type"::Order) AND
             (OldAssemblyHeader."No." = "No.") AND
             (OldAssemblyHeader."Item No." = "Item No.") AND
             (OldAssemblyHeader."Variant Code" = "Variant Code") AND
             (OldAssemblyHeader."Location Code" = "Location Code") AND
             (OldAssemblyHeader."Bin Code" = "Bin Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:437` — `OldAssemblyHeader.CALCFIELDS("Reserved Qty. (Base)");`

---

### Codeunit 311.Calculate

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Codeunit 311.ShowWarning → Codeunit 311.Calculate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 79 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:205` — `CompanyInfo.GET;`

---

### Codeunit 311.ConvertQty

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Codeunit 311.ShowWarning → Codeunit 311.ConvertQty
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:260` — `EXIT(ROUND(Qty / QtyPerUnitOfMeasure,0.00001));`

---

### Codeunit 311.FetchCalculation2

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAndHandleAvailabilityPage → Codeunit 311.FetchCalculation → Codeunit 311.FetchCalculation2
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.SetFilterOnItem

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Codeunit 311.ShowWarning → Codeunit 311.SetFilterOnItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 7

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 7 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:189` — `Item.GET(ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:190` — `Item.SETRANGE("No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:191` — `Item.SETRANGE("Variant Filter",ItemVariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:192` — `Item.SETRANGE("Location Filter",ItemLocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:193` — `Item.SETRANGE("Drop Shipment Filter",FALSE);`
- **record_filter** — IF (UseOrderPromise) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:196` — `Item.SETRANGE("Date Filter",0D,ShipmentDate)`
- **record_filter** — IF (UseOrderPromise) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:198` — `Item.SETRANGE("Date Filter",0D,WORKDATE);`

---

### Codeunit 905.AvailToPromise

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:575` — `AssemblyLine.SETFILTER("No.",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:576` — `AssemblyLine.SETFILTER("Quantity per",'<>%1',0);`

---

### Codeunit 905.GetWarningMode

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.GetWarningMode
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:648` — `EXIT(NOT WarningModeOff);`

---

### Codeunit 99000832.Caption

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Table 37.ShowReservation → Page 498.SetSalesLine → Codeunit 99000832.Caption
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.AutoReserveAssemblyHeader

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveAssemblyHeader
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 900 | READ | 3 |
| Table 900 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — IF (CalcAssemblyHeader.FIND(Search)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1552-1553` — `REPEAT
          CalcAssemblyHeader.CALCFIELDS("Reserved Qty. (Base)");`

---

### Codeunit 99000845.AutoReserveAssemblyLine

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveAssemblyLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 3 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — IF (CalcAssemblyLine.FIND(Search)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1581-1582` — `REPEAT
          CalcAssemblyLine.CALCFIELDS("Reserved Qty. (Base)");`

---

### Codeunit 99000845.AutoReserveItemLedgEntry

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveItemLedgEntry
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 14 | READ | 1 |
| Table 32 | READ | 3 |
| Table 32 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — IF (CalcItemLedgEntry.FIND(InvSearch)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1364-1365` — `REPEAT
          CalcItemLedgEntry.CALCFIELDS("Reserved Quantity");`

---

### Codeunit 99000845.AutoReserveJobPlanningLine

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveJobPlanningLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | READ | 3 |
| Table 1003 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — IF (CalcJobPlanningLine.FIND(Search)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1696-1697` — `REPEAT
          CalcJobPlanningLine.CALCFIELDS("Reserved Qty. (Base)");`

---

### Codeunit 99000845.AutoReservePlanningComp

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReservePlanningComp
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.AutoReserveProdOrderComp

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveProdOrderComp
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 3 |
| Table 5407 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — IF (CalcProdOrderComp.FIND(Search)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1522-1523` — `REPEAT
          CalcProdOrderComp.CALCFIELDS("Reserved Qty. (Base)");`

---

### Codeunit 99000845.AutoReserveProdOrderLine

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveProdOrderLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5406 | READ | 3 |
| Table 5406 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — IF (CalcProdOrderLine.FIND(Search)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1493-1494` — `REPEAT
          CalcProdOrderLine.CALCFIELDS("Reserved Qty. (Base)");`

---

### Codeunit 99000845.AutoReservePurchLine

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReservePurchLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |
| Table 39 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — IF (CalcPurchLine.FIND(Search)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1419-1420` — `REPEAT
          CalcPurchLine.CALCFIELDS("Reserved Qty. (Base)");`

---

### Codeunit 99000845.AutoReserveReqLine

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveReqLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.AutoReserveSalesLine

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 37 | READ | 3 |
| Table 37 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — IF (CalcSalesLine.FIND(Search)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1459-1460` — `REPEAT
          CalcSalesLine.CALCFIELDS("Reserved Qty. (Base)");`

---

### Codeunit 99000845.AutoReserveServLine

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveServLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5902 | READ | 3 |
| Table 5902 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — IF (CalcServiceLine.FIND(Search)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1667-1668` — `REPEAT
          CalcServiceLine.CALCFIELDS("Reserved Qty. (Base)");`

---

### Codeunit 99000845.AutoReserveTransLine

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveTransLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5741 | READ | 4 |
| Table 5741 | REF | 1 |

**Source-level effects by branch**

- **record_calculation** — IF (CalcTransLine.FIND(Search)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1617-1621` — `REPEAT
          CASE ReservSummEntryNo OF
            101: // Outbound
              BEGIN
                CalcTransLine.CALCFIELDS("Reserved Qty. Outbnd. (Base)");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1632-1634` — `102: // Inbound
              BEGIN
                CalcTransLine.CALCFIELDS("Reserved Qty. Inbnd. (Base)");`

---

### Codeunit 99000845.CalcReservedQtyOnPick

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000845.CallCalcReservedQtyOnPick → Codeunit 99000845.CalcReservedQtyOnPick
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 16

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 5 |
| Table 5767 | READ | 11 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3700` — `Item.SETRANGE("Location Filter","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3701` — `Item.SETRANGE("Variant Filter","Variant Code");`
- **record_filter** — IF ("Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3703` — `Item.SETRANGE("Lot No. Filter","Lot No.");`
- **record_filter** — IF ("Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3705` — `Item.SETRANGE("Serial No. Filter","Serial No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3706-3707` — `Item.CALCFIELDS(
          Inventory,"Reserved Qty. on Inventory");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3709-3711` — `WhseActivLine.SETCURRENTKEY(
          "Item No.","Bin Code","Location Code","Action Type","Variant Code",
          "Unit of Measure Code","Breakbulk No.","Activity Type","Lot No.","Serial No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3713` — `WhseActivLine.SETRANGE("Item No.","Item No.");`
- **record_filter** — IF (Location."Bin Mandatory") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3715` — `WhseActivLine.SETFILTER("Bin Code",'<>%1','');`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3716` — `WhseActivLine.SETRANGE("Location Code","Location Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3717-3718` — `WhseActivLine.SETFILTER(
          "Action Type",'%1|%2',WhseActivLine."Action Type"::" ",WhseActivLine."Action Type"::Take);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3719` — `WhseActivLine.SETRANGE("Variant Code","Variant Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3720` — `WhseActivLine.SETRANGE("Breakbulk No.",0);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3721-3722` — `WhseActivLine.SETFILTER(
          "Activity Type",'%1|%2',WhseActivLine."Activity Type"::Pick,WhseActivLine."Activity Type"::"Invt. Pick");`
- **record_filter** — IF ("Lot No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3724` — `WhseActivLine.SETRANGE("Lot No.","Lot No.");`
- **record_filter** — IF ("Serial No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3726` — `WhseActivLine.SETRANGE("Serial No.","Serial No.");`
- **record_calculation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3727` — `WhseActivLine.CALCSUMS("Qty. Outstanding (Base)");`

---

### Codeunit 99000855.AtSKU

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 498.UpdateReservFrom

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Table 37.ShowReservation → Page 498.SetSalesLine → Page 498.UpdateReservFrom
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 25

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | READ | 2 |
| Table 246 | READ | 2 |
| Table 37 | READ | 2 |
| Table 39 | READ | 2 |
| Table 5406 | READ | 2 |
| Table 5407 | READ | 2 |
| Table 5741 | READ | 3 |
| Table 5902 | READ | 2 |
| Table 83 | READ | 2 |
| Table 900 | READ | 2 |
| Table 901 | READ | 2 |
| Table 99000829 | READ | 2 |
| Table 1003 | REF | 1 |
| Table 246 | REF | 1 |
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

- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:748` — `SalesLine.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Sales Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:749` — `SalesLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:762` — `ReqLine.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Requisition Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:763` — `ReqLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:772` — `PurchLine.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Purchase Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:773` — `PurchLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:786` — `ItemJnlLine.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Item Journal Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:787` — `ItemJnlLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:796` — `ProdOrderLine.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:797` — `ProdOrderLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:806` — `ProdOrderComp.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:807` — `ProdOrderComp.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:816` — `AssemblyHeader.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Header" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:817` — `AssemblyHeader.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:826` — `AssemblyLine.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Assembly Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:827` — `AssemblyLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:836` — `PlanningComponent.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Planning Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:837` — `PlanningComponent.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:846` — `TransLine.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:848` — `TransLine.CALCFIELDS("Reserved Quantity Outbnd.","Reserved Qty. Outbnd. (Base)");`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Transfer Line" → IF (ReservEntry."Source Subtype" = 0) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:854` — `TransLine.CALCFIELDS("Reserved Quantity Inbnd.","Reserved Qty. Inbnd. (Base)");`
- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:864` — `ServiceLine.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Service Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:865` — `ServiceLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`
- **record_lookup** — CASE (ReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:874` — `JobPlanningLine.FIND;`
- **record_calculation** — CASE (ReservEntry."Source Type") = DATABASE::"Job Planning Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:875` — `JobPlanningLine.CALCFIELDS("Reserved Quantity","Reserved Qty. (Base)");`

---

### Page 908.SetData

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Page 908.SetData
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 908.SetHeaderInventoryData

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Page 908.SetHeaderInventoryData
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 337.Lock

- Depth: 4
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Table 337.Lock
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table337.txt:259` — `Rec2.SETCURRENTKEY("Item No.");`
- **record_filter** — IF ("Item No." <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table337.txt:261` — `Rec2.SETRANGE("Item No.","Item No.");`

---

### Table 37.GetItem

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Table 37.IsServiceItem → Table 37.GetItem
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF ("No." <> Item."No.") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table37.txt:3002` — `Item.GET("No.");`

---

### Table 900.InitRemainingQty

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.InitRemainingQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 900.ValidateDates

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Source-level effects by branch**

- **error** — IF ("Due Date" < "Ending Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table900.txt:981` — `ERROR(Text015,FIELDCAPTION("Due Date"),"Due Date",FIELDCAPTION("Ending Date"),"Ending Date");`
- **error** — IF ("Ending Date" < "Starting Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table900.txt:983` — `ERROR(Text015,FIELDCAPTION("Ending Date"),"Ending Date",FIELDCAPTION("Starting Date"),"Starting Date");`

---

### Table 901.UpdateAvailWarning

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 901.UpdateAvailWarning
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table901.txt:681` — `EXIT("Avail. Warning");`

---

### Table 904.AsmExistsForSalesLine

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 37.AsmToOrderExists → Table 904.AsmExistsForSalesLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table904.txt:958` — `EXIT(FINDFIRST);`

---

### Table 904.TransAvailAsmHeaderToAsmLine

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.TransAvailAsmHeaderToAsmLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 904.TransAvailBOMCompToAsmLine

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailBOMCompToAsmLines → Table 904.TransAvailBOMCompToAsmLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5404 | READ | 1 |

---

### Table 904.UpdateAsmLineQty

- Depth: 4
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.UpdateAsmLineQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 311.AsmOrderLineShowWarning

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 901.UpdateAvailWarning → Codeunit 311.AsmOrderLineShowWarning
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 2 |

**Source-level effects by branch**

- **record_calculation** — IF (OldAssemblyLine.FIND) THEN → IF ((OldAssemblyLine."Document Type" = OldAssemblyLine."Document Type"::Order) AND
           (OldAssemblyLine.Type = OldAssemblyLine.Type::Item) AND
           (OldAssemblyLine."No." = AssemblyLine."No.") AND
           (OldAssemblyLine."Variant Code" = AssemblyLine."Variant Code") AND
           (OldAssemblyLine."Location Code" = AssemblyLine."Location Code") AND
           (OldAssemblyLine."Bin Code" = AssemblyLine."Bin Code")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:395` — `OldAssemblyLine.CALCFIELDS("Reserved Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:400-410` — `EXIT(
        ShowWarning(
          AssemblyLine."No.",
          AssemblyLine."Variant Code",
          AssemblyLine."Location Code",
          AssemblyLine."Unit of Measure Code",
          AssemblyLine."Qty. per Unit of Measure",
          -AssemblyLine."Remaining Quantity",
          OldItemNetChange,
          AssemblyLine."Due Date",
          OldAssemblyLine."Due Date",TRUE));`

---

### Codeunit 311.EarliestAvailabilityDate

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Codeunit 311.ShowWarning → Codeunit 311.Calculate → Codeunit 311.EarliestAvailabilityDate
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit311.txt:250-253` — `EXIT(
        AvailableToPromise.EarliestAvailabilityDate(
          Item,-NewItemNetChangeBase,Item.GETRANGEMAX("Date Filter"),-OldItemNetChangeBase,OldItemShipmentDate,AvailableQty,
          CompanyInfo."Check-Avail. Time Bucket",CompanyInfo."Check-Avail. Period Calc."));`

---

### Codeunit 311.QtyAvailToPromise

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Codeunit 311.ShowWarning → Codeunit 311.Calculate → Codeunit 311.QtyAvailToPromise
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 5790.SetRecalculateShipmentDates

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.SalesLineShowWarning → Codeunit 311.ShowWarning → Codeunit 311.Calculate → Codeunit 5790.SetRecalculateShipmentDates
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 6502.ReleaseForReservation3

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveItemLedgEntry → Codeunit 6502.ReleaseForReservation3
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 32 | READ | 3 |

**Source-level effects by branch**

- **record_calculation** — IF (CalcItemLedgEntry.FINDSET) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit6502.txt:606-607` — `REPEAT
          CalcItemLedgEntry.CALCFIELDS("Reserved Quantity");`

---

### Codeunit 7312.CalcQtyOnOutboundBins

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000845.CallCalcReservedQtyOnPick → Codeunit 99000845.CalcReservedQtyOnPick → Codeunit 7312.CalcQtyOnOutboundBins
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 7312.CheckOutBound

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveItemLedgEntry → Codeunit 7312.CheckOutBound
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 21

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5407 | READ | 6 |
| Table 5767 | READ | 6 |
| Table 7321 | READ | 7 |
| Table 901 | READ | 2 |
| Table 37 | REF | 1 |
| Table 39 | REF | 1 |
| Table 5407 | REF | 1 |
| Table 5741 | REF | 1 |
| Table 901 | REF | 1 |

**Source-level effects by branch**

- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2314` — `WhseShipLine.RESET;`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2315-2316` — `WhseShipLine.SETCURRENTKEY(
              "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2317` — `WhseShipLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2318` — `WhseShipLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2319` — `WhseShipLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2320` — `WhseShipLine.SETRANGE("Source Line No.",SourceLineNo);`
- **record_calculation** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" → IF (WhseShipLine.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2322` — `WhseShipLine.CALCFIELDS("Pick Qty. (Base)");`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" → IF (WhseShipLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2325` — `WhseActLine.RESET;`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" → IF (WhseShipLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2326-2327` — `WhseActLine.SETCURRENTKEY(
                "Source Type","Source Subtype","Source No.","Source Line No.");`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" → IF (WhseShipLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2328` — `WhseActLine.SETRANGE("Source Type",SourceType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" → IF (WhseShipLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2329` — `WhseActLine.SETRANGE("Source Subtype",SourceSubType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" → IF (WhseShipLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2330` — `WhseActLine.SETRANGE("Source No.",SourceNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line" → IF (WhseShipLine.FINDFIRST) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2331` — `WhseActLine.SETRANGE("Source Line No.",SourceLineNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2340` — `ProdOrderComp.RESET;`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2341` — `ProdOrderComp.SETRANGE(Status,SourceSubType);`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2342` — `ProdOrderComp.SETRANGE("Prod. Order No.",SourceNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2343` — `ProdOrderComp.SETRANGE("Prod. Order Line No.",SourceSubLineNo);`
- **record_filter** — CASE (SourceType) = DATABASE::"Prod. Order Component" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2344` — `ProdOrderComp.SETRANGE("Line No.",SourceLineNo);`
- **record_calculation** — CASE (SourceType) = DATABASE::"Prod. Order Component" → IF (ProdOrderComp.FINDFIRST) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2346` — `ProdOrderComp.CALCFIELDS("Pick Qty. (Base)");`
- **record_calculation** — CASE (SourceType) = DATABASE::"Assembly Line" → IF (AsmLine.GET(SourceSubType,SourceNo,SourceLineNo)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2354` — `AsmLine.CALCFIELDS("Pick Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7312.txt:2360` — `EXIT(OutBoundQty);`

---

### Codeunit 7314.CalcReservQtyOnPicksShips

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000845.CallCalcReservedQtyOnPick → Codeunit 99000845.CalcReservedQtyOnPick → Codeunit 7314.CalcReservQtyOnPicksShips
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 9

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 8 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:75-76` — `ReservEntry.SETCURRENTKEY(
        "Item No.","Variant Code","Location Code","Reservation Status");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:77` — `ReservEntry.SETRANGE("Item No.",ItemNo);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:78` — `ReservEntry.SETRANGE("Variant Code",VariantCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:79` — `ReservEntry.SETRANGE("Location Code",LocationCode);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:80` — `ReservEntry.SETRANGE("Reservation Status",ReservEntry."Reservation Status"::Reservation);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:81` — `ReservEntry.SETRANGE(Positive,FALSE);`
- **record_write** — IF (ReservEntry.FINDSET) THEN → IF (TempReservEntryBuffer.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:87` — `TempReservEntryBuffer.MODIFY`
- **record_write** — IF (ReservEntry.FINDSET) THEN → IF (TempReservEntryBuffer.FIND) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:89` — `TempReservEntryBuffer.INSERT;`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit7314.txt:101` — `EXIT(ResPickShipQty);`

---

### Codeunit 905.CalcAvailToAssemble

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcAvailToAssemble
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 905.CalcEarliestDueDate

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.CalcEarliestDueDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 905.SetLinkToItemLines

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Codeunit 311.ShowAsmWarningYesNo → Codeunit 905.ShowAvailability → Codeunit 905.AvailToPromise → Codeunit 905.SetLinkToItemLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 901 | READ | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit905.txt:45` — `AssemblyLine.SETRANGE(Type,AssemblyLine.Type::Item);`

---

### Codeunit 99000845.CalcCurrLineReservQtyOnPicksShips

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveItemLedgEntry → Codeunit 99000845.CalcCurrLineReservQtyOnPicksShips
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3927-3932` — `EXIT(
          WhseAvailMgt.CalcLineReservQtyOnPicksShips(
            SourceType,SourceSubtype,
            SourceID,SourceRefNo,
            SourceProdOrderLine,"Quantity (Base)",
            WhseActivLine));`

---

### Codeunit 99000845.CalcQtyOnInvtMovement

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000845.CallCalcReservedQtyOnPick → Codeunit 99000845.CalcReservedQtyOnPick → Codeunit 99000845.CalcQtyOnInvtMovement
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 5767 | READ | 3 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3864` — `WarehouseActivityLine.SETRANGE("Activity Type",WarehouseActivityLine."Activity Type"::"Invt. Movement");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:3872` — `EXIT(OutstandingQty);`

---

### Codeunit 99000845.CallCreateReservation

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveAssemblyHeader → Codeunit 99000845.CallCreateReservation
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (QtyThisLineBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:1721` — `EXIT;`

---

### Codeunit 99000845.CreateTrackingSpecification

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveAssemblyHeader → Codeunit 99000845.CreateTrackingSpecification
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000845.InitFilter

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.AutoReserve → Codeunit 99000845.AutoReserveOneLine → Codeunit 99000845.AutoReserveAssemblyHeader → Codeunit 99000845.InitFilter
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 127

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | READ | 9 |
| Table 246 | READ | 9 |
| Table 32 | READ | 9 |
| Table 37 | READ | 13 |
| Table 39 | READ | 11 |
| Table 5406 | READ | 8 |
| Table 5407 | READ | 8 |
| Table 5741 | READ | 14 |
| Table 5902 | READ | 9 |
| Table 900 | READ | 8 |
| Table 901 | READ | 9 |
| Table 99000829 | READ | 7 |

**Source-level effects by branch**

- **record_filter** — CASE (EntryID) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2234` — `CalcItemLedgEntry.RESET;`
- **record_filter** — CASE (EntryID) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2235` — `CalcItemLedgEntry.SETCURRENTKEY("Item No.",Open,"Variant Code",Positive,"Location Code");`
- **record_filter** — CASE (EntryID) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2236` — `CalcItemLedgEntry.SETRANGE("Item No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2237` — `CalcItemLedgEntry.SETRANGE(Open,TRUE);`
- **record_filter** — CASE (EntryID) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2238` — `CalcItemLedgEntry.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2239` — `CalcItemLedgEntry.SETRANGE(Positive,Positive);`
- **record_filter** — CASE (EntryID) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2240` — `CalcItemLedgEntry.SETRANGE("Location Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 1 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2241` — `CalcItemLedgEntry.SETRANGE("Drop Shipment",FALSE);`
- **record_filter** — CASE (EntryID) = 1 → IF (FieldFilterNeeded2(CalcReservEntry,Positive,0)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2243` — `CalcItemLedgEntry.SETFILTER("Lot No.",GetFieldFilter);`
- **record_filter** — CASE (EntryID) = 1 → IF (FieldFilterNeeded2(CalcReservEntry,Positive,1)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2245` — `CalcItemLedgEntry.SETFILTER("Serial No.",GetFieldFilter);`
- **record_filter** — CASE (EntryID) = 12,16 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2249` — `CalcPurchLine.RESET;`
- **record_filter** — CASE (EntryID) = 12,16 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2250-2251` — `CalcPurchLine.SETCURRENTKEY(
              "Document Type",Type,"No.","Variant Code","Drop Shipment","Location Code","Expected Receipt Date");`
- **record_filter** — CASE (EntryID) = 12,16 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2252` — `CalcPurchLine.SETRANGE("Document Type",EntryID - 11);`
- **record_filter** — CASE (EntryID) = 12,16 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2253` — `CalcPurchLine.SETRANGE(Type,CalcPurchLine.Type::Item);`
- **record_filter** — CASE (EntryID) = 12,16 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2254` — `CalcPurchLine.SETRANGE("No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 12,16 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2255` — `CalcPurchLine.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 12,16 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2256` — `CalcPurchLine.SETRANGE("Drop Shipment",FALSE);`
- **record_filter** — CASE (EntryID) = 12,16 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2257` — `CalcPurchLine.SETRANGE("Location Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 12,16 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2258` — `CalcPurchLine.SETFILTER("Expected Receipt Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 12,16 → IF (Positive AND (EntryID <> 16)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2260` — `CalcPurchLine.SETFILTER("Quantity (Base)",'>0')`
- **record_filter** — CASE (EntryID) = 12,16 → IF (Positive AND (EntryID <> 16)) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2262` — `CalcPurchLine.SETFILTER("Quantity (Base)",'<0');`
- **record_filter** — CASE (EntryID) = 12,16 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2263` — `CalcPurchLine.SETRANGE("Job No.",' ');`
- **record_filter** — CASE (EntryID) = 21 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2267` — `CalcReqLine.RESET;`
- **record_filter** — CASE (EntryID) = 21 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2268-2269` — `CalcReqLine.SETCURRENTKEY(
              Type,"No.","Variant Code","Location Code","Sales Order No.","Planning Line Origin","Due Date");`
- **record_filter** — CASE (EntryID) = 21 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2270` — `CalcReqLine.SETRANGE(Type,CalcReqLine.Type::Item);`
- **record_filter** — CASE (EntryID) = 21 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2271` — `CalcReqLine.SETRANGE("No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 21 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2272` — `CalcReqLine.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 21 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2273` — `CalcReqLine.SETRANGE("Location Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 21 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2274` — `CalcReqLine.SETRANGE("Sales Order No.",'');`
- **record_filter** — CASE (EntryID) = 21 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2275` — `CalcReqLine.SETFILTER("Due Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 21 → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2277` — `CalcReqLine.SETFILTER("Quantity (Base)",'>0')`
- **record_filter** — CASE (EntryID) = 21 → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2279` — `CalcReqLine.SETFILTER("Quantity (Base)",'<0');`
- **record_filter** — CASE (EntryID) = 31,32,36 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2283` — `CalcSalesLine.RESET;`
- **record_filter** — CASE (EntryID) = 31,32,36 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2284-2285` — `CalcSalesLine.SETCURRENTKEY(
              "Document Type",Type,"No.","Variant Code","Drop Shipment","Location Code","Shipment Date");`
- **record_filter** — CASE (EntryID) = 31,32,36 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2286` — `CalcSalesLine.SETRANGE("Document Type",EntryID - 31);`
- **record_filter** — CASE (EntryID) = 31,32,36 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2287` — `CalcSalesLine.SETRANGE(Type,CalcSalesLine.Type::Item);`
- **record_filter** — CASE (EntryID) = 31,32,36 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2288` — `CalcSalesLine.SETRANGE("No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 31,32,36 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2289` — `CalcSalesLine.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 31,32,36 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2290` — `CalcSalesLine.SETRANGE("Drop Shipment",FALSE);`
- **record_filter** — CASE (EntryID) = 31,32,36 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2291` — `CalcSalesLine.SETRANGE("Location Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 31,32,36 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2292` — `CalcSalesLine.SETFILTER("Shipment Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 31,32,36 → IF (EntryID = 36) THEN → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2295` — `CalcSalesLine.SETFILTER("Quantity (Base)",'>0')`
- **record_filter** — CASE (EntryID) = 31,32,36 → IF (EntryID = 36) THEN → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2297` — `CalcSalesLine.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — CASE (EntryID) = 31,32,36 → IF (EntryID = 36) ELSE → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2300` — `CalcSalesLine.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — CASE (EntryID) = 31,32,36 → IF (EntryID = 36) ELSE → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2302` — `CalcSalesLine.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — CASE (EntryID) = 31,32,36 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2303` — `CalcSalesLine.SETRANGE("Job No.",' ');`
- **record_filter** — CASE (EntryID) = 61,62,63,64 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2307` — `CalcProdOrderLine.RESET;`
- **record_filter** — CASE (EntryID) = 61,62,63,64 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2308` — `CalcProdOrderLine.SETCURRENTKEY(Status,"Item No.","Variant Code","Location Code","Due Date");`
- **record_filter** — CASE (EntryID) = 61,62,63,64 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2309` — `CalcProdOrderLine.SETRANGE(Status,EntryID - 61);`
- **record_filter** — CASE (EntryID) = 61,62,63,64 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2310` — `CalcProdOrderLine.SETRANGE("Item No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 61,62,63,64 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2311` — `CalcProdOrderLine.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 61,62,63,64 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2312` — `CalcProdOrderLine.SETRANGE("Location Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 61,62,63,64 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2313` — `CalcProdOrderLine.SETFILTER("Due Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 61,62,63,64 → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2315` — `CalcProdOrderLine.SETFILTER("Remaining Qty. (Base)",'>0')`
- **record_filter** — CASE (EntryID) = 61,62,63,64 → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2317` — `CalcProdOrderLine.SETFILTER("Remaining Qty. (Base)",'<0');`
- **record_filter** — CASE (EntryID) = 71,72,73,74 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2321` — `CalcProdOrderComp.RESET;`
- **record_filter** — CASE (EntryID) = 71,72,73,74 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2322` — `CalcProdOrderComp.SETCURRENTKEY(Status,"Item No.","Variant Code","Location Code","Due Date");`
- **record_filter** — CASE (EntryID) = 71,72,73,74 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2323` — `CalcProdOrderComp.SETRANGE(Status,EntryID - 71);`
- **record_filter** — CASE (EntryID) = 71,72,73,74 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2324` — `CalcProdOrderComp.SETRANGE("Item No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 71,72,73,74 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2325` — `CalcProdOrderComp.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 71,72,73,74 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2326` — `CalcProdOrderComp.SETRANGE("Location Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 71,72,73,74 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2327` — `CalcProdOrderComp.SETFILTER("Due Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 71,72,73,74 → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2329` — `CalcProdOrderComp.SETFILTER("Remaining Qty. (Base)",'<0')`
- **record_filter** — CASE (EntryID) = 71,72,73,74 → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2331` — `CalcProdOrderComp.SETFILTER("Remaining Qty. (Base)",'>0');`
- **record_filter** — CASE (EntryID) = 91 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2335` — `CalcPlanningComponent.RESET;`
- **record_filter** — CASE (EntryID) = 91 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2336` — `CalcPlanningComponent.SETCURRENTKEY("Item No.","Variant Code","Location Code","Due Date");`
- **record_filter** — CASE (EntryID) = 91 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2337` — `CalcPlanningComponent.SETRANGE("Item No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 91 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2338` — `CalcPlanningComponent.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 91 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2339` — `CalcPlanningComponent.SETRANGE("Location Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 91 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2340` — `CalcPlanningComponent.SETFILTER("Due Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 91 → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2342` — `CalcPlanningComponent.SETFILTER("Net Quantity (Base)",'<0')`
- **record_filter** — CASE (EntryID) = 91 → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2344` — `CalcPlanningComponent.SETFILTER("Net Quantity (Base)",'>0');`
- **record_filter** — CASE (EntryID) = 101 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2348` — `CalcTransLine.RESET;`
- **record_filter** — CASE (EntryID) = 101 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2349` — `CalcTransLine.SETCURRENTKEY("Transfer-from Code");`
- **record_filter** — CASE (EntryID) = 101 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2350` — `CalcTransLine.SETRANGE("Item No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 101 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2351` — `CalcTransLine.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 101 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2352` — `CalcTransLine.SETRANGE("Transfer-from Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 101 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2353` — `CalcTransLine.SETFILTER("Shipment Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 101 → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2355` — `CalcTransLine.SETFILTER("Outstanding Qty. (Base)",'<0')`
- **record_filter** — CASE (EntryID) = 101 → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2357` — `CalcTransLine.SETFILTER("Outstanding Qty. (Base)",'>0');`
- **record_filter** — CASE (EntryID) = 102 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2361` — `CalcTransLine.RESET;`
- **record_filter** — CASE (EntryID) = 102 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2362` — `CalcTransLine.SETCURRENTKEY("Transfer-to Code");`
- **record_filter** — CASE (EntryID) = 102 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2363` — `CalcTransLine.SETRANGE("Item No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 102 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2364` — `CalcTransLine.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 102 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2365` — `CalcTransLine.SETRANGE("Transfer-to Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 102 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2366` — `CalcTransLine.SETFILTER("Receipt Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 102 → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2368` — `CalcTransLine.SETFILTER("Outstanding Qty. (Base)",'>0')`
- **record_filter** — CASE (EntryID) = 102 → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2370` — `CalcTransLine.SETFILTER("Outstanding Qty. (Base)",'<0');`
- **record_filter** — CASE (EntryID) = 110 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2374` — `CalcServiceLine.RESET;`
- **record_filter** — CASE (EntryID) = 110 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2375` — `CalcServiceLine.SETCURRENTKEY(Type,"No.","Variant Code","Location Code","Needed by Date","Document Type");`
- **record_filter** — CASE (EntryID) = 110 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2376` — `CalcServiceLine.SETRANGE(Type,CalcServiceLine.Type::Item);`
- **record_filter** — CASE (EntryID) = 110 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2377` — `CalcServiceLine.SETRANGE("No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 110 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2378` — `CalcServiceLine.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 110 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2379` — `CalcServiceLine.SETRANGE("Location Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 110 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2380` — `CalcServiceLine.SETFILTER("Needed by Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 110 → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2382` — `CalcServiceLine.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — CASE (EntryID) = 110 → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2384` — `CalcServiceLine.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — CASE (EntryID) = 110 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2385` — `CalcServiceLine.SETRANGE("Job No.",' ');`
- **record_filter** — CASE (EntryID) = 133 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2389` — `CalcJobPlanningLine.RESET;`
- **record_filter** — CASE (EntryID) = 133 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2390` — `CalcJobPlanningLine.SETCURRENTKEY(Status,Type,"No.","Variant Code","Location Code","Planning Date");`
- **record_filter** — CASE (EntryID) = 133 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2391` — `CalcJobPlanningLine.SETRANGE(Status,EntryID - 131);`
- **record_filter** — CASE (EntryID) = 133 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2392` — `CalcJobPlanningLine.SETRANGE(Type,CalcJobPlanningLine.Type::Item);`
- **record_filter** — CASE (EntryID) = 133 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2393` — `CalcJobPlanningLine.SETRANGE("No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 133 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2394` — `CalcJobPlanningLine.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 133 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2395` — `CalcJobPlanningLine.SETRANGE("Location Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 133 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2396` — `CalcJobPlanningLine.SETFILTER("Planning Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 133 → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2398` — `CalcJobPlanningLine.SETFILTER("Quantity (Base)",'<0')`
- **record_filter** — CASE (EntryID) = 133 → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2400` — `CalcJobPlanningLine.SETFILTER("Quantity (Base)",'>0');`
- **record_filter** — CASE (EntryID) = 141,142 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2404` — `CalcAssemblyHeader.RESET;`
- **record_filter** — CASE (EntryID) = 141,142 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2405-2406` — `CalcAssemblyHeader.SETCURRENTKEY(
              "Document Type","Item No.","Variant Code","Location Code","Due Date");`
- **record_filter** — CASE (EntryID) = 141,142 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2407` — `CalcAssemblyHeader.SETRANGE("Document Type",EntryID - 141);`
- **record_filter** — CASE (EntryID) = 141,142 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2408` — `CalcAssemblyHeader.SETRANGE("Item No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 141,142 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2409` — `CalcAssemblyHeader.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 141,142 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2410` — `CalcAssemblyHeader.SETRANGE("Location Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 141,142 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2411` — `CalcAssemblyHeader.SETFILTER("Due Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 141,142 → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2413` — `CalcAssemblyHeader.SETFILTER("Remaining Quantity (Base)",'>0')`
- **record_filter** — CASE (EntryID) = 141,142 → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2415` — `CalcAssemblyHeader.SETFILTER("Remaining Quantity (Base)",'<0');`
- **record_filter** — CASE (EntryID) = 151,152 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2419` — `CalcAssemblyLine.RESET;`
- **record_filter** — CASE (EntryID) = 151,152 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2420-2421` — `CalcAssemblyLine.SETCURRENTKEY(
              "Document Type",Type,"No.","Variant Code","Location Code","Due Date");`
- **record_filter** — CASE (EntryID) = 151,152 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2422` — `CalcAssemblyLine.SETRANGE("Document Type",EntryID - 151);`
- **record_filter** — CASE (EntryID) = 151,152 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2423` — `CalcAssemblyLine.SETRANGE(Type,CalcAssemblyLine.Type::Item);`
- **record_filter** — CASE (EntryID) = 151,152 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2424` — `CalcAssemblyLine.SETRANGE("No.",CalcReservEntry."Item No.");`
- **record_filter** — CASE (EntryID) = 151,152 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2425` — `CalcAssemblyLine.SETRANGE("Variant Code",CalcReservEntry."Variant Code");`
- **record_filter** — CASE (EntryID) = 151,152 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2426` — `CalcAssemblyLine.SETRANGE("Location Code",CalcReservEntry."Location Code");`
- **record_filter** — CASE (EntryID) = 151,152 (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2427` — `CalcAssemblyLine.SETFILTER("Due Date",GetAvailabilityFilter(AvailabilityDate));`
- **record_filter** — CASE (EntryID) = 151,152 → IF (Positive) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2429` — `CalcAssemblyLine.SETFILTER("Remaining Quantity (Base)",'<0')`
- **record_filter** — CASE (EntryID) = 151,152 → IF (Positive) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:2431` — `CalcAssemblyLine.SETFILTER("Remaining Quantity (Base)",'>0');`

---

### Codeunit 99000845.UpdateStatistics

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Table 37.ShowReservation → Page 498.SetSalesLine → Page 498.UpdateReservFrom → Codeunit 99000845.UpdateStatistics
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 2

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 338 | DELETEALL | 1 |
| Table 338 | READ | 1 |
| Table 338 | WRITE | 1 |

**Source-level effects by branch**

- **record_validation** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:773` — `CalcReservEntry.TESTFIELD("Source Type");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Codeunit99000845.txt:774` — `ReservSummEntry.DELETEALL;`

---

### Codeunit 99000855.AdjustInvalidSettings

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU → Codeunit 99000855.AdjustInvalidSettings
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Codeunit 99000855.GetItem

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU → Codeunit 99000855.GetItem
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (Item."No." <> ItemNo) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000855.txt:85` — `Item.GET(ItemNo);`

---

### Codeunit 99000855.GetMfgSetUp

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Codeunit 99000845.SetSalesLine → Codeunit 99000845.GetItemSetup → Codeunit 99000855.AtSKU → Codeunit 99000855.GetMfgSetUp
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 99000765 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — IF (NOT HasGotMfgSetUp) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Codeunit99000855.txt:91` — `HasGotMfgSetUp := MfgSetup.GET;`

---

### Page 498.GetSerialLotNo

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Table 37.ShowReservation → Page 498.SetSalesLine → Page 498.UpdateReservFrom → Page 498.GetSerialLotNo
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |

**Source-level effects by branch**

- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page498.txt:1844` — `Item.GET(ReservEntry."Item No.");`
- **exit** — IF (Item."Item Tracking Code" = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:1846` — `EXIT;`
- **exit** — IF (TempTrackingSpecification.FIND('-')) THEN → IF (NOT CONFIRM(STRSUBSTNO(Text006))) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:1854` — `EXIT;`
- **record_write** — IF (TempTrackingSpecification.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:1857` — `TempReservEntry.INSERT;`
- **error** — IF (TempTrackingSpecification.FIND('-')) THEN → IF (PAGE.RUNMODAL(PAGE::"Item Tracking List",TempReservEntry) = ACTION::LookupOK) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:1869` — `ERROR(Text008);`

---

### Page 498.ReservedThisLine

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Table 37.ShowReservation → Page 498.SetSalesLine → Page 498.UpdateReservFrom → Page 498.ReservedThisLine
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 3

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 337 | READ | 4 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page498.txt:1809-1811` — `ReservEntry2.SETCURRENTKEY(
        "Item No.","Source Type","Source Subtype","Reservation Status","Location Code","Variant Code",
        "Shipment Date","Expected Receipt Date","Serial No.","Lot No.");`
- **record_lookup** — IF (ReservEntry2.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Page498.txt:1816-1817` — `REPEAT
          ReservEntry3.GET(ReservEntry2."Entry No.",NOT ReservEntry2.Positive);`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Page498.txt:1832` — `EXIT(ReservedQuantity);`

---

### Page 498.UpdateNonSpecific

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Table 37.ShowReservation → Page 498.SetSalesLine → Page 498.UpdateReservFrom → Page 498.UpdateNonSpecific
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Page 498.UpdateReservMgt

- Depth: 5
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve → Table 37.ShowReservation → Page 498.SetSalesLine → Page 498.UpdateReservFrom → Page 498.UpdateReservMgt
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 1003 | REF | 1 |
| Table 246 | REF | 1 |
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

---

### Table 900.CalcDueDateFromEndDate

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.CalcDueDateFromEndDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table900.txt:897-899` — `EXIT(
        LeadTimeMgt.PlannedDueDate(
          "Item No.","Location Code","Variant Code",EndingDate,'',ReqLine."Ref. Order Type"::Assembly));`

---

### Table 900.CalcEndDateFromDueDate

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.CalcEndDateFromDueDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table900.txt:887-889` — `EXIT(
        LeadTimeMgt.PlannedEndingDate(
          "Item No.","Location Code","Variant Code",DueDate,'',ReqLine."Ref. Order Type"::Assembly));`

---

### Table 900.CalcEndDateFromStartDate

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.CalcEndDateFromStartDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table900.txt:875-879` — `EXIT(
        LeadTimeMgt.PlannedEndingDate2(
          "Item No.","Location Code","Variant Code",'',
          LeadTimeMgt.ManufacturingLeadTime("Item No.","Location Code","Variant Code"),
          ReqLine."Ref. Order Type"::Assembly,StartingDate));`

---

### Table 900.CalcStartDateFromEndDate

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.CalcStartDateFromEndDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table900.txt:863-867` — `EXIT(
        LeadTimeMgt.PlannedStartingDate(
          "Item No.","Location Code","Variant Code",'',
          LeadTimeMgt.ManufacturingLeadTime("Item No.","Location Code","Variant Code"),
          ReqLine."Ref. Order Type"::Assembly,EndingDate));`

---

### Table 900.IsAsmToOrder

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.IsAsmToOrder
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `Table900.txt:1238` — `EXIT("Assemble to Order");`

---

### Table 900.RoundQty

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.UpdateAsmLineQty → Table 900.RoundQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 900.ValidateDueDate

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateDueDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 900.ValidateEndDate

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateEndDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 900.ValidateStartDate

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailSalesLineToAsmHeader → Table 900.ValidateDates → Table 900.ValidateStartDate
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

### Table 901.FindBin

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.TransAvailAsmHeaderToAsmLine → Table 901.FindBin
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **exit** — IF (("Location Code" <> '') AND ("No." <> '')) THEN → IF (NewBinCode <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `Table901.txt:1274` — `EXIT;`

---

### Table 901.InitRemainingQty

- Depth: 5
- Call path: Codeunit 63 → Codeunit 311.SalesLineCheck → Table 904.SalesLineCheckAvailShowWarning → Table 904.TransAvailAsmLinesToAsmLines → Table 904.UpdateAsmLineQty → Table 901.InitRemainingQty
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 0

---

## 4. Condition-to-data lineage

### Codeunit 63.ExplodeBOMCompLines

IF condition: ToSalesLine.FIND('>')
- Source: Codeunit63.txt:109
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: Codeunit63.txt:111
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True
    - LineSpacing := (ToSalesLine."Line No." - "Line No.") DIV (1 + NoOfBOMComp) (source line 110)
      - Upstream ToSalesLine."Line No." has no tracked assignment on this path
      - Upstream NoOfBOMComp has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromBOMComp.Type
- Source: Codeunit63.txt:124
- Table field references:
  - FromBOMComp -> Table 90 (BOM Component).Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.Type <> ToSalesLine.Type::" "
- Source: Codeunit63.txt:132
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::" ")
    - ToSalesLine.Type := ToSalesLine.Type::" " (source line 126)
      - Depends on ToSalesLine.Type assigned ToSalesLine.Type::" " at line 126
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Item)
    - ToSalesLine.Type := ToSalesLine.Type::Item (source line 128)
      - Depends on ToSalesLine.Type assigned ToSalesLine.Type::Item at line 128
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Resource)
    - ToSalesLine.Type := ToSalesLine.Type::Resource (source line 130)
      - Depends on ToSalesLine.Type assigned ToSalesLine.Type::Resource at line 130
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Location Code" <> "Location Code"
- Source: Codeunit63.txt:135
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Location Code [Field 28, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::" ") -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True
    - Unresolved incoming values: SalesHeader."Location Code"
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Item) -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True
    - Unresolved incoming values: SalesHeader."Location Code"
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Resource) -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True
    - Unresolved incoming values: SalesHeader."Location Code"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FromBOMComp."Variant Code" <> ''
- Source: Codeunit63.txt:137
- Table field references:
  - FromBOMComp -> Table 90 (BOM Component).Variant Code [Field 5402, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::" ") -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True -> IF (SalesHeader."Location Code" <> "Location Code") = True
    - Unresolved incoming values: FromBOMComp."Variant Code"
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Item) -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True -> IF (SalesHeader."Location Code" <> "Location Code") = True
    - Unresolved incoming values: FromBOMComp."Variant Code"
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Resource) -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True -> IF (SalesHeader."Location Code" <> "Location Code") = True
    - Unresolved incoming values: FromBOMComp."Variant Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.Type = ToSalesLine.Type::Item
- Source: Codeunit63.txt:139
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::" ") -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True -> IF (SalesHeader."Location Code" <> "Location Code") = True -> IF (FromBOMComp."Variant Code" <> '') = True
    - Unresolved incoming values: ToSalesLine.Type
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Item) -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True -> IF (SalesHeader."Location Code" <> "Location Code") = True -> IF (FromBOMComp."Variant Code" <> '') = True
    - Unresolved incoming values: ToSalesLine.Type
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Resource) -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True -> IF (SalesHeader."Location Code" <> "Location Code") = True -> IF (FromBOMComp."Variant Code" <> '') = True
    - Unresolved incoming values: ToSalesLine.Type
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Shipment Date" <> "Shipment Date"
- Source: Codeunit63.txt:154
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Shipment Date [Field 21, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::" ") -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True -> IF (SalesHeader."Location Code" <> "Location Code") = True -> IF (FromBOMComp."Variant Code" <> '') = True -> IF (ToSalesLine.Type = ToSalesLine.Type::Item) = True
    - Unresolved incoming values: SalesHeader."Shipment Date"
  - Incoming path 2: IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Item) -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True -> IF (SalesHeader."Location Code" <> "Location Code") = True -> IF (FromBOMComp."Variant Code" <> '') = True -> IF (ToSalesLine.Type = ToSalesLine.Type::Item) = True
    - Unresolved incoming values: SalesHeader."Shipment Date"
  - Incoming path 3: IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Resource) -> IF (ToSalesLine.Type <> ToSalesLine.Type::" ") = True -> IF (SalesHeader."Location Code" <> "Location Code") = True -> IF (FromBOMComp."Variant Code" <> '') = True -> IF (ToSalesLine.Type = ToSalesLine.Type::Item) = True
    - Unresolved incoming values: SalesHeader."Shipment Date"
  - 93 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Language Code" = ''
- Source: Codeunit63.txt:157
- Table field references:
  - SalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE 
    - Unresolved incoming values: SalesHeader."Language Code"
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE 
    - Unresolved incoming values: SalesHeader."Language Code"
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = False -> CASE 
    - Unresolved incoming values: SalesHeader."Language Code"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTranslation.GET(FromBOMComp."No.",FromBOMComp."Variant Code",SalesHeader."Language Code")
- Source: Codeunit63.txt:160
- Table field references:
  - FromBOMComp -> Table 90 (BOM Component).No. [Field 4, Code20]
  - FromBOMComp -> Table 90 (BOM Component).Variant Code [Field 5402, Code10]
  - SalesHeader -> Table 36 (Sales Header).Language Code [Field 41, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE  -> IF (SalesHeader."Language Code" = '') = False
    - Unresolved incoming values: FromBOMComp."No.", FromBOMComp."Variant Code", SalesHeader."Language Code"
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE  -> IF (SalesHeader."Language Code" = '') = False
    - Unresolved incoming values: FromBOMComp."No.", FromBOMComp."Variant Code", SalesHeader."Language Code"
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = False -> CASE  -> IF (SalesHeader."Language Code" = '') = False
    - Unresolved incoming values: FromBOMComp."No.", FromBOMComp."Variant Code", SalesHeader."Language Code"
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ToSalesLine.Type = ToSalesLine.Type::Item) AND (ToSalesLine.Reserve = ToSalesLine.Reserve::Always)
- Source: Codeunit63.txt:166
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
  - ToSalesLine -> Table 37 (Sales Line).Reserve [Field 96, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Option member: Reserve::Always - resolved; allowed values: Never, Optional, Always
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE  -> IF (SalesHeader."Language Code" = '') = True -> CASE 
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine.Reserve
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = False -> CASE  -> IF (SalesHeader."Language Code" = '') = True -> CASE 
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine.Reserve
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = False -> CASE  -> IF (SalesHeader."Language Code" = '') = True -> CASE 
    - Unresolved incoming values: ToSalesLine.Type, ToSalesLine.Reserve
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Selection = 1
- Source: Codeunit63.txt:169
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> CASE 
    - Unresolved incoming values: Selection
  - Incoming path 2: CASE 
    - Unresolved incoming values: Selection
  - Incoming path 3: CASE 
    - Unresolved incoming values: Selection
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PreviousSalesLine."Document No." <> ''
- Source: Codeunit63.txt:176
- Table field references:
  - PreviousSalesLine -> Table 37 (Sales Line).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: PreviousSalesLine."Document No."
  - Incoming path 2: CASE 
    - Unresolved incoming values: PreviousSalesLine."Document No."
  - Incoming path 3: CASE  -> IF (Selection = 1) = True -> CASE 
    - Unresolved incoming values: PreviousSalesLine."Document No."
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferExtendedText.SalesCheckIfAnyExtText(PreviousSalesLine,FALSE)
- Source: Codeunit63.txt:177
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (PreviousSalesLine."Document No." <> '') = True
    - Unresolved incoming values: PreviousSalesLine
  - Incoming path 2: CASE  -> IF (PreviousSalesLine."Document No." <> '') = True
    - Unresolved incoming values: PreviousSalesLine
  - Incoming path 3: CASE  -> IF (Selection = 1) = True -> CASE  -> IF (PreviousSalesLine."Document No." <> '') = True
    - Unresolved incoming values: PreviousSalesLine
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferExtendedText.SalesCheckIfAnyExtText(ToSalesLine,FALSE)
- Source: Codeunit63.txt:183
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ToSalesLine
  - Incoming path 2: CASE 
    - Unresolved incoming values: ToSalesLine
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ToSalesLine
  - 105 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.SalesLineCheck

IF condition: SalesLineShowWarning(SalesLine,Recalculate)
- Source: Codeunit311.txt:51
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine, Recalculate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Rollback
- Source: Codeunit311.txt:54
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineShowWarning(SalesLine,Recalculate)) = True
    - Rollback := ShowAndHandleAvailabilityPage (source line 52)
      - Upstream ShowAndHandleAvailabilityPage has no tracked assignment on this path
  - Incoming path 2: IF (SalesLineShowWarning(SalesLine,Recalculate)) = False
    - Unresolved incoming values: Rollback
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLink.SalesLineCheckAvailShowWarning(SalesLine,TempAsmHeader,TempAsmLine)
- Source: Codeunit311.txt:55
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineShowWarning(SalesLine,Recalculate)) = True -> IF (NOT Rollback) = True
    - Unresolved incoming values: SalesLine, TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (SalesLineShowWarning(SalesLine,Recalculate)) = False -> IF (NOT Rollback) = True
    - Unresolved incoming values: SalesLine, TempAsmHeader, TempAsmLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.InsertSalesExtText

IF condition: ToSalesLine.FIND('>')
- Source: Codeunit378.txt:237
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: Codeunit378.txt:241
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True
    - LineSpacing := (ToSalesLine."Line No." - SalesLine."Line No.") DIV           (1 + TmpExtTextLine.COUNT) (source line 238)
      - Upstream ToSalesLine."Line No." has no tracked assignment on this path
      - Upstream SalesLine."Line No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TmpExtTextLine.FIND('-')
- Source: Codeunit378.txt:249
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = False
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.SalesCheckIfAnyExtText

IF condition: SalesLine."Line No." <> 0
- Source: Codeunit378.txt:34
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Unconditionally
- Source: Codeunit378.txt:39
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = True
    - Unresolved incoming values: Unconditionally
  - Incoming path 2: IF (SalesLine."Line No." <> 0) = False
    - Unresolved incoming values: Unconditionally
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine.Type
- Source: Codeunit378.txt:42
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(SalesLine."No.")
- Source: Codeunit378.txt:47
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::"G/L Account")
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(SalesLine."No.")
- Source: Codeunit378.txt:52
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::Item)
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Res.GET(SalesLine."No.")
- Source: Codeunit378.txt:57
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::Resource)
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AutoText
- Source: Codeunit378.txt:62
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = True -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 40)
  - Incoming path 2: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 40)
  - Incoming path 3: IF (SalesLine."Line No." <> 0) = True -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::" ")
    - AutoText := TRUE (source line 44)
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine."Document Type"
- Source: Codeunit378.txt:67
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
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

### Table 37.AutoReserve

IF condition: QtyToReserveBase <> 0
- Source: Table37.txt:3330
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToReserveBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FullAutoReservation
- Source: Table37.txt:3335
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToReserveBase <> 0) = True
    - Unresolved incoming values: FullAutoReservation
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text011,TRUE)
- Source: Table37.txt:3337
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToReserveBase <> 0) = True -> IF (NOT FullAutoReservation) = True
    - Unresolved incoming values: Text011
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.SalesLineShowWarning

IF condition: SalesLine."Drop Shipment"
- Source: Codeunit311.txt:120
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Drop Shipment [Field 73, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Drop Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.IsServiceItem
- Source: Codeunit311.txt:122
- Table field references:
  - SalesLine.IsServiceItem: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True
    - Unresolved incoming values: SalesLine.IsServiceItem
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False
    - Unresolved incoming values: SalesLine.IsServiceItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FullQtyIsForAsmToOrder
- Source: Codeunit311.txt:124
- Table field references:
  - SalesLine.FullQtyIsForAsmToOrder: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = True
    - Unresolved incoming values: SalesLine.FullQtyIsForAsmToOrder
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False -> IF (SalesLine.IsServiceItem) = True
    - Unresolved incoming values: SalesLine.FullQtyIsForAsmToOrder
  - Incoming path 3: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = False
    - Unresolved incoming values: SalesLine.FullQtyIsForAsmToOrder
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ShowWarningForThisItem(SalesLine."No.")
- Source: Codeunit311.txt:126
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True
    - Unresolved incoming values: SalesLine."No."
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True
    - Unresolved incoming values: SalesLine."No."
  - Incoming path 3: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = False -> IF (SalesLine.FullQtyIsForAsmToOrder) = True
    - Unresolved incoming values: SalesLine."No."
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldSalesLine.FIND
- Source: Codeunit311.txt:131
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True
    - Unresolved incoming values: OldSalesLine.FIND
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True
    - Unresolved incoming values: OldSalesLine.FIND
  - Incoming path 3: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = False -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True
    - Unresolved incoming values: OldSalesLine.FIND
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldSalesLine."Document Type" = OldSalesLine."Document Type"::Order) AND            (OldSalesLine."No." = SalesLine."No.") AND            (OldSalesLine."Variant Code" = SalesLine."Variant Code") AND            (OldSalesLine."Location Code"…
- Source: Codeunit311.txt:137
- Table field references:
  - OldSalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
  - OldSalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
  - OldSalesLine -> Table 37 (Sales Line).Variant Code [Field 5402, Code10]
  - SalesLine -> Table 37 (Sales Line).Variant Code [Field 5402, Code10]
  - OldSalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
  - SalesLine -> Table 37 (Sales Line).Location Code [Field 7, Code10]
  - OldSalesLine -> Table 37 (Sales Line).Bin Code [Field 5403, Code20]
  - 3 additional field references omitted.
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True
    - LookAheadDate := AvailableToPromise.AdjustedEndingDate(             CALCDATE(CompanyInfo."Check-Avail. Period Calc.",SalesLine."Shipment Date"),             CompanyInfo."Check-Avail. Time Bucket") (source line 133)
      - Upstream CompanyInfo."Check-Avail. Period Calc." has no tracked assignment on this path
      - Upstream SalesLine."Shipment Date" has no tracked assignment on this path
    - Unresolved incoming values: OldSalesLine."Document Type", OldSalesLine."No.", SalesLine."No.", OldSalesLine."Variant Code", SalesLine."Variant Code", OldSalesLine."Location Code", SalesLine."Location Code", OldSalesLine."Bin Code" (+3 more)
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True
    - LookAheadDate := AvailableToPromise.AdjustedEndingDate(             CALCDATE(CompanyInfo."Check-Avail. Period Calc.",SalesLine."Shipment Date"),             CompanyInfo."Check-Avail. Time Bucket") (source line 133)
      - Upstream CompanyInfo."Check-Avail. Period Calc." has no tracked assignment on this path
      - Upstream SalesLine."Shipment Date" has no tracked assignment on this path
    - Unresolved incoming values: OldSalesLine."Document Type", OldSalesLine."No.", SalesLine."No.", OldSalesLine."Variant Code", SalesLine."Variant Code", OldSalesLine."Location Code", SalesLine."Location Code", OldSalesLine."Bin Code" (+3 more)
  - Incoming path 3: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = False -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True
    - LookAheadDate := AvailableToPromise.AdjustedEndingDate(             CALCDATE(CompanyInfo."Check-Avail. Period Calc.",SalesLine."Shipment Date"),             CompanyInfo."Check-Avail. Time Bucket") (source line 133)
      - Upstream CompanyInfo."Check-Avail. Period Calc." has no tracked assignment on this path
      - Upstream SalesLine."Shipment Date" has no tracked assignment on this path
    - Unresolved incoming values: OldSalesLine."Document Type", OldSalesLine."No.", SalesLine."No.", OldSalesLine."Variant Code", SalesLine."Variant Code", OldSalesLine."Location Code", SalesLine."Location Code", OldSalesLine."Bin Code" (+3 more)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Document Type" = SalesLine."Document Type"::Order
- Source: Codeunit311.txt:153
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True -> IF ((OldSalesLine."Document Type" = OldSalesLine."Document Type"::Order) AND            (OldSalesLine."…) = True
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True -> IF ((OldSalesLine."Document Type" = OldSalesLine."Document Type"::Order) AND            (OldSalesLine."…) = True
    - Unresolved incoming values: SalesLine."Document Type"
  - Incoming path 3: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = False -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True -> IF ((OldSalesLine."Document Type" = OldSalesLine."Document Type"::Order) AND            (OldSalesLine."…) = True
    - Unresolved incoming values: SalesLine."Document Type"
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ShowAndHandleAvailabilityPage

IF condition: NOT GUIALLOWED
- Source: Codeunit311.txt:485
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.DeleteSalesLines

IF condition: SalesLine2.FIND('>')
- Source: Codeunit378.txt:381
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.ReadLines

IF condition: LanguageCode = ''
- Source: Codeunit378.txt:448
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:450
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:454
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: Codeunit378.txt:457
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExtTextLine.FIND('-')
- Source: Codeunit378.txt:466
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - Incoming path 2: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = False
  - Incoming path 3: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000832.ReservQuantity

CASE condition: SalesLine."Document Type"
- Source: Codeunit99000832.txt:132
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserve

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]
- Source: Codeunit99000845.txt:1206
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]
- Source: Codeunit99000845.txt:1209
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]
- Source: Codeunit99000845.txt:1212
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" = DATABASE::"Sales Line"
- Source: Codeunit99000845.txt:1216
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)
- Source: Codeunit99000845.txt:1217
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
  - ForSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" = DATABASE::"Sales Line"
- Source: Codeunit99000845.txt:1220
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CalcReservEntry."Source Subtype" = 5) AND (ForSalesLine.Quantity >= 0)
- Source: Codeunit99000845.txt:1221
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
  - ForSalesLine -> Table 37 (Sales Line).Quantity [Field 15, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True
    - Unresolved incoming values: CalcReservEntry."Source Subtype", ForSalesLine.Quantity
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: StopReservation
- Source: Codeunit99000845.txt:1224
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 5) AND (ForSalesLine.Quantity >= 0)) = True
    - StopReservation := TRUE (source line 1222)
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 5) AND (ForSalesLine.Quantity >= 0)) = True
    - StopReservation := TRUE (source line 1222)
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 5) AND (ForSalesLine.Quantity >= 0)) = True
    - StopReservation := TRUE (source line 1222)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))
- Source: Codeunit99000845.txt:1230
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: MaxQtyToReserveBase, RemainingQtyToReserveBase
  - Incoming path 2: CASE 
    - Unresolved incoming values: MaxQtyToReserveBase, RemainingQtyToReserveBase
  - Incoming path 3: CASE 
    - Unresolved incoming values: MaxQtyToReserveBase, RemainingQtyToReserveBase
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (RemainingQtyToReserveBase <> 0) AND          HandleItemTracking AND          ItemTrackingCode."SN Specific Tracking"
- Source: Codeunit99000845.txt:1235
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE 
    - RemainingQtyToReserveBase := MaxQtyToReserveBase (source line 1232)
      - Upstream MaxQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: HandleItemTracking, ItemTrackingCode."SN Specific Tracking"
  - Incoming path 2: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE 
    - RemainingQtyToReserveBase := MaxQtyToReserveBase (source line 1232)
      - Upstream MaxQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: HandleItemTracking, ItemTrackingCode."SN Specific Tracking"
  - Incoming path 3: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE 
    - RemainingQtyToReserveBase := MaxQtyToReserveBase (source line 1232)
      - Upstream MaxQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: HandleItemTracking, ItemTrackingCode."SN Specific Tracking"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainingQtyToReserveBase = 0
- Source: Codeunit99000845.txt:1242
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE  -> IF ((RemainingQtyToReserveBase <> 0) AND          HandleItemTracking AND          ItemTrackingCode."SN …) = True -> CASE 
    - RemainingQtyToReserveBase := 1 (source line 1239)
  - Incoming path 2: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE  -> IF ((RemainingQtyToReserveBase <> 0) AND          HandleItemTracking AND          ItemTrackingCode."SN …) = True -> CASE 
    - RemainingQtyToReserveBase := 1 (source line 1239)
  - Incoming path 3: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE  -> IF ((RemainingQtyToReserveBase <> 0) AND          HandleItemTracking AND          ItemTrackingCode."SN …) = True -> CASE 
    - RemainingQtyToReserveBase := 1 (source line 1239)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetSalesLine

IF condition: NewSalesLine.Type = NewSalesLine.Type::Item
- Source: Codeunit99000845.txt:134
- Table field references:
  - NewSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewSalesLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.SalesLineCheckAvailShowWarning

IF condition: SalesLine."Qty. to Assemble to Order" = 0
- Source: Table904.txt:765
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Qty. to Assemble to Order [Field 900, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Qty. to Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesSetup."Stockout Warning"
- Source: Table904.txt:769
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True
    - Unresolved incoming values: SalesSetup."Stockout Warning"
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False
    - Unresolved incoming values: SalesSetup."Stockout Warning"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.AsmToOrderExists(AsmHeader)
- Source: Table904.txt:774
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: AsmHeader
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False -> IF (NOT SalesSetup."Stockout Warning") = True
    - Unresolved incoming values: AsmHeader
  - Incoming path 3: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = False
    - Unresolved incoming values: AsmHeader
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.AsmToOrderExists(AsmHeader) AND NOT AsmLine.ISEMPTY
- Source: Table904.txt:781
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - Unresolved incoming values: AsmHeader, AsmLine.ISEMPTY
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False -> IF (NOT SalesSetup."Stockout Warning") = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - Unresolved incoming values: AsmHeader, AsmLine.ISEMPTY
  - Incoming path 3: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = False -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - Unresolved incoming values: AsmHeader, AsmLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ShowWarning

IF condition: NewItemNetChange >= 0
- Source: Codeunit311.txt:179
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewItemNetChange
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ShowWarningForThisItem

IF condition: NOT Item.GET(ItemNo)
- Source: Codeunit311.txt:505
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: Item."Stockout Warning"
- Source: Codeunit311.txt:507
- Table field references:
  - Item -> Table 27 (Item).Stockout Warning [Field 120, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesSetup."Stockout Warning"
- Source: Codeunit311.txt:515
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Item.GET(ItemNo)) = False -> CASE Item."Stockout Warning" IN (Item."Stockout Warning"::Default)
    - Unresolved incoming values: SalesSetup."Stockout Warning"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 5790.AdjustedEndingDate

IF condition: PeriodType = PeriodType::Day
- Source: Codeunit5790.txt:378
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PeriodType
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 905.ShowAvailability

IF condition: NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warning" AND NOT ShowPageEvenIfEnoughComponentsAvailable) OR          NOT GetWarningMode
- Source: Codeunit905.txt:516
- Table field references:
  - AssemblySetup -> Table 905 (Assembly Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED, AssemblySetup."Stockout Warning", ShowPageEvenIfEnoughComponentsAvailable, GetWarningMode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ShowPageEvenIfEnoughComponentsAvailable OR QtyAvailTooLow
- Source: Codeunit905.txt:531
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warnin…) = True
    - QtyAvailTooLow := QtyAvailToMake < TmpAssemblyHeader."Remaining Quantity" (source line 529)
      - Depends on QtyAvailToMake assigned AsmHeader."Remaining Quantity" at line 528
      - Upstream TmpAssemblyHeader."Remaining Quantity" has no tracked assignment on this path
    - Unresolved incoming values: ShowPageEvenIfEnoughComponentsAvailable
  - Incoming path 2: IF (NOT GUIALLOWED OR          TempAssemblyLine.ISEMPTY OR          (NOT AssemblySetup."Stockout Warnin…) = False
    - QtyAvailTooLow := QtyAvailToMake < TmpAssemblyHeader."Remaining Quantity" (source line 529)
      - Depends on QtyAvailToMake assigned AsmHeader."Remaining Quantity" at line 528
      - Upstream TmpAssemblyHeader."Remaining Quantity" has no tracked assignment on this path
    - Unresolved incoming values: ShowPageEvenIfEnoughComponentsAvailable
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

### Codeunit 99000845.AutoReserveOneLine

IF condition: RemainingQtyToReserveBase = 0
- Source: Codeunit99000845.txt:1261
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: RemainingQtyToReserveBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Item.GET(CalcReservEntry."Item No.")
- Source: Codeunit99000845.txt:1264
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RemainingQtyToReserveBase = 0) = True
    - Unresolved incoming values: CalcReservEntry."Item No."
  - Incoming path 2: IF (RemainingQtyToReserveBase = 0) = False
    - Unresolved incoming values: CalcReservEntry."Item No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:1269
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (RemainingQtyToReserveBase = 0) = False -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = False
    - Unresolved incoming values: Positive
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Costing Method" = Item."Costing Method"::LIFO
- Source: Codeunit99000845.txt:1272
- Table field references:
  - Item -> Table 27 (Item).Costing Method [Field 21, Option]
- Option member: Costing Method::LIFO - resolved; allowed values: FIFO, LIFO, Specific, Average, Standard
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True -> IF (Positive) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 2: IF (RemainingQtyToReserveBase = 0) = False -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = True -> IF (Positive) = True
    - Unresolved incoming values: Item."Costing Method"
  - Incoming path 3: IF (RemainingQtyToReserveBase = 0) = True -> IF (NOT Item.GET(CalcReservEntry."Item No.")) = False -> IF (Positive) = True
    - Unresolved incoming values: Item."Costing Method"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReservSummEntryNo
- Source: Codeunit99000845.txt:1286
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CalculateRemainingQty

CASE condition: CalcReservEntry."Source Type"
- Source: Codeunit99000845.txt:2072
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: CalcReservEntry."Source Subtype"
- Source: Codeunit99000845.txt:2122
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CallCalcReservedQtyOnPick

IF condition: Positive AND          (CalcReservEntry."Location Code" <> '') AND          Location.GET(CalcReservEntry."Location Code") AND          (Location."Bin Mandatory" OR Location."Require Pick")
- Source: Codeunit99000845.txt:3681
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Location Code [Field 3, Code10]
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Positive, CalcReservEntry."Location Code", Location."Bin Mandatory", Location."Require Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.GetItemSetup

IF condition: ReservEntry."Item No." <> Item."No."
- Source: Codeunit99000845.txt:3043
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Item No. [Field 2, Code20]
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry."Item No.", Item."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."Item Tracking Code" <> ''
- Source: Codeunit99000845.txt:3045
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry."Item No." <> Item."No.") = True
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetValueArray

CASE condition: EntryStatus
- Source: Codeunit99000845.txt:2439
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.AsmToOrderExists

IF condition: NOT ATOLink.AsmExistsForSalesLine(Rec)
- Source: Table37.txt:4901
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Rec
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.FullQtyIsForAsmToOrder

IF condition: "Qty. to Asm. to Order (Base)" = 0
- Source: Table37.txt:4908
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.IsServiceItem

IF condition: Type <> Type::Item
- Source: Table37.txt:5184
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "No." = ''
- Source: Table37.txt:5186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Type <> Type::Item) = True
  - Incoming path 2: IF (Type <> Type::Item) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.QtyBaseOnATO

IF condition: AsmToOrderExists(AsmHeader)
- Source: Table37.txt:4925
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AsmHeader
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.TransAvailAsmLinesToAsmLines

IF condition: FromAsmLine.FIND('-')
- Source: Table904.txt:852
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: InitQtyConsumed
- Source: Table904.txt:855
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromAsmLine.FIND('-')) = True
    - Unresolved incoming values: InitQtyConsumed
  - Incoming path 2: IF (FromAsmLine.FIND('-')) = False
    - Unresolved incoming values: InitQtyConsumed
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAsmLine.UpdateAvailWarning
- Source: Table904.txt:862
- Table field references:
  - ToAsmLine.UpdateAvailWarning: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (FromAsmLine.FIND('-')) = True -> IF (InitQtyConsumed) = True
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
  - Incoming path 2: IF (FromAsmLine.FIND('-')) = False -> IF (InitQtyConsumed) = True
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
  - Incoming path 3: IF (FromAsmLine.FIND('-')) = True -> IF (InitQtyConsumed) = False
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.TransAvailBOMCompToAsmLines

IF condition: BOMComponent.FIND('-')
- Source: Table904.txt:877
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToAsmLine.UpdateAvailWarning
- Source: Table904.txt:885
- Table field references:
  - ToAsmLine.UpdateAvailWarning: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (BOMComponent.FIND('-')) = True
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
  - Incoming path 2: IF (BOMComponent.FIND('-')) = False
    - Unresolved incoming values: ToAsmLine.UpdateAvailWarning
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.AsmOrderCalculate

IF condition: "Due Date" = 0D
- Source: Codeunit311.txt:422
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OldAssemblyHeader.FIND
- Source: Codeunit311.txt:429
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Due Date" = 0D) = True
    - Unresolved incoming values: OldAssemblyHeader.FIND
  - Incoming path 2: IF ("Due Date" = 0D) = False
    - Unresolved incoming values: OldAssemblyHeader.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldAssemblyHeader."Document Type" = OldAssemblyHeader."Document Type"::Order) AND              (OldAssemblyHeader."No." = "No.") AND              (OldAssemblyHeader."Item No." = "Item No.") AND              (OldAssemblyHeader."Variant Cod…
- Source: Codeunit311.txt:430
- Table field references:
  - OldAssemblyHeader -> Table 900 (Assembly Header).Document Type [Field 1, Option]
  - OldAssemblyHeader -> Table 900 (Assembly Header).No. [Field 2, Code20]
  - OldAssemblyHeader -> Table 900 (Assembly Header).Item No. [Field 10, Code20]
  - OldAssemblyHeader -> Table 900 (Assembly Header).Variant Code [Field 12, Code10]
  - OldAssemblyHeader -> Table 900 (Assembly Header).Location Code [Field 20, Code10]
  - OldAssemblyHeader -> Table 900 (Assembly Header).Bin Code [Field 33, Code20]
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, , , Blanket Order
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Due Date" = 0D) = True -> IF (OldAssemblyHeader.FIND) = True
    - Unresolved incoming values: OldAssemblyHeader."Document Type", OldAssemblyHeader."No.", OldAssemblyHeader."Location Code", OldAssemblyHeader."Bin Code"
  - Incoming path 2: IF ("Due Date" = 0D) = False -> IF (OldAssemblyHeader.FIND) = True
    - Unresolved incoming values: OldAssemblyHeader."Document Type", OldAssemblyHeader."No.", OldAssemblyHeader."Location Code", OldAssemblyHeader."Bin Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.Calculate

IF condition: NOT UseOrderPromise
- Source: Codeunit311.txt:210
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseOrderPromise
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item."No." = ItemNo
- Source: Codeunit311.txt:217
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT UseOrderPromise) = True
    - Unresolved incoming values: Item."No.", ItemNo
  - Incoming path 2: IF (NOT UseOrderPromise) = False
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.ConvertQty

IF condition: QtyPerUnitOfMeasure = 0
- Source: Codeunit311.txt:258
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyPerUnitOfMeasure
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.SetFilterOnItem

IF condition: UseOrderPromise
- Source: Codeunit311.txt:195
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: UseOrderPromise
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 905.AvailToPromise

IF condition: AssemblyLine.FINDSET
- Source: Codeunit905.txt:578
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: AssemblyLine.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineAbleToAssemble < OrderAbleToAssemble
- Source: Codeunit905.txt:582
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AssemblyLine.FINDSET) = True
    - Unresolved incoming values: LineAbleToAssemble, OrderAbleToAssemble
  - Incoming path 2: IF (AssemblyLine.FINDSET) = False
    - OrderAbleToAssemble := AsmHeader."Remaining Quantity" (source line 577)
      - Upstream AsmHeader."Remaining Quantity" has no tracked assignment on this path
    - Unresolved incoming values: LineAbleToAssemble
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineAvailabilityDate > 0D
- Source: Codeunit905.txt:585
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AssemblyLine.FINDSET) = True -> IF (LineAbleToAssemble < OrderAbleToAssemble) = True
    - Unresolved incoming values: LineAvailabilityDate
  - Incoming path 2: IF (AssemblyLine.FINDSET) = False -> IF (LineAbleToAssemble < OrderAbleToAssemble) = True
    - Unresolved incoming values: LineAvailabilityDate
  - Incoming path 3: IF (AssemblyLine.FINDSET) = True -> IF (LineAbleToAssemble < OrderAbleToAssemble) = False
    - Unresolved incoming values: LineAvailabilityDate
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineStartingDate > EarliestStartingDate
- Source: Codeunit905.txt:587
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (AssemblyLine.FINDSET) = True -> IF (LineAbleToAssemble < OrderAbleToAssemble) = True -> IF (LineAvailabilityDate > 0D) = True
    - LineStartingDate := CALCDATE(AssemblyLine."Lead-Time Offset",LineAvailabilityDate) (source line 586)
      - Upstream AssemblyLine."Lead-Time Offset" has no tracked assignment on this path
      - Upstream LineAvailabilityDate has no tracked assignment on this path
    - Unresolved incoming values: EarliestStartingDate
  - Incoming path 2: IF (AssemblyLine.FINDSET) = False -> IF (LineAbleToAssemble < OrderAbleToAssemble) = True -> IF (LineAvailabilityDate > 0D) = True
    - LineStartingDate := CALCDATE(AssemblyLine."Lead-Time Offset",LineAvailabilityDate) (source line 586)
      - Upstream AssemblyLine."Lead-Time Offset" has no tracked assignment on this path
      - Upstream LineAvailabilityDate has no tracked assignment on this path
    - Unresolved incoming values: EarliestStartingDate
  - Incoming path 3: IF (AssemblyLine.FINDSET) = True -> IF (LineAbleToAssemble < OrderAbleToAssemble) = False -> IF (LineAvailabilityDate > 0D) = True
    - LineStartingDate := CALCDATE(AssemblyLine."Lead-Time Offset",LineAvailabilityDate) (source line 586)
      - Upstream AssemblyLine."Lead-Time Offset" has no tracked assignment on this path
      - Upstream LineAvailabilityDate has no tracked assignment on this path
    - Unresolved incoming values: EarliestStartingDate
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserveAssemblyHeader

IF condition: CalcAssemblyHeader.FIND(Search)
- Source: Codeunit99000845.txt:1551
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Search
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive = (QtyThisLineBase < 0)
- Source: Codeunit99000845.txt:1557
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcAssemblyHeader.FIND(Search)) = True
    - QtyThisLineBase := CalcAssemblyHeader."Remaining Quantity (Base)" (source line 1555)
      - Upstream CalcAssemblyHeader."Remaining Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (CalcAssemblyHeader.FIND(Search)) = False
    - QtyThisLineBase := CalcAssemblyHeader."Remaining Quantity (Base)" (source line 1555)
      - Upstream CalcAssemblyHeader."Remaining Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserveAssemblyLine

IF condition: CalcAssemblyLine.FIND(Search)
- Source: Codeunit99000845.txt:1580
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Search
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive = (QtyThisLineBase > 0)
- Source: Codeunit99000845.txt:1586
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcAssemblyLine.FIND(Search)) = True
    - QtyThisLineBase := CalcAssemblyLine."Remaining Quantity (Base)" (source line 1584)
      - Upstream CalcAssemblyLine."Remaining Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (CalcAssemblyLine.FIND(Search)) = False
    - QtyThisLineBase := CalcAssemblyLine."Remaining Quantity (Base)" (source line 1584)
      - Upstream CalcAssemblyLine."Remaining Quantity (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserveItemLedgEntry

IF condition: NOT Location.GET(CalcReservEntry."Location Code")
- Source: Codeunit99000845.txt:1341
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Location Code [Field 3, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HandleItemTracking
- Source: Codeunit99000845.txt:1346
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.GET(CalcReservEntry."Location Code")) = True
    - Unresolved incoming values: HandleItemTracking
  - Incoming path 2: IF (NOT Location.GET(CalcReservEntry."Location Code")) = False
    - Unresolved incoming values: HandleItemTracking
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcItemLedgEntry.FIND(InvSearch)
- Source: Codeunit99000845.txt:1350
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.GET(CalcReservEntry."Location Code")) = True -> IF (HandleItemTracking) = True
    - Unresolved incoming values: InvSearch
  - Incoming path 2: IF (NOT Location.GET(CalcReservEntry."Location Code")) = False -> IF (HandleItemTracking) = True
    - Unresolved incoming values: InvSearch
  - Incoming path 3: IF (NOT Location.GET(CalcReservEntry."Location Code")) = True -> IF (HandleItemTracking) = False
    - Unresolved incoming values: InvSearch
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory" OR Location."Require Pick"
- Source: Codeunit99000845.txt:1351
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.GET(CalcReservEntry."Location Code")) = True -> IF (HandleItemTracking) = True -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Require Pick"
  - Incoming path 2: IF (NOT Location.GET(CalcReservEntry."Location Code")) = False -> IF (HandleItemTracking) = True -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Require Pick"
  - Incoming path 3: IF (NOT Location.GET(CalcReservEntry."Location Code")) = True -> IF (HandleItemTracking) = False -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Require Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AllocationsChanged
- Source: Codeunit99000845.txt:1361
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.GET(CalcReservEntry."Location Code")) = True -> IF (HandleItemTracking) = True -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True
    - Unresolved incoming values: AllocationsChanged
  - Incoming path 2: IF (NOT Location.GET(CalcReservEntry."Location Code")) = False -> IF (HandleItemTracking) = True -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True
    - Unresolved incoming values: AllocationsChanged
  - Incoming path 3: IF (NOT Location.GET(CalcReservEntry."Location Code")) = True -> IF (HandleItemTracking) = False -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True
    - Unresolved incoming values: AllocationsChanged
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0
- Source: Codeunit99000845.txt:1366
- Table field references:
  - CalcItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - CalcItemLedgEntry -> Table 32 (Item Ledger Entry).Reserved Quantity [Field 70, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.GET(CalcReservEntry."Location Code")) = True -> IF (HandleItemTracking) = True -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True
    - Unresolved incoming values: CalcItemLedgEntry."Remaining Quantity", CalcItemLedgEntry."Reserved Quantity"
  - Incoming path 2: IF (NOT Location.GET(CalcReservEntry."Location Code")) = False -> IF (HandleItemTracking) = True -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True
    - Unresolved incoming values: CalcItemLedgEntry."Remaining Quantity", CalcItemLedgEntry."Reserved Quantity"
  - Incoming path 3: IF (NOT Location.GET(CalcReservEntry."Location Code")) = True -> IF (HandleItemTracking) = False -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True
    - Unresolved incoming values: CalcItemLedgEntry."Remaining Quantity", CalcItemLedgEntry."Reserved Quantity"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(CalcItemLedgEntry."Remaining Quantity" -                  CalcItemLedgEntry."Reserved Quantity") > ABS(RemainingQtyToReserveBase)
- Source: Codeunit99000845.txt:1369
- Table field references:
  - CalcItemLedgEntry -> Table 32 (Item Ledger Entry).Remaining Quantity [Field 13, Decimal]
  - CalcItemLedgEntry -> Table 32 (Item Ledger Entry).Reserved Quantity [Field 70, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT Location.GET(CalcReservEntry."Location Code")) = True -> IF (HandleItemTracking) = True -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True
    - Unresolved incoming values: CalcItemLedgEntry."Remaining Quantity", CalcItemLedgEntry."Reserved Quantity", RemainingQtyToReserveBase
  - Incoming path 2: IF (NOT Location.GET(CalcReservEntry."Location Code")) = False -> IF (HandleItemTracking) = True -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True
    - Unresolved incoming values: CalcItemLedgEntry."Remaining Quantity", CalcItemLedgEntry."Reserved Quantity", RemainingQtyToReserveBase
  - Incoming path 3: IF (NOT Location.GET(CalcReservEntry."Location Code")) = True -> IF (HandleItemTracking) = False -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True
    - Unresolved incoming values: CalcItemLedgEntry."Remaining Quantity", CalcItemLedgEntry."Reserved Quantity", RemainingQtyToReserveBase
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive = (QtyThisLineBase < 0)
- Source: Codeunit99000845.txt:1379
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HandleItemTracking) = True -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True -> IF (ABS(CalcItemLedgEntry."Remaining Quantity" -                  CalcItemLedgEntry."Reserved Quantity"…) = True
    - QtyThisLineBase := ABS(RemainingQtyToReserveBase) (source line 1373)
      - Upstream RemainingQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (HandleItemTracking) = True -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True -> IF (ABS(CalcItemLedgEntry."Remaining Quantity" -                  CalcItemLedgEntry."Reserved Quantity"…) = True
    - QtyThisLineBase := ABS(RemainingQtyToReserveBase) (source line 1373)
      - Upstream RemainingQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (HandleItemTracking) = False -> IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True -> IF (ABS(CalcItemLedgEntry."Remaining Quantity" -                  CalcItemLedgEntry."Reserved Quantity"…) = True
    - QtyThisLineBase := ABS(RemainingQtyToReserveBase) (source line 1373)
      - Upstream RemainingQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Location."Bin Mandatory" OR Location."Require Pick") AND                (TotalAvailQty + QtyOnOutBound < QtyThisLineBase)
- Source: Codeunit99000845.txt:1384
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True -> IF (ABS(CalcItemLedgEntry."Remaining Quantity" -                  CalcItemLedgEntry."Reserved Quantity"…) = True -> IF (Positive = (QtyThisLineBase < 0)) = True
    - QtyThisLineBase := 0 (source line 1380)
    - Unresolved incoming values: Location."Bin Mandatory", Location."Require Pick", TotalAvailQty, QtyOnOutBound
  - Incoming path 2: IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True -> IF (ABS(CalcItemLedgEntry."Remaining Quantity" -                  CalcItemLedgEntry."Reserved Quantity"…) = True -> IF (Positive = (QtyThisLineBase < 0)) = True
    - QtyThisLineBase := 0 (source line 1380)
    - Unresolved incoming values: Location."Bin Mandatory", Location."Require Pick", TotalAvailQty, QtyOnOutBound
  - Incoming path 3: IF (CalcItemLedgEntry.FIND(InvSearch)) = True -> IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True -> IF (ABS(CalcItemLedgEntry."Remaining Quantity" -                  CalcItemLedgEntry."Reserved Quantity"…) = True -> IF (Positive = (QtyThisLineBase < 0)) = True
    - QtyThisLineBase := 0 (source line 1380)
    - Unresolved incoming values: Location."Bin Mandatory", Location."Require Pick", TotalAvailQty, QtyOnOutBound
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (TotalAvailQty + QtyOnOutBound) < 0
- Source: Codeunit99000845.txt:1387
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True -> IF (ABS(CalcItemLedgEntry."Remaining Quantity" -                  CalcItemLedgEntry."Reserved Quantity"…) = True -> IF (Positive = (QtyThisLineBase < 0)) = True -> IF ((Location."Bin Mandatory" OR Location."Require Pick") AND                (TotalAvailQty + QtyOnOutB…) = True
    - Unresolved incoming values: TotalAvailQty, QtyOnOutBound
  - Incoming path 2: IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True -> IF (ABS(CalcItemLedgEntry."Remaining Quantity" -                  CalcItemLedgEntry."Reserved Quantity"…) = True -> IF (Positive = (QtyThisLineBase < 0)) = True -> IF ((Location."Bin Mandatory" OR Location."Require Pick") AND                (TotalAvailQty + QtyOnOutB…) = True
    - Unresolved incoming values: TotalAvailQty, QtyOnOutBound
  - Incoming path 3: IF (Location."Bin Mandatory" OR Location."Require Pick") = True -> IF (AllocationsChanged) = True -> IF ((CalcItemLedgEntry."Remaining Quantity" -               CalcItemLedgEntry."Reserved Quantity") <> 0) = True -> IF (ABS(CalcItemLedgEntry."Remaining Quantity" -                  CalcItemLedgEntry."Reserved Quantity"…) = True -> IF (Positive = (QtyThisLineBase < 0)) = True -> IF ((Location."Bin Mandatory" OR Location."Require Pick") AND                (TotalAvailQty + QtyOnOutB…) = True
    - Unresolved incoming values: TotalAvailQty, QtyOnOutBound
  - 45 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CallCreateReservation(RemainingQtyToReserve,RemainingQtyToReserveBase,0,                  Description,0D,QtyThisLine,QtyThisLineBase,CallTrackingSpecification)
- Source: Codeunit99000845.txt:1401
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: RemainingQtyToReserve, RemainingQtyToReserveBase, Description, QtyThisLine, QtyThisLineBase, CallTrackingSpecification
  - Incoming path 2: CASE 
    - Unresolved incoming values: RemainingQtyToReserve, RemainingQtyToReserveBase, Description, QtyThisLine, QtyThisLineBase, CallTrackingSpecification
  - Incoming path 3: CASE 
    - Unresolved incoming values: RemainingQtyToReserve, RemainingQtyToReserveBase, Description, QtyThisLine, QtyThisLineBase, CallTrackingSpecification
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory" OR Location."Require Pick"
- Source: Codeunit99000845.txt:1404
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (CallCreateReservation(RemainingQtyToReserve,RemainingQtyToReserveBase,0,                  Descripti…) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Require Pick"
  - Incoming path 2: CASE  -> IF (CallCreateReservation(RemainingQtyToReserve,RemainingQtyToReserveBase,0,                  Descripti…) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Require Pick"
  - Incoming path 3: CASE  -> IF (CallCreateReservation(RemainingQtyToReserve,RemainingQtyToReserveBase,0,                  Descripti…) = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Require Pick"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserveJobPlanningLine

IF condition: CalcJobPlanningLine.FIND(Search)
- Source: Codeunit99000845.txt:1695
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Search
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive = (QtyThisLineBase > 0)
- Source: Codeunit99000845.txt:1701
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcJobPlanningLine.FIND(Search)) = True
    - QtyThisLineBase := CalcJobPlanningLine."Remaining Qty. (Base)" (source line 1699)
      - Upstream CalcJobPlanningLine."Remaining Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (CalcJobPlanningLine.FIND(Search)) = False
    - QtyThisLineBase := CalcJobPlanningLine."Remaining Qty. (Base)" (source line 1699)
      - Upstream CalcJobPlanningLine."Remaining Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserveProdOrderComp

IF condition: CalcProdOrderComp.FIND(Search)
- Source: Codeunit99000845.txt:1521
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Search
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive = (QtyThisLineBase > 0)
- Source: Codeunit99000845.txt:1527
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcProdOrderComp.FIND(Search)) = True
    - QtyThisLineBase := CalcProdOrderComp."Remaining Qty. (Base)" (source line 1525)
      - Upstream CalcProdOrderComp."Remaining Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (CalcProdOrderComp.FIND(Search)) = False
    - QtyThisLineBase := CalcProdOrderComp."Remaining Qty. (Base)" (source line 1525)
      - Upstream CalcProdOrderComp."Remaining Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserveProdOrderLine

IF condition: CalcProdOrderLine.FIND(Search)
- Source: Codeunit99000845.txt:1492
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Search
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive = (QtyThisLineBase < 0)
- Source: Codeunit99000845.txt:1498
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcProdOrderLine.FIND(Search)) = True
    - QtyThisLineBase := CalcProdOrderLine."Remaining Qty. (Base)" (source line 1496)
      - Upstream CalcProdOrderLine."Remaining Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (CalcProdOrderLine.FIND(Search)) = False
    - QtyThisLineBase := CalcProdOrderLine."Remaining Qty. (Base)" (source line 1496)
      - Upstream CalcProdOrderLine."Remaining Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReservePurchLine

IF condition: CalcPurchLine.FIND(Search)
- Source: Codeunit99000845.txt:1418
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Search
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservSummEntryNo = 16
- Source: Codeunit99000845.txt:1423
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcPurchLine.FIND(Search)) = True
    - Unresolved incoming values: ReservSummEntryNo
  - Incoming path 2: IF (CalcPurchLine.FIND(Search)) = False
    - Unresolved incoming values: ReservSummEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Positive = (QtyThisLineBase < 0)) AND (ReservSummEntryNo <> 16) OR              (Positive = (QtyThisLineBase > 0)) AND (ReservSummEntryNo = 16)
- Source: Codeunit99000845.txt:1427
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcPurchLine.FIND(Search)) = True -> IF (ReservSummEntryNo = 16) = True
    - QtyThisLineBase := CalcPurchLine."Outstanding Qty. (Base)" (source line 1422)
      - Upstream CalcPurchLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive, ReservSummEntryNo
  - Incoming path 2: IF (CalcPurchLine.FIND(Search)) = False -> IF (ReservSummEntryNo = 16) = True
    - QtyThisLineBase := CalcPurchLine."Outstanding Qty. (Base)" (source line 1422)
      - Upstream CalcPurchLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive, ReservSummEntryNo
  - Incoming path 3: IF (CalcPurchLine.FIND(Search)) = True -> IF (ReservSummEntryNo = 16) = False
    - QtyThisLineBase := CalcPurchLine."Outstanding Qty. (Base)" (source line 1422)
      - Upstream CalcPurchLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive, ReservSummEntryNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserveSalesLine

IF condition: CalcSalesLine.FIND(Search)
- Source: Codeunit99000845.txt:1458
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Search
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservSummEntryNo = 36
- Source: Codeunit99000845.txt:1463
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcSalesLine.FIND(Search)) = True
    - Unresolved incoming values: ReservSummEntryNo
  - Incoming path 2: IF (CalcSalesLine.FIND(Search)) = False
    - Unresolved incoming values: ReservSummEntryNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (Positive = (QtyThisLineBase > 0)) AND (ReservSummEntryNo <> 36) OR              (Positive = (QtyThisLineBase < 0)) AND (ReservSummEntryNo = 36)
- Source: Codeunit99000845.txt:1467
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcSalesLine.FIND(Search)) = True -> IF (ReservSummEntryNo = 36) = True
    - QtyThisLineBase := CalcSalesLine."Outstanding Qty. (Base)" (source line 1462)
      - Upstream CalcSalesLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive, ReservSummEntryNo
  - Incoming path 2: IF (CalcSalesLine.FIND(Search)) = False -> IF (ReservSummEntryNo = 36) = True
    - QtyThisLineBase := CalcSalesLine."Outstanding Qty. (Base)" (source line 1462)
      - Upstream CalcSalesLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive, ReservSummEntryNo
  - Incoming path 3: IF (CalcSalesLine.FIND(Search)) = True -> IF (ReservSummEntryNo = 36) = False
    - QtyThisLineBase := CalcSalesLine."Outstanding Qty. (Base)" (source line 1462)
      - Upstream CalcSalesLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive, ReservSummEntryNo
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserveServLine

IF condition: CalcServiceLine.FIND(Search)
- Source: Codeunit99000845.txt:1666
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Search
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive = (QtyThisLineBase > 0)
- Source: Codeunit99000845.txt:1672
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcServiceLine.FIND(Search)) = True
    - QtyThisLineBase := CalcServiceLine."Outstanding Qty. (Base)" (source line 1670)
      - Upstream CalcServiceLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (CalcServiceLine.FIND(Search)) = False
    - QtyThisLineBase := CalcServiceLine."Outstanding Qty. (Base)" (source line 1670)
      - Upstream CalcServiceLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserveTransLine

IF condition: CalcTransLine.FIND(Search)
- Source: Codeunit99000845.txt:1616
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Search
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive = (QtyThisLineBase < 0)
- Source: Codeunit99000845.txt:1627
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcTransLine.FIND(Search)) = True
    - QtyThisLineBase := -CalcTransLine."Outstanding Qty. (Base)" (source line 1623)
      - Upstream CalcTransLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (CalcTransLine.FIND(Search)) = False
    - QtyThisLineBase := -CalcTransLine."Outstanding Qty. (Base)" (source line 1623)
      - Upstream CalcTransLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive = (QtyThisLineBase < 0)
- Source: Codeunit99000845.txt:1640
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcTransLine.FIND(Search)) = True -> IF (Positive = (QtyThisLineBase < 0)) = True
    - QtyThisLineBase := CalcTransLine."Outstanding Qty. (Base)" (source line 1636)
      - Upstream CalcTransLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - Incoming path 2: IF (CalcTransLine.FIND(Search)) = False -> IF (Positive = (QtyThisLineBase < 0)) = True
    - QtyThisLineBase := CalcTransLine."Outstanding Qty. (Base)" (source line 1636)
      - Upstream CalcTransLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - Incoming path 3: IF (CalcTransLine.FIND(Search)) = True -> IF (Positive = (QtyThisLineBase < 0)) = False
    - QtyThisLineBase := CalcTransLine."Outstanding Qty. (Base)" (source line 1636)
      - Upstream CalcTransLine."Outstanding Qty. (Base)" has no tracked assignment on this path
    - Unresolved incoming values: Positive
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CalcReservedQtyOnPick

IF condition: "Lot No." <> ''
- Source: Codeunit99000845.txt:3702
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: Codeunit99000845.txt:3704
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True
  - Incoming path 2: IF ("Lot No." <> '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit99000845.txt:3714
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = False
    - Unresolved incoming values: Location."Bin Mandatory"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Lot No." <> ''
- Source: Codeunit99000845.txt:3723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 2: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True
  - Incoming path 3: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = False -> IF (Location."Bin Mandatory") = True
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Serial No." <> ''
- Source: Codeunit99000845.txt:3725
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True
  - Incoming path 2: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True
  - Incoming path 3: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = False -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Pick"
- Source: Codeunit99000845.txt:3729
- Table field references:
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 2: IF ("Lot No." <> '') = False -> IF ("Serial No." <> '') = True -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 3: IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = False -> IF (Location."Bin Mandatory") = True -> IF ("Lot No." <> '') = True -> IF ("Serial No." <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.AtSKU

IF condition: NOT FINDFIRST
- Source: Codeunit99000855.txt:35
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Components at Location" = ''
- Source: Codeunit99000855.txt:65
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True
  - Incoming path 2: IF (NOT FINDFIRST) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: MfgSetup."Components at Location" <> ''
- Source: Codeunit99000855.txt:66
- Table field references:
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Components at Location [Field 39, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True
    - Unresolved incoming values: MfgSetup."Components at Location"
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF ("Components at Location" = '') = True
    - Unresolved incoming values: MfgSetup."Components at Location"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT("Safety Lead Time") = ''
- Source: Codeunit99000855.txt:72
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = False
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FORMAT(MfgSetup."Default Safety Lead Time") <> ''
- Source: Codeunit99000855.txt:73
- Table field references:
  - MfgSetup -> Table 99000765 (Manufacturing Setup).Default Safety Lead Time [Field 42, DateFormula]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True -> IF (FORMAT("Safety Lead Time") = '') = True
    - Unresolved incoming values: MfgSetup."Default Safety Lead Time"
  - Incoming path 2: IF (NOT FINDFIRST) = False -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = True -> IF (FORMAT("Safety Lead Time") = '') = True
    - Unresolved incoming values: MfgSetup."Default Safety Lead Time"
  - Incoming path 3: IF (NOT FINDFIRST) = True -> IF ("Components at Location" = '') = True -> IF (MfgSetup."Components at Location" <> '') = False -> IF (FORMAT("Safety Lead Time") = '') = True
    - Unresolved incoming values: MfgSetup."Default Safety Lead Time"
  - 3 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 498.UpdateReservFrom

IF condition: NOT FormIsOpen
- Source: Page498.txt:742
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: FormIsOpen
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ReservEntry."Source Type"
- Source: Page498.txt:745
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Document Type" = SalesLine."Document Type"::"Return Order"
- Source: Page498.txt:750
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FormIsOpen) = False -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line")
    - Unresolved incoming values: SalesLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchLine."Document Type" = PurchLine."Document Type"::"Return Order"
- Source: Page498.txt:774
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
- Option member: Document Type::Return Order - resolved; allowed values: Quote, Order, Invoice, Credit Memo, Blanket Order, Return Order
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FormIsOpen) = False -> CASE ReservEntry."Source Type" IN (DATABASE::"Purchase Line")
    - Unresolved incoming values: PurchLine."Document Type"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ReservEntry."Source Subtype" = 0
- Source: Page498.txt:847
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FormIsOpen) = False -> CASE ReservEntry."Source Type" IN (DATABASE::"Transfer Line")
    - Unresolved incoming values: ReservEntry."Source Subtype"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: HandleItemTracking
- Source: Page498.txt:888
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line") -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True
    - Unresolved incoming values: HandleItemTracking
  - Incoming path 2: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line") -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = False
    - Unresolved incoming values: HandleItemTracking
  - Incoming path 3: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Requisition Line")
    - Unresolved incoming values: HandleItemTracking
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FINDSET
- Source: Page498.txt:891
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line") -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (HandleItemTracking) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 2: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line") -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = False -> IF (HandleItemTracking) = True
    - Unresolved incoming values: FINDSET
  - Incoming path 3: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Requisition Line") -> IF (HandleItemTracking) = True
    - Unresolved incoming values: FINDSET
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyReserved - QtyReservedIT) > 0.00001
- Source: Page498.txt:896
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line") -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (HandleItemTracking) = True -> IF (FINDSET) = True
    - QtyReservedIT := ROUND(QtyReservedBase / QtyPerUOM,0.00001) (source line 895)
      - Upstream QtyReservedBase has no tracked assignment on this path
      - Upstream QtyPerUOM has no tracked assignment on this path
    - Unresolved incoming values: QtyReserved
  - Incoming path 2: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line") -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = False -> IF (HandleItemTracking) = True -> IF (FINDSET) = True
    - QtyReservedIT := ROUND(QtyReservedBase / QtyPerUOM,0.00001) (source line 895)
      - Upstream QtyReservedBase has no tracked assignment on this path
      - Upstream QtyPerUOM has no tracked assignment on this path
    - Unresolved incoming values: QtyReserved
  - Incoming path 3: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Requisition Line") -> IF (HandleItemTracking) = True -> IF (FINDSET) = True
    - QtyReservedIT := ROUND(QtyReservedBase / QtyPerUOM,0.00001) (source line 895)
      - Upstream QtyReservedBase has no tracked assignment on this path
      - Upstream QtyPerUOM has no tracked assignment on this path
    - Unresolved incoming values: QtyReserved
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(ItemTrackingQtyToReserve - QtyToReserve) > 0.00001
- Source: Page498.txt:899
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line") -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = True -> IF (HandleItemTracking) = True -> IF (FINDSET) = True -> IF (ABS(QtyReserved - QtyReservedIT) > 0.00001) = True
    - Unresolved incoming values: ItemTrackingQtyToReserve, QtyToReserve
  - Incoming path 2: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Sales Line") -> IF (SalesLine."Document Type" = SalesLine."Document Type"::"Return Order") = False -> IF (HandleItemTracking) = True -> IF (FINDSET) = True -> IF (ABS(QtyReserved - QtyReservedIT) > 0.00001) = True
    - Unresolved incoming values: ItemTrackingQtyToReserve, QtyToReserve
  - Incoming path 3: IF (NOT FormIsOpen) = True -> CASE ReservEntry."Source Type" IN (DATABASE::"Requisition Line") -> IF (HandleItemTracking) = True -> IF (FINDSET) = True -> IF (ABS(QtyReserved - QtyReservedIT) > 0.00001) = True
    - Unresolved incoming values: ItemTrackingQtyToReserve, QtyToReserve
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FormIsOpen
- Source: Page498.txt:906
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT FormIsOpen) = True -> CASE 
    - Unresolved incoming values: FormIsOpen
  - Incoming path 2: IF (NOT FormIsOpen) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormIsOpen
  - Incoming path 3: IF (NOT FormIsOpen) = True -> CASE  -> CASE 
    - Unresolved incoming values: FormIsOpen
  - 77 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 337.Lock

IF condition: "Item No." <> ''
- Source: Table337.txt:260
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Rec2.FINDLAST
- Source: Table337.txt:263
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ("Item No." <> '') = True
    - Unresolved incoming values: Rec2.FINDLAST
  - Incoming path 2: IF ("Item No." <> '') = False
    - Unresolved incoming values: Rec2.FINDLAST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 37.GetItem

IF condition: "No." <> Item."No."
- Source: Table37.txt:3001
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 900.ValidateDates

CASE condition: FieldNumToCalculateFrom
- Source: Table900.txt:908
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DoNotValidateButJustAssign
- Source: Table900.txt:913
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Due Date"))
    - Unresolved incoming values: DoNotValidateButJustAssign
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DoNotValidateButJustAssign
- Source: Table900.txt:925
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Ending Date"))
    - Unresolved incoming values: DoNotValidateButJustAssign
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT IsAsmToOrder
- Source: Table900.txt:929
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Ending Date")) -> IF (DoNotValidateButJustAssign) = False
    - Unresolved incoming values: IsAsmToOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Due Date" <> NewDueDate
- Source: Table900.txt:930
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Ending Date")) -> IF (DoNotValidateButJustAssign) = False -> IF (NOT IsAsmToOrder) = True
    - Unresolved incoming values: NewDueDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GUIALLOWED AND                      CONFIRM(STRSUBSTNO(Text012,                          STRSUBSTNO(Text010,                            STRSUBSTNO(Text011,FIELDCAPTION("Ending Date"),xRec."Ending Date","Ending Date")),                     …
- Source: Table900.txt:931
- Table field references:
  - xRec.Ending Date: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Ending Date")) -> IF (DoNotValidateButJustAssign) = False -> IF (NOT IsAsmToOrder) = True -> IF ("Due Date" <> NewDueDate) = True
    - Unresolved incoming values: GUIALLOWED, Text012, Text010, Text011, xRec."Ending Date", Text013, NewDueDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: DoNotValidateButJustAssign
- Source: Table900.txt:948
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Starting Date"))
    - Unresolved incoming values: DoNotValidateButJustAssign
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: IsAsmToOrder
- Source: Table900.txt:952
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Starting Date")) -> IF (DoNotValidateButJustAssign) = False
    - Unresolved incoming values: IsAsmToOrder
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Ending Date" <> NewEndDate
- Source: Table900.txt:953
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Starting Date")) -> IF (DoNotValidateButJustAssign) = False -> IF (IsAsmToOrder) = True
    - Unresolved incoming values: NewEndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GUIALLOWED AND                      CONFIRM(STRSUBSTNO(Text012,                          STRSUBSTNO(Text010,                            STRSUBSTNO(Text011,FIELDCAPTION("Starting Date"),xRec."Starting Date","Starting Date")),               …
- Source: Table900.txt:954
- Table field references:
  - xRec.Starting Date: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Starting Date")) -> IF (DoNotValidateButJustAssign) = False -> IF (IsAsmToOrder) = True -> IF ("Ending Date" <> NewEndDate) = True
    - Unresolved incoming values: GUIALLOWED, Text012, Text010, Text011, xRec."Starting Date", Text013, NewEndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ("Ending Date" <> NewEndDate) OR ("Due Date" <> NewDueDate)
- Source: Table900.txt:964
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Starting Date")) -> IF (DoNotValidateButJustAssign) = False -> IF (IsAsmToOrder) = False
    - NewDueDate := CalcDueDateFromEndDate(NewEndDate) (source line 947)
      - Upstream NewEndDate has no tracked assignment on this path
    - Unresolved incoming values: NewEndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GUIALLOWED AND                      CONFIRM(STRSUBSTNO(Text012,                          STRSUBSTNO(Text010,                            STRSUBSTNO(Text011,FIELDCAPTION("Starting Date"),xRec."Starting Date","Starting Date")),               …
- Source: Table900.txt:965
- Table field references:
  - xRec.Starting Date: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Starting Date")) -> IF (DoNotValidateButJustAssign) = False -> IF (IsAsmToOrder) = False -> IF (("Ending Date" <> NewEndDate) OR ("Due Date" <> NewDueDate)) = True
    - NewDueDate := CalcDueDateFromEndDate(NewEndDate) (source line 947)
      - Upstream NewEndDate has no tracked assignment on this path
    - Unresolved incoming values: GUIALLOWED, Text012, Text010, Text011, xRec."Starting Date", Text013, Text014, NewEndDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Due Date" < "Ending Date"
- Source: Table900.txt:980
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Due Date")) -> IF (DoNotValidateButJustAssign) = True
  - Incoming path 2: CASE FieldNumToCalculateFrom IN (FIELDNO("Due Date")) -> IF (DoNotValidateButJustAssign) = False
  - Incoming path 3: CASE FieldNumToCalculateFrom IN (FIELDNO("Ending Date")) -> IF (DoNotValidateButJustAssign) = True
  - 12 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: "Ending Date" < "Starting Date"
- Source: Table900.txt:982
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE FieldNumToCalculateFrom IN (FIELDNO("Due Date")) -> IF (DoNotValidateButJustAssign) = True -> IF ("Due Date" < "Ending Date") = True
  - Incoming path 2: CASE FieldNumToCalculateFrom IN (FIELDNO("Due Date")) -> IF (DoNotValidateButJustAssign) = False -> IF ("Due Date" < "Ending Date") = True
  - Incoming path 3: CASE FieldNumToCalculateFrom IN (FIELDNO("Ending Date")) -> IF (DoNotValidateButJustAssign) = True -> IF ("Due Date" < "Ending Date") = True
  - 27 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 901.UpdateAvailWarning

IF condition: Type = Type::Item
- Source: Table901.txt:679
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.TransAvailAsmHeaderToAsmLine

IF condition: NewAsmHeader."Location Code" <> AsmHeader."Location Code"
- Source: Table904.txt:919
- Table field references:
  - NewAsmHeader -> Table 900 (Assembly Header).Location Code [Field 20, Code10]
  - AsmHeader -> Table 900 (Assembly Header).Location Code [Field 20, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewAsmHeader."Location Code", AsmHeader."Location Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmLine.Type = AsmLine.Type::Item
- Source: Table904.txt:921
- Table field references:
  - AsmLine -> Table 901 (Assembly Line).Type [Field 10, Option]
- Option member: Type::Item - resolved; allowed values: [, Item, Resource]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (NewAsmHeader."Location Code" <> AsmHeader."Location Code") = True
    - Unresolved incoming values: AsmLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewAsmHeader."Due Date" <> AsmHeader."Due Date"
- Source: Table904.txt:924
- Table field references:
  - NewAsmHeader -> Table 900 (Assembly Header).Due Date [Field 24, Date]
  - AsmHeader -> Table 900 (Assembly Header).Due Date [Field 24, Date]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NewAsmHeader."Location Code" <> AsmHeader."Location Code") = True -> IF (AsmLine.Type = AsmLine.Type::Item) = True
    - Unresolved incoming values: NewAsmHeader."Due Date", AsmHeader."Due Date"
  - Incoming path 2: IF (NewAsmHeader."Location Code" <> AsmHeader."Location Code") = True -> IF (AsmLine.Type = AsmLine.Type::Item) = False
    - Unresolved incoming values: NewAsmHeader."Due Date", AsmHeader."Due Date"
  - Incoming path 3: IF (NewAsmHeader."Location Code" <> AsmHeader."Location Code") = False
    - Unresolved incoming values: NewAsmHeader."Due Date", AsmHeader."Due Date"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.TransAvailBOMCompToAsmLine

IF condition: NOT ItemUOM.GET(BOMComponent."No.",BOMComponent."Unit of Measure Code")
- Source: Table904.txt:937
- Table field references:
  - BOMComponent -> Table 90 (BOM Component).No. [Field 4, Code20]
  - BOMComponent -> Table 90 (BOM Component).Unit of Measure Code [Field 7, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: BOMComponent."No.", BOMComponent."Unit of Measure Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.AsmOrderLineShowWarning

IF condition: OldAssemblyLine.FIND
- Source: Codeunit311.txt:386
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: OldAssemblyLine.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (OldAssemblyLine."Document Type" = OldAssemblyLine."Document Type"::Order) AND            (OldAssemblyLine.Type = OldAssemblyLine.Type::Item) AND            (OldAssemblyLine."No." = AssemblyLine."No.") AND            (OldAssemblyLine."Vari…
- Source: Codeunit311.txt:387
- Table field references:
  - OldAssemblyLine -> Table 901 (Assembly Line).Document Type [Field 1, Option]
  - OldAssemblyLine -> Table 901 (Assembly Line).Type [Field 10, Option]
  - OldAssemblyLine -> Table 901 (Assembly Line).No. [Field 11, Code20]
  - AssemblyLine -> Table 901 (Assembly Line).No. [Field 11, Code20]
  - OldAssemblyLine -> Table 901 (Assembly Line).Variant Code [Field 12, Code10]
  - AssemblyLine -> Table 901 (Assembly Line).Variant Code [Field 12, Code10]
  - OldAssemblyLine -> Table 901 (Assembly Line).Location Code [Field 20, Code10]
  - AssemblyLine -> Table 901 (Assembly Line).Location Code [Field 20, Code10]
  - 2 additional field references omitted.
- Option member: Document Type::Order - resolved; allowed values: Quote, Order, , , Blanket Order
- Option member: Type::Item - resolved; allowed values: [, Item, Resource]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (OldAssemblyLine.FIND) = True
    - Unresolved incoming values: OldAssemblyLine."Document Type", OldAssemblyLine.Type, OldAssemblyLine."No.", AssemblyLine."No.", OldAssemblyLine."Variant Code", AssemblyLine."Variant Code", OldAssemblyLine."Location Code", AssemblyLine."Location Code" (+2 more)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 6502.ReleaseForReservation3

IF condition: CalcItemLedgEntry.FINDSET
- Source: Codeunit6502.txt:605
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcItemLedgEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AvailableToReserve < RemainingQtyToReserve
- Source: Codeunit6502.txt:612
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcItemLedgEntry.FINDSET) = True
    - Unresolved incoming values: AvailableToReserve, RemainingQtyToReserve
  - Incoming path 2: IF (CalcItemLedgEntry.FINDSET) = False
    - Unresolved incoming values: AvailableToReserve, RemainingQtyToReserve
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CalcQtyOnOutboundBins

IF condition: Location."Directed Put-away and Pick"
- Source: Codeunit7312.txt:2221
- Table field references:
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: OutBoundFilter <> ''
- Source: Codeunit7312.txt:2228
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True
    - OutBoundFilter := SetOutBoundFilter(Location) (source line 2227)
      - Upstream Location has no tracked assignment on this path
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False
    - OutBoundFilter := SetOutBoundFilter(Location) (source line 2227)
      - Upstream Location has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Require Pick"
- Source: Codeunit7312.txt:2236
- Table field references:
  - Location -> Table 14 (Location).Require Pick [Field 5727, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True
    - Unresolved incoming values: Location."Require Pick"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False
    - Unresolved incoming values: Location."Require Pick"
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory"
- Source: Codeunit7312.txt:2243
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False -> IF (Location."Require Pick") = True
    - Unresolved incoming values: Location."Bin Mandatory"
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShptLine."Qty. Outstanding (Base)" < QtyOnOutboundBins
- Source: Codeunit7312.txt:2253
- Table field references:
  - WhseShptLine -> Table 7321 (Warehouse Shipment Line).Qty. Outstanding (Base) [Field 20, Decimal]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2252)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - Incoming path 2: IF (Location."Directed Put-away and Pick") = False -> IF (OutBoundFilter <> '') = True -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2252)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - Incoming path 3: IF (Location."Directed Put-away and Pick") = True -> IF (OutBoundFilter <> '') = False -> IF (Location."Require Pick") = True -> IF (Location."Bin Mandatory") = True
    - QtyOnOutboundBins := WhseShptLine."Qty. Picked (Base)" (source line 2252)
      - Upstream WhseShptLine."Qty. Picked (Base)" has no tracked assignment on this path
    - Unresolved incoming values: WhseShptLine."Qty. Outstanding (Base)"
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7312.CheckOutBound

CASE condition: SourceType
- Source: Codeunit7312.txt:2311
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseShipLine.FINDFIRST
- Source: Codeunit7312.txt:2321
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line")
    - Unresolved incoming values: WhseShipLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: WhseActLine.FINDFIRST
- Source: Codeunit7312.txt:2332
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Transfer Line") -> IF (WhseShipLine.FINDFIRST) = False
    - Unresolved incoming values: WhseActLine.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ProdOrderComp.FINDFIRST
- Source: Codeunit7312.txt:2345
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Prod. Order Component")
    - Unresolved incoming values: ProdOrderComp.FINDFIRST
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AsmLine.GET(SourceSubType,SourceNo,SourceLineNo)
- Source: Codeunit7312.txt:2353
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE SourceType IN (DATABASE::"Assembly Line")
    - Unresolved incoming values: SourceSubType, SourceNo, SourceLineNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 7314.CalcReservQtyOnPicksShips

IF condition: ReservEntry.FINDSET
- Source: Codeunit7314.txt:82
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: ReservEntry.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntryBuffer.FIND
- Source: Codeunit7314.txt:85
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True
    - Unresolved incoming values: TempReservEntryBuffer.FIND
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempReservEntryBuffer.FINDSET
- Source: Codeunit7314.txt:92
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry.FINDSET) = True -> IF (TempReservEntryBuffer.FIND) = True
    - Unresolved incoming values: TempReservEntryBuffer.FINDSET
  - Incoming path 2: IF (ReservEntry.FINDSET) = True -> IF (TempReservEntryBuffer.FIND) = False
    - Unresolved incoming values: TempReservEntryBuffer.FINDSET
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 905.CalcEarliestDueDate

IF condition: EarliestStartingDate > 0D
- Source: Codeunit905.txt:616
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: EarliestStartingDate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CalcQtyOnInvtMovement

IF condition: WarehouseActivityLine.FIND('-')
- Source: Codeunit99000845.txt:3865
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.CallCreateReservation

IF condition: QtyThisLineBase = 0
- Source: Codeunit99000845.txt:1720
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyThisLineBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyThisLineBase - ReservQty) > 0
- Source: Codeunit99000845.txt:1722
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyThisLineBase = 0) = True
    - Unresolved incoming values: QtyThisLineBase, ReservQty
  - Incoming path 2: IF (QtyThisLineBase = 0) = False
    - Unresolved incoming values: QtyThisLineBase, ReservQty
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ABS(QtyThisLineBase - ReservQty) > ABS(RemainingQtyToReserveBase)
- Source: Codeunit99000845.txt:1723
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (QtyThisLineBase = 0) = True -> IF (ABS(QtyThisLineBase - ReservQty) > 0) = True
    - Unresolved incoming values: QtyThisLineBase, ReservQty, RemainingQtyToReserveBase
  - Incoming path 2: IF (QtyThisLineBase = 0) = False -> IF (ABS(QtyThisLineBase - ReservQty) > 0) = True
    - Unresolved incoming values: QtyThisLineBase, ReservQty, RemainingQtyToReserveBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.InitFilter

CASE condition: EntryID
- Source: Codeunit99000845.txt:2231
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(CalcReservEntry,Positive,0)
- Source: Codeunit99000845.txt:2242
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (1)
    - Unresolved incoming values: CalcReservEntry, Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: FieldFilterNeeded2(CalcReservEntry,Positive,1)
- Source: Codeunit99000845.txt:2244
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (1) -> IF (FieldFilterNeeded2(CalcReservEntry,Positive,0)) = True
    - Unresolved incoming values: CalcReservEntry, Positive
  - Incoming path 2: CASE EntryID IN (1) -> IF (FieldFilterNeeded2(CalcReservEntry,Positive,0)) = False
    - Unresolved incoming values: CalcReservEntry, Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive AND (EntryID <> 16)
- Source: Codeunit99000845.txt:2259
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (12,16)
    - Unresolved incoming values: Positive, EntryID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2276
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (21)
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: EntryID = 36
- Source: Codeunit99000845.txt:2293
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (31,32,36)
    - Unresolved incoming values: EntryID
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2294
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (31,32,36) -> IF (EntryID = 36) = True
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2299
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (31,32,36) -> IF (EntryID = 36) = False
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2314
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (61,62,63,64)
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2328
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (71,72,73,74)
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2341
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (91)
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2354
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (101)
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2367
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (102)
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2381
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (110)
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2397
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (133)
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2412
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (141,142)
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Positive
- Source: Codeunit99000845.txt:2428
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: CASE EntryID IN (151,152)
    - Unresolved incoming values: Positive
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.UpdateStatistics

IF condition: HandleItemTracking2
- Source: Codeunit99000845.txt:776
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HandleItemTracking2
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: ValueArray[i]
- Source: Codeunit99000845.txt:783
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReservSummEntry.GET(CurrentEntryNo)
- Source: Codeunit99000845.txt:812
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (HandleItemTracking2) = True -> CASE ValueArray[i] IN (1)
    - Unresolved incoming values: CurrentEntryNo
  - Incoming path 2: IF (HandleItemTracking2) = True -> CASE ValueArray[i] IN (12,16)
    - Unresolved incoming values: CurrentEntryNo
  - Incoming path 3: IF (HandleItemTracking2) = True -> CASE ValueArray[i] IN (32,36)
    - Unresolved incoming values: CurrentEntryNo
  - 25 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.AdjustInvalidSettings

IF condition: NOT TimebucketEnabled
- Source: Codeunit99000855.txt:172
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: TimebucketEnabled
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SafetyLeadTimeEnabled
- Source: Codeunit99000855.txt:174
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True
    - Unresolved incoming values: SafetyLeadTimeEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False
    - Unresolved incoming values: SafetyLeadTimeEnabled
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SafetyStockQtyEnabled
- Source: Codeunit99000855.txt:176
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True
    - Unresolved incoming values: SafetyStockQtyEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True
    - Unresolved incoming values: SafetyStockQtyEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False
    - Unresolved incoming values: SafetyStockQtyEnabled
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReorderPointEnabled
- Source: Codeunit99000855.txt:178
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True
    - Unresolved incoming values: ReorderPointEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True
    - Unresolved incoming values: ReorderPointEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True
    - Unresolved incoming values: ReorderPointEnabled
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReorderQuantityEnabled
- Source: Codeunit99000855.txt:180
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True
    - Unresolved incoming values: ReorderQuantityEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True
    - Unresolved incoming values: ReorderQuantityEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True
    - Unresolved incoming values: ReorderQuantityEnabled
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MaximumInventoryEnabled
- Source: Codeunit99000855.txt:182
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True
    - Unresolved incoming values: MaximumInventoryEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True
    - Unresolved incoming values: MaximumInventoryEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True
    - Unresolved incoming values: MaximumInventoryEnabled
  - 29 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MinimumOrderQtyEnabled
- Source: Codeunit99000855.txt:184
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True
    - Unresolved incoming values: MinimumOrderQtyEnabled
  - Incoming path 2: IF (NOT TimebucketEnabled) = False -> IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True
    - Unresolved incoming values: MinimumOrderQtyEnabled
  - Incoming path 3: IF (NOT TimebucketEnabled) = True -> IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True
    - Unresolved incoming values: MinimumOrderQtyEnabled
  - 61 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT MaximumOrderQtyEnabled
- Source: Codeunit99000855.txt:186
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True -> IF (NOT MinimumOrderQtyEnabled) = True
    - Unresolved incoming values: MaximumOrderQtyEnabled
  - Incoming path 2: IF (NOT SafetyLeadTimeEnabled) = True -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True -> IF (NOT MinimumOrderQtyEnabled) = True
    - Unresolved incoming values: MaximumOrderQtyEnabled
  - Incoming path 3: IF (NOT SafetyLeadTimeEnabled) = False -> IF (NOT SafetyStockQtyEnabled) = True -> IF (NOT ReorderPointEnabled) = True -> IF (NOT ReorderQuantityEnabled) = True -> IF (NOT MaximumInventoryEnabled) = True -> IF (NOT MinimumOrderQtyEnabled) = True
    - Unresolved incoming values: MaximumOrderQtyEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OrderMultipleEnabled
- Source: Codeunit99000855.txt:188
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: OrderMultipleEnabled
  - Incoming path 2: CASE 
    - Unresolved incoming values: OrderMultipleEnabled
  - Incoming path 3: CASE 
    - Unresolved incoming values: OrderMultipleEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ReschedulingPeriodEnabled
- Source: Codeunit99000855.txt:190
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE 
    - Unresolved incoming values: ReschedulingPeriodEnabled
  - Incoming path 2: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE 
    - Unresolved incoming values: ReschedulingPeriodEnabled
  - Incoming path 3: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE 
    - Unresolved incoming values: ReschedulingPeriodEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT LotAccumulationPeriodEnabled
- Source: Codeunit99000855.txt:192
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: LotAccumulationPeriodEnabled
  - Incoming path 2: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: LotAccumulationPeriodEnabled
  - Incoming path 3: CASE  -> IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: LotAccumulationPeriodEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DampenerPeriodEnabled
- Source: Codeunit99000855.txt:194
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerPeriodEnabled
  - Incoming path 2: IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerPeriodEnabled
  - Incoming path 3: IF (NOT OrderMultipleEnabled) = True -> CASE  -> IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerPeriodEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT DampenerQuantityEnabled
- Source: Codeunit99000855.txt:196
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerQuantityEnabled
  - Incoming path 2: IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerQuantityEnabled
  - Incoming path 3: IF (NOT ReschedulingPeriodEnabled) = True -> CASE  -> IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE 
    - Unresolved incoming values: DampenerQuantityEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT OverflowLevelEnabled
- Source: Codeunit99000855.txt:198
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE  -> IF (NOT DampenerQuantityEnabled) = True -> CASE 
    - Unresolved incoming values: OverflowLevelEnabled
  - Incoming path 2: IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE  -> IF (NOT DampenerQuantityEnabled) = True -> CASE 
    - Unresolved incoming values: OverflowLevelEnabled
  - Incoming path 3: IF (NOT LotAccumulationPeriodEnabled) = True -> CASE  -> IF (NOT DampenerPeriodEnabled) = True -> CASE  -> IF (NOT DampenerQuantityEnabled) = True -> CASE 
    - Unresolved incoming values: OverflowLevelEnabled
  - 125 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.GetItem

IF condition: Item."No." <> ItemNo
- Source: Codeunit99000855.txt:84
- Table field references:
  - Item -> Table 27 (Item).No. [Field 1, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."No.", ItemNo
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000855.GetMfgSetUp

IF condition: NOT HasGotMfgSetUp
- Source: Codeunit99000855.txt:90
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: HasGotMfgSetUp
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 498.GetSerialLotNo

IF condition: Item."Item Tracking Code" = ''
- Source: Page498.txt:1845
- Table field references:
  - Item -> Table 27 (Item).Item Tracking Code [Field 6500, Code10]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: Item."Item Tracking Code"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TempTrackingSpecification.FIND('-')
- Source: Page498.txt:1851
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Item Tracking Code" = '') = True
  - Incoming path 2: IF (Item."Item Tracking Code" = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT CONFIRM(STRSUBSTNO(Text006))
- Source: Page498.txt:1852
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Item Tracking Code" = '') = True -> IF (TempTrackingSpecification.FIND('-')) = True
    - Unresolved incoming values: Text006
  - Incoming path 2: IF (Item."Item Tracking Code" = '') = False -> IF (TempTrackingSpecification.FIND('-')) = True
    - Unresolved incoming values: Text006
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PAGE.RUNMODAL(PAGE::"Item Tracking List",TempReservEntry) = ACTION::LookupOK
- Source: Page498.txt:1860
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (Item."Item Tracking Code" = '') = True -> IF (TempTrackingSpecification.FIND('-')) = True -> IF (NOT CONFIRM(STRSUBSTNO(Text006))) = True
    - Unresolved incoming values: PAGE, TempReservEntry, ACTION
  - Incoming path 2: IF (Item."Item Tracking Code" = '') = False -> IF (TempTrackingSpecification.FIND('-')) = True -> IF (NOT CONFIRM(STRSUBSTNO(Text006))) = True
    - Unresolved incoming values: PAGE, TempReservEntry, ACTION
  - Incoming path 3: IF (Item."Item Tracking Code" = '') = True -> IF (TempTrackingSpecification.FIND('-')) = True -> IF (NOT CONFIRM(STRSUBSTNO(Text006))) = False
    - Unresolved incoming values: PAGE, TempReservEntry, ACTION
  - 1 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 498.ReservedThisLine

IF condition: ReservEntry2.FIND('-')
- Source: Page498.txt:1815
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (ReservEntry3."Source Type" = ReservEntry."Source Type") AND              (ReservEntry3."Source Subtype" = ReservEntry."Source Subtype") AND              (ReservEntry3."Source ID" = ReservEntry."Source ID") AND              (ReservEntry3."…
- Source: Page498.txt:1818
- Table field references:
  - ReservEntry3 -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
  - ReservEntry3 -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
  - ReservEntry -> Table 337 (Reservation Entry).Source Subtype [Field 11, Option]
  - ReservEntry3 -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - ReservEntry -> Table 337 (Reservation Entry).Source ID [Field 12, Code20]
  - ReservEntry3 -> Table 337 (Reservation Entry).Source Batch Name [Field 13, Code10]
  - ReservEntry -> Table 337 (Reservation Entry).Source Batch Name [Field 13, Code10]
  - 8 additional field references omitted.
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ReservEntry2.FIND('-')) = True
    - Unresolved incoming values: ReservEntry3."Source Type", ReservEntry."Source Type", ReservEntry3."Source Subtype", ReservEntry."Source Subtype", ReservEntry3."Source ID", ReservEntry."Source ID", ReservEntry3."Source Batch Name", ReservEntry."Source Batch Name" (+9 more)
  - Incoming path 2: IF (ReservEntry2.FIND('-')) = False
    - Unresolved incoming values: ReservEntry3."Source Type", ReservEntry."Source Type", ReservEntry3."Source Subtype", ReservEntry."Source Subtype", ReservEntry3."Source ID", ReservEntry."Source ID", ReservEntry3."Source Batch Name", ReservEntry."Source Batch Name" (+9 more)
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Page 498.UpdateReservMgt

CASE condition: ReservEntry."Source Type"
- Source: Page498.txt:913
- Table field references:
  - ReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 900.ValidateDueDate

IF condition: (xRec."Due Date" <> "Due Date") AND (Quantity <> 0)
- Source: Table900.txt:994
- Table field references:
  - xRec.Due Date: unresolved (record_variable_not_found)
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: xRec."Due Date", Quantity
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CallValidateOnOtherDates
- Source: Table900.txt:996
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF ((xRec."Due Date" <> "Due Date") AND (Quantity <> 0)) = True
    - Unresolved incoming values: CallValidateOnOtherDates
  - Incoming path 2: IF ((xRec."Due Date" <> "Due Date") AND (Quantity <> 0)) = False
    - Unresolved incoming values: CallValidateOnOtherDates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 900.ValidateEndDate

IF condition: CallValidateOnOtherDates
- Source: Table900.txt:1005
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CallValidateOnOtherDates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 900.ValidateStartDate

IF condition: CallValidateOnOtherDates
- Source: Table900.txt:1017
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CallValidateOnOtherDates
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 901.FindBin

IF condition: ("Location Code" <> '') AND ("No." <> '')
- Source: Table901.txt:1270
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NewBinCode <> ''
- Source: Table901.txt:1273
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (("Location Code" <> '') AND ("No." <> '')) = True
    - NewBinCode := Location."To-Assembly Bin Code" (source line 1272)
      - Upstream Location."To-Assembly Bin Code" has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Location."Bin Mandatory" AND NOT Location."Directed Put-away and Pick"
- Source: Table901.txt:1276
- Table field references:
  - Location -> Table 14 (Location).Bin Mandatory [Field 5732, Boolean]
  - Location -> Table 14 (Location).Directed Put-away and Pick [Field 5733, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (("Location Code" <> '') AND ("No." <> '')) = True -> IF (NewBinCode <> '') = True
    - Unresolved incoming values: Location."Bin Mandatory", Location."Directed Put-away and Pick"
  - Incoming path 2: IF (("Location Code" <> '') AND ("No." <> '')) = True -> IF (NewBinCode <> '') = False
    - Unresolved incoming values: Location."Bin Mandatory", Location."Directed Put-away and Pick"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 296 — Reminder Line | DELETE | 1 | 0 |
| Table 303 — Finance Charge Memo Line | DELETE | 1 | 0 |
| Table 336 — Tracking Specification | DELETE | 2 | 0 |
| Table 337 — Reservation Entry | DELETE | 7 | 0 |
| Table 37 — Sales Line | DELETE | 1 | 0 |
| Table 39 — Purchase Line | DELETE | 1 | 0 |
| Table 390 — Availability at Date | DELETE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | DELETE | 7 | 0 |
| Table 5902 — Service Line | DELETE | 1 | 0 |
| Table 900 — Assembly Header | DELETE | 1 | 0 |
| Table 901 — Assembly Line | DELETE | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETE | 3 | 0 |
| Table 280 — Extended Text Line | DELETEALL | 1 | 0 |
| Table 290 — VAT Amount Line | DELETEALL | 1 | 0 |
| Table 336 — Tracking Specification | DELETEALL | 2 | 0 |
| Table 338 — Entry Summary | DELETEALL | 1 | 0 |
| Table 37 — Sales Line | DELETEALL | 1 | 0 |
| Table 390 — Availability at Date | DELETEALL | 1 | 0 |
| Table 44 — Sales Comment Line | DELETEALL | 1 | 0 |
| Table 5767 — Warehouse Activity Line | DELETEALL | 1 | 0 |
| Table 5770 — Warehouse Comment Line | DELETEALL | 1 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | DELETEALL | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | DELETEALL | 1 | 0 |
| Table 901 — Assembly Line | DELETEALL | 1 | 0 |
| Table 99000849 — Action Message Entry | DELETEALL | 4 | 0 |
| Table 280 — Extended Text Line | INSERT | 1 | 0 |
| Table 290 — VAT Amount Line | INSERT | 1 | 0 |
| Table 296 — Reminder Line | INSERT | 1 | 0 |
| Table 303 — Finance Charge Memo Line | INSERT | 1 | 0 |
| Table 336 — Tracking Specification | INSERT | 1 | 0 |
| Table 337 — Reservation Entry | INSERT | 7 | 0 |
| Table 338 — Entry Summary | INSERT | 2 | 0 |
| Table 37 — Sales Line | INSERT | 2 | 0 |
| Table 39 — Purchase Line | INSERT | 1 | 0 |
| Table 390 — Availability at Date | INSERT | 2 | 0 |
| Table 5766 — Warehouse Activity Header | INSERT | 1 | 0 |
| Table 5767 — Warehouse Activity Line | INSERT | 4 | 0 |
| Table 5770 — Warehouse Comment Line | INSERT | 1 | 1 |
| Table 5902 — Service Line | INSERT | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | INSERT | 2 | 0 |
| Table 900 — Assembly Header | INSERT | 3 | 0 |
| Table 901 — Assembly Line | INSERT | 8 | 0 |
| Table 906 — Assembly Comment Line | INSERT | 1 | 0 |
| Table 99000849 — Action Message Entry | INSERT | 2 | 0 |
| Table 290 — VAT Amount Line | MODIFY | 4 | 0 |
| Table 337 — Reservation Entry | MODIFY | 19 | 0 |
| Table 338 — Entry Summary | MODIFY | 1 | 0 |
| Table 37 — Sales Line | MODIFY | 5 | 0 |
| Table 390 — Availability at Date | MODIFY | 1 | 0 |
| Table 5767 — Warehouse Activity Line | MODIFY | 2 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | MODIFY | 1 | 0 |
| Table 6550 — Whse. Item Tracking Line | MODIFY | 2 | 0 |
| Table 7320 — Warehouse Shipment Header | MODIFY | 1 | 1 |
| Table 900 — Assembly Header | MODIFY | 5 | 0 |
| Table 901 — Assembly Line | MODIFY | 5 | 0 |
| Table 99000849 — Action Message Entry | MODIFY | 2 | 0 |
| Table 1003 — Job Planning Line | READ | 29 | 0 |
| Table 111 — Sales Shipment Line | READ | 2 | 0 |
| Table 14 — Location | READ | 15 | 0 |
| Table 15 — G/L Account | READ | 10 | 0 |
| Table 156 — Resource | READ | 8 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 2 | 0 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 3 | 0 |
| Table 246 — Requisition Line | READ | 24 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 52 | 0 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 30 — Item Translation | READ | 2 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 6 | 0 |
| Table 313 — Inventory Setup | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 69 | 0 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 336 — Tracking Specification | READ | 32 | 1 |
| Table 337 — Reservation Entry | READ | 350 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 21 | 1 |
| Table 37 — Sales Line | READ | 92 | 0 |
| Table 38 — Purchase Header | READ | 3 | 0 |
| Table 39 — Purchase Line | READ | 33 | 0 |
| Table 390 — Availability at Date | READ | 23 | 0 |
| Table 4 — Currency | READ | 6 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 44 — Sales Comment Line | READ | 7 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5401 — Item Variant | READ | 2 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 17 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 22 | 0 |
| Table 5407 — Prod. Order Component | READ | 30 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 4 | 0 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 32 | 0 |
| Table 5765 — Warehouse Request | READ | 3 | 0 |
| Table 5766 — Warehouse Activity Header | READ | 1 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 147 | 0 |
| Table 5769 — Warehouse Setup | READ | 2 | 0 |
| Table 5770 — Warehouse Comment Line | READ | 9 | 1 |
| Table 5790 — Shipping Agent Services | READ | 2 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 31 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | READ | 3 | 0 |
| Table 5900 — Service Header | READ | 3 | 0 |
| Table 5902 — Service Line | READ | 33 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | READ | 14 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7300 — Zone | READ | 1 | 0 |
| Table 7302 — Bin Content | READ | 26 | 0 |
| Table 7303 — Bin Type | READ | 2 | 0 |
| Table 7311 — Warehouse Journal Line | READ | 7 | 0 |
| Table 7312 — Warehouse Entry | READ | 26 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 4 | 1 |
| Table 7320 — Warehouse Shipment Header | READ | 2 | 1 |
| Table 7321 — Warehouse Shipment Line | READ | 14 | 0 |
| Table 7334 — Whse. Internal Pick Line | READ | 1 | 0 |
| Table 7354 — Bin | READ | 3 | 0 |
| Table 79 — Company Information | READ | 4 | 0 |
| Table 83 — Item Journal Line | READ | 12 | 0 |
| Table 90 — BOM Component | READ | 22 | 0 |
| Table 900 — Assembly Header | READ | 34 | 0 |
| Table 901 — Assembly Line | READ | 83 | 0 |
| Table 904 — Assemble-to-Order Link | READ | 1 | 0 |
| Table 905 — Assembly Setup | READ | 10 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 911 — Posted Assembly Line | READ | 4 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 0 |
| Table 98 — General Ledger Setup | READ | 4 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 2 | 0 |
| Table 99000829 — Planning Component | READ | 16 | 0 |
| Table 99000849 — Action Message Entry | READ | 20 | 0 |
| Table 1003 — Job Planning Line | REF | 27 | 0 |
| Table 113 — Sales Invoice Line | REF | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 156 — Resource | REF | 3 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 6 | 0 |
| Table 246 — Requisition Line | REF | 31 | 0 |
| Table 27 — Item | REF | 4 | 0 |
| Table 32 — Item Ledger Entry | REF | 31 | 1 |
| Table 37 — Sales Line | REF | 54 | 0 |
| Table 39 — Purchase Line | REF | 38 | 1 |
| Table 5406 — Prod. Order Line | REF | 35 | 0 |
| Table 5407 — Prod. Order Component | REF | 39 | 0 |
| Table 5714 — Responsibility Center | REF | 3 | 0 |
| Table 5741 — Transfer Line | REF | 30 | 0 |
| Table 5902 — Service Line | REF | 30 | 0 |
| Table 7321 — Warehouse Shipment Line | REF | 1 | 0 |
| Table 7326 — Whse. Worksheet Line | REF | 1 | 0 |
| Table 83 — Item Journal Line | REF | 21 | 1 |
| Table 900 — Assembly Header | REF | 33 | 0 |
| Table 901 — Assembly Line | REF | 38 | 0 |
| Table 99000829 — Planning Component | REF | 28 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 16 | 0 |
| Table 15 — G/L Account | RELATION | 2 | 0 |
| Table 156 — Resource | RELATION | 8 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 2 | 0 |
| Table 200 — Work Type | RELATION | 1 | 0 |
| Table 2000000120 — User | RELATION | 2 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 2 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 3 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 36 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 308 — No. Series | RELATION | 2 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 32 — Item Ledger Entry | RELATION | 1 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 337 — Reservation Entry | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 7 | 0 |
| Table 349 — Dimension Value | RELATION | 7 | 0 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 3 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 3 | 0 |
| Table 5401 — Item Variant | RELATION | 5 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 4 | 0 |
| Table 560 — VAT Clause | RELATION | 1 | 0 |
| Table 5600 — Fixed Asset | RELATION | 1 | 0 |
| Table 5606 — FA Posting Group | RELATION | 1 | 0 |
| Table 5611 — Depreciation Book | RELATION | 2 | 0 |
| Table 5714 — Responsibility Center | RELATION | 1 | 0 |
| Table 5721 — Purchasing | RELATION | 1 | 0 |
| Table 5722 — Item Category | RELATION | 1 | 0 |
| Table 5723 — Product Group | RELATION | 2 | 0 |
| Table 5790 — Shipping Agent Services | RELATION | 1 | 0 |
| Table 5800 — Item Charge | RELATION | 1 | 0 |
| Table 6 — Customer Price Group | RELATION | 1 | 0 |
| Table 6635 — Return Reason | RELATION | 1 | 0 |
| Table 7 — Standard Text | RELATION | 1 | 0 |
| Table 7302 — Bin Content | RELATION | 3 | 0 |
| Table 7354 — Bin | RELATION | 3 | 0 |
| Table 900 — Assembly Header | RELATION | 2 | 0 |
| Table 91 — User Setup | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 3 | 0 |
| Table 27 — Item | SOURCE | 1 | 0 |
| Table 338 — Entry Summary | SOURCE | 1 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 0 |
| Table 900 — Assembly Header | SOURCE | 1 | 0 |
| Table 337 — Reservation Entry | VALIDATE | 17 | 0 |
| Table 37 — Sales Line | VALIDATE | 16 | 0 |
| Table 5766 — Warehouse Activity Header | VALIDATE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | VALIDATE | 3 | 0 |
| Table 900 — Assembly Header | VALIDATE | 13 | 0 |
| Table 901 — Assembly Line | VALIDATE | 19 | 0 |
| Table 1003 — Job Planning Line | VAR | 13 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 24 | 0 |
| Table 15 — G/L Account | VAR | 5 | 0 |
| Table 156 — Resource | VAR | 7 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 2 | 0 |
| Table 210 — Job Journal Line | VAR | 5 | 0 |
| Table 242 — Source Code Setup | VAR | 3 | 0 |
| Table 246 — Requisition Line | VAR | 17 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 67 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 30 — Item Translation | VAR | 2 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 6 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 24 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 22 | 0 |
| Table 337 — Reservation Entry | VAR | 150 | 0 |
| Table 338 — Entry Summary | VAR | 18 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 21 | 0 |
| Table 37 — Sales Line | VAR | 93 | 0 |
| Table 38 — Purchase Header | VAR | 2 | 0 |
| Table 39 — Purchase Line | VAR | 15 | 0 |
| Table 390 — Availability at Date | VAR | 18 | 0 |
| Table 4 — Currency | VAR | 7 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 2 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5401 — Item Variant | VAR | 2 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 5 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 10 | 0 |
| Table 5407 — Prod. Order Component | VAR | 14 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 13 | 0 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 2 | 0 |
| Table 5741 — Transfer Line | VAR | 13 | 0 |
| Table 5765 — Warehouse Request | VAR | 1 | 0 |
| Table 5766 — Warehouse Activity Header | VAR | 2 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 36 | 0 |
| Table 5769 — Warehouse Setup | VAR | 2 | 0 |
| Table 5770 — Warehouse Comment Line | VAR | 2 | 1 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5896 — Inventory Adjmt. Entry (Order) | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 18 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | VAR | 11 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6661 — Return Receipt Line | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7300 — Zone | VAR | 1 | 0 |
| Table 7302 — Bin Content | VAR | 19 | 0 |
| Table 7303 — Bin Type | VAR | 3 | 0 |
| Table 7311 — Warehouse Journal Line | VAR | 1 | 0 |
| Table 7312 — Warehouse Entry | VAR | 9 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |
| Table 7319 — Posted Whse. Receipt Line | VAR | 1 | 0 |
| Table 7320 — Warehouse Shipment Header | VAR | 1 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 15 | 0 |
| Table 7326 — Whse. Worksheet Line | VAR | 6 | 0 |
| Table 7334 — Whse. Internal Pick Line | VAR | 2 | 0 |
| Table 7354 — Bin | VAR | 3 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 7 | 0 |
| Table 83 — Item Journal Line | VAR | 12 | 0 |
| Table 90 — BOM Component | VAR | 12 | 0 |
| Table 900 — Assembly Header | VAR | 73 | 0 |
| Table 901 — Assembly Line | VAR | 64 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 10 | 0 |
| Table 905 — Assembly Setup | VAR | 5 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 910 — Posted Assembly Header | VAR | 2 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 1 | 0 |
| Table 98 — General Ledger Setup | VAR | 2 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 2 | 0 |
| Table 99000829 — Planning Component | VAR | 9 | 0 |
| Table 99000849 — Action Message Entry | VAR | 4 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 99000880 — Order Promising Line | VAR | 1 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 336 — Tracking Specification | WRITE | 5 | 0 |
| Table 337 — Reservation Entry | WRITE | 33 | 0 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 37 — Sales Line | WRITE | 9 | 0 |
| Table 39 — Purchase Line | WRITE | 2 | 0 |
| Table 390 — Availability at Date | WRITE | 5 | 0 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
| Table 5766 — Warehouse Activity Header | WRITE | 1 | 0 |
| Table 5767 — Warehouse Activity Line | WRITE | 14 | 1 |
| Table 5770 — Warehouse Comment Line | WRITE | 2 | 1 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 3 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 6550 — Whse. Item Tracking Line | WRITE | 5 | 0 |
| Table 7320 — Warehouse Shipment Header | WRITE | 1 | 1 |
| Table 900 — Assembly Header | WRITE | 9 | 0 |
| Table 901 — Assembly Line | WRITE | 15 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 11 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 311.Calculate | MODIFIED_STANDARD | Codeunit 5790.SetRecalculateShipmentDates | STANDARD_UNCHANGED |
| Codeunit 311.SalesLineCheck | MODIFIED_STANDARD | Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED |
| Codeunit 311.SalesLineCheck | MODIFIED_STANDARD | Table 904.SalesLineCheckAvailShowWarning | STANDARD_UNCHANGED |
| Codeunit 311.SalesLineShowWarning | MODIFIED_STANDARD | Codeunit 5790.AdjustedEndingDate | STANDARD_UNCHANGED |
| Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED | Codeunit 311.FetchCalculation | MODIFIED_STANDARD |
| Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED | Page 342.SetValues | STANDARD_UNCHANGED |
| Codeunit 311.ShowAsmWarningYesNo | MODIFIED_STANDARD | Codeunit 905.ShowAvailability | STANDARD_UNCHANGED |
| Codeunit 63.ExplodeBOMCompLines | CHANGED | Codeunit 378.InsertSalesExtText | STANDARD_UNCHANGED |
| Codeunit 63.ExplodeBOMCompLines | CHANGED | Codeunit 378.SalesCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 63.ExplodeBOMCompLines | CHANGED | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Codeunit 63.ExplodeBOMCompLines | CHANGED | Table 37.AutoReserve | MODIFIED_STANDARD |
| Codeunit 905.ShowAvailability | STANDARD_UNCHANGED | Codeunit 311.AsmOrderCalculate | MODIFIED_STANDARD |
| Codeunit 99000845.AutoReserveItemLedgEntry | STANDARD_UNCHANGED | Codeunit 7312.CheckOutBound | MODIFIED_STANDARD |
| Codeunit 99000845.AutoReserveOneLine | STANDARD_UNCHANGED | Table 337.Lock | MODIFIED_STANDARD |
| Codeunit 99000845.CalcReservedQtyOnPick | STANDARD_UNCHANGED | Codeunit 7312.CalcQtyOnOutboundBins | MODIFIED_STANDARD |
| Page 498.SetSalesLine | STANDARD_UNCHANGED | Codeunit 99000832.Caption | MODIFIED_STANDARD |
| Table 37.AsmToOrderExists | MODIFIED_STANDARD | Table 904.AsmExistsForSalesLine | STANDARD_UNCHANGED |
| Table 37.AutoReserve | MODIFIED_STANDARD | Codeunit 99000845.AutoReserve | STANDARD_UNCHANGED |
| Table 37.AutoReserve | MODIFIED_STANDARD | Codeunit 99000845.SetSalesLine | STANDARD_UNCHANGED |
| Table 37.ShowReservation | MODIFIED_STANDARD | Page 498.SetSalesLine | STANDARD_UNCHANGED |
| Table 901.UpdateAvailWarning | STANDARD_UNCHANGED | Codeunit 311.AsmOrderLineShowWarning | MODIFIED_STANDARD |
| Table 904.SalesLineCheckAvailShowWarning | STANDARD_UNCHANGED | Table 37.AsmToOrderExists | MODIFIED_STANDARD |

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

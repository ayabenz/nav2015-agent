# NAV Business Process: Codeunit 63

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 63`
- Maximum call depth: `2`
- Procedures discovered: `17`
- CALL edges: `20`
- Procedures with condition analysis: `17`
- Table metadata loaded: `92`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 17 |
| Call edges | 20 |
| Tables referenced | 120 |
| Unresolved call targets | 0 |
| Table usage READ | 965 |
| Table usage REF | 173 |
| Table usage RELATION | 99 |
| Table usage SOURCE | 1 |
| Table usage VAR | 571 |
| Table usage WRITE | 72 |
| Source effect commit | 2 |
| Source effect error | 3 |
| Source effect exit | 19 |
| Source effect record_calculation | 1 |
| Source effect record_filter | 33 |
| Source effect record_lookup | 6 |
| Source effect record_validation | 13 |
| Source effect record_write | 9 |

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
| Table 27 | READ | 1 |
| Table 30 | READ | 1 |
| Table 37 | READ | 3 |
| Table 90 | READ | 3 |
| Table 37 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763735-2763736` — `WITH SalesLine DO BEGIN
        ToSalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763737` — `ToSalesLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763738` — `ToSalesLine.SETRANGE("Document No.","Document No.");`
- **error** — IF (ToSalesLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763743` — `ERROR(Text003);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763747` — `FromBOMComp.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763748` — `FromBOMComp.SETRANGE("Parent Item No.","No.");`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763749` — `FromBOMComp.FINDSET;`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763764` — `FromBOMComp.TESTFIELD("No.");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763765` — `ToSalesLine.VALIDATE("No.",FromBOMComp."No.");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (SalesHeader."Location Code" <> "Location Code") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763767` — `ToSalesLine.VALIDATE("Location Code","Location Code");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (FromBOMComp."Variant Code" <> '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763769` — `ToSalesLine.VALIDATE("Variant Code",FromBOMComp."Variant Code");`
- **record_lookup** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (ToSalesLine.Type = ToSalesLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763772` — `Item.GET(FromBOMComp."No.");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (ToSalesLine.Type = ToSalesLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763773` — `ToSalesLine.VALIDATE("Unit of Measure Code",FromBOMComp."Unit of Measure Code");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (ToSalesLine.Type = ToSalesLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763775` — `ToSalesLine.VALIDATE(Owner, Owner);`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (ToSalesLine.Type = ToSalesLine.Type::Item) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763776-2763781` — `ToSalesLine.VALIDATE(Quantity,
                ROUND(
                  "Quantity (Base)" * FromBOMComp."Quantity per" *
                  UOMMgt.GetQtyPerUnitOfMeasure(Item,ToSalesLine."Unit of Measure Code") /
                  ToSalesLine."Qty. per Unit of Measure",
                  0.00001));`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (ToSalesLine.Type = ToSalesLine.Type::Item) ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763783` — `ToSalesLine.VALIDATE(Quantity,"Quantity (Base)" * FromBOMComp."Quantity per");`
- **record_validation** — IF (ToSalesLine.Type <> ToSalesLine.Type::" ") THEN → IF (SalesHeader."Shipment Date" <> "Shipment Date") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763786` — `ToSalesLine.VALIDATE("Shipment Date","Shipment Date");`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763795` — `ToSalesLine.INSERT;`
- **record_write** — IF (Selection = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2763804` — `ToSalesLine.MODIFY;`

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
  - Evidence: `AllObjects.txt:2788023` — `ERROR(Text000);`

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
| Table 37 | READ | 3 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794826` — `ToSalesLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794827` — `ToSalesLine.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794828` — `ToSalesLine.SETRANGE("Document No.",SalesLine."Document No.");`
- **error** — IF (ToSalesLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794835` — `ERROR(Text000);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794841` — `TmpExtTextLine.RESET;`
- **record_write** — IF (TmpExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794851` — `ToSalesLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794855` — `TmpExtTextLine.DELETEALL;`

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
  - Evidence: `AllObjects.txt:2794656` — `SalesLine.TESTFIELD("Document No.");`
- **record_lookup** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794657` — `SalesHeader.GET(SalesLine."Document Type",SalesLine."Document No.");`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794658` — `ExtTextHeader.SETRANGE("Table Name",SalesLine.Type);`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794659` — `ExtTextHeader.SETRANGE("No.",SalesLine."No.");`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794662` — `ExtTextHeader.SETRANGE("Sales Quote",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794664` — `ExtTextHeader.SETRANGE("Sales Blanket Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794666` — `ExtTextHeader.SETRANGE("Sales Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794668` — `ExtTextHeader.SETRANGE("Sales Invoice",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794670` — `ExtTextHeader.SETRANGE("Sales Return Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (SalesLine."Document Type") = SalesLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794672` — `ExtTextHeader.SETRANGE("Sales Credit Memo",TRUE);`
- **exit** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794674` — `EXIT(ReadLines(ExtTextHeader,SalesHeader."Document Date",SalesHeader."Language Code"));`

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

### Table 37.AutoReserve

- Depth: 1
- Call path: Codeunit 63.ExplodeBOMCompLines → Table 37.AutoReserve
- Object origin: MODIFIED_STANDARD
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 1

**Source-level effects by branch**

- **commit** — IF (QtyToReserveBase <> 0) THEN → IF (NOT FullAutoReservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:18045` — `COMMIT;`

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
  - Evidence: `AllObjects.txt:2787677` — `EXIT(FALSE);`
- **exit** — IF (SalesLine.IsServiceItem) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787679` — `EXIT(FALSE);`
- **exit** — IF (SalesLine.FullQtyIsForAsmToOrder) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787681` — `EXIT(FALSE);`
- **exit** — IF (NOT ShowWarningForThisItem(SalesLine."No.")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787683` — `EXIT(FALSE);`
- **record_lookup** — IF (OldSalesLine.FIND) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787688` — `CompanyInfo.GET;`
- **record_calculation** — IF (OldSalesLine.FIND) THEN → IF ((OldSalesLine."Document Type" = OldSalesLine."Document Type"::Order) AND
           (OldSalesLine."No." = SalesLine."No.") AND
           (OldSalesLine."Variant Code" = SalesLine."Variant Code") AND
           (OldSalesLine."Location Code" = SalesLine."Location Code") AND
           (OldSalesLine."Bin Code" = SalesLine."Bin Code") AND
           NOT OldSalesLine."Drop Shipment" AND
           (OldSalesLine."Shipment Date" <= LookAheadDate)) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787702` — `OldSalesLine.CALCFIELDS("Reserved Qty. (Base)");`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2787711-2787721` — `EXIT(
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
  - Evidence: `AllObjects.txt:2788042` — `EXIT(FALSE);`
- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2788051` — `COMMIT;`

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
| Table 37 | READ | 5 |
| Table 37 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794970` — `SalesLine2.SETRANGE("Document Type",SalesLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794971` — `SalesLine2.SETRANGE("Document No.",SalesLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794972` — `SalesLine2.SETRANGE("Attached to Line No.",SalesLine."Line No.");`
- **record_write** — IF (SalesLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794975-2794976` — `REPEAT
          SalesLine2.DELETE(TRUE);`
- **exit** — IF (SalesLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794978` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:2795037-2795038` — `ExtTextHeader.SETCURRENTKEY(
        "Table Name","No.","Language Code","All Language Codes","Starting Date","Ending Date");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795039` — `ExtTextHeader.SETRANGE("Starting Date",0D,DocDate);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795040` — `ExtTextHeader.SETFILTER("Ending Date",'%1..|%2',DocDate,0D);`
- **record_filter** — IF (LanguageCode = '') THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795042` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795044` — `EXIT;`
- **record_filter** — IF (LanguageCode = '') ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795046` — `ExtTextHeader.SETRANGE("Language Code",LanguageCode);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795048` — `ExtTextHeader.SETRANGE("All Language Codes",TRUE);`
- **record_filter** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795049` — `ExtTextHeader.SETRANGE("Language Code",'');`
- **exit** — IF (LanguageCode = '') ELSE → IF (NOT ExtTextHeader.FIND('+')) THEN → IF (NOT ExtTextHeader.FIND('+')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795051` — `EXIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795055` — `ExtTextLine.SETRANGE("Table Name",ExtTextHeader."Table Name");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795056` — `ExtTextLine.SETRANGE("No.",ExtTextHeader."No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795057` — `ExtTextLine.SETRANGE("Language Code",ExtTextHeader."Language Code");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795058` — `ExtTextLine.SETRANGE("Text No.",ExtTextHeader."Text No.");`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795060` — `TmpExtTextLine.DELETEALL;`
- **record_write** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795063` — `TmpExtTextLine.INSERT;`
- **exit** — IF (ExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795065` — `EXIT(TRUE);`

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
  - Evidence: `AllObjects.txt:3011382` — `CalcReservEntry.TESTFIELD("Source Type");`
- **exit** — IF (StopReservation) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3011404` — `EXIT;`
- **exit** — IF (RemainingQtyToReserveBase = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:3011422` — `EXIT;`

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
  - Evidence: `AllObjects.txt:3010303` — `TempTrackingSpecification.DELETEALL;`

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
  - Evidence: `AllObjects.txt:97801` — `EXIT(FALSE);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97803` — `SalesSetup.GET;`
- **exit** — IF (NOT SalesSetup."Stockout Warning") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97805` — `EXIT(FALSE);`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97812` — `TempAsmHeader.INSERT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97814` — `AsmLine.SETRANGE("Document Type",AsmHeader."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97815` — `AsmLine.SETRANGE("Document No.",AsmHeader."No.");`
- **exit** — IF (SalesLine.AsmToOrderExists(AsmHeader) AND NOT AsmLine.ISEMPTY) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97817` — `EXIT(TransAvailAsmLinesToAsmLines(AsmHeader,TempAsmHeader,TempAsmLine,FALSE));`
- **exit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:97818` — `EXIT(TransAvailBOMCompToAsmLines(TempAsmHeader,TempAsmLine));`

---

## 4. Condition-to-data lineage

### Codeunit 63.ExplodeBOMCompLines

IF condition: ToSalesLine.FIND('>')
- Source: AllObjects.txt:2763740
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: AllObjects.txt:2763742
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True
    - LineSpacing := (ToSalesLine."Line No." - "Line No.") DIV (1 + NoOfBOMComp) (source line 2763741)
      - Upstream ToSalesLine."Line No." has no tracked assignment on this path
      - Upstream NoOfBOMComp has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromBOMComp.Type
- Source: AllObjects.txt:2763755
- Table field references:
  - FromBOMComp -> Table 90 (BOM Component).Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToSalesLine.Type <> ToSalesLine.Type::" "
- Source: AllObjects.txt:2763763
- Table field references:
  - ToSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type:: - unverified; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::" ")
    - ToSalesLine.Type := ToSalesLine.Type::" " (source line 2763757)
      - Depends on ToSalesLine.Type assigned ToSalesLine.Type::" " at line 2763757
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Item)
    - ToSalesLine.Type := ToSalesLine.Type::Item (source line 2763759)
      - Depends on ToSalesLine.Type assigned ToSalesLine.Type::Item at line 2763759
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Resource)
    - ToSalesLine.Type := ToSalesLine.Type::Resource (source line 2763761)
      - Depends on ToSalesLine.Type assigned ToSalesLine.Type::Resource at line 2763761
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesHeader."Location Code" <> "Location Code"
- Source: AllObjects.txt:2763766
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
- Source: AllObjects.txt:2763768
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
- Source: AllObjects.txt:2763770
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
- Source: AllObjects.txt:2763785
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
- Source: AllObjects.txt:2763788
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
- Source: AllObjects.txt:2763791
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
- Source: AllObjects.txt:2763797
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
- Source: AllObjects.txt:2763800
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
- Source: AllObjects.txt:2763807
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
- Source: AllObjects.txt:2763808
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
- Source: AllObjects.txt:2763814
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
- Source: AllObjects.txt:2787607
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine, Recalculate
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT Rollback
- Source: AllObjects.txt:2787610
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineShowWarning(SalesLine,Recalculate)) = True
    - Rollback := ShowAndHandleAvailabilityPage (source line 2787608)
      - Upstream ShowAndHandleAvailabilityPage has no tracked assignment on this path
  - Incoming path 2: IF (SalesLineShowWarning(SalesLine,Recalculate)) = False
    - Unresolved incoming values: Rollback
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ATOLink.SalesLineCheckAvailShowWarning(SalesLine,TempAsmHeader,TempAsmLine)
- Source: AllObjects.txt:2787611
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLineShowWarning(SalesLine,Recalculate)) = True -> IF (NOT Rollback) = True
    - Unresolved incoming values: SalesLine, TempAsmHeader, TempAsmLine
  - Incoming path 2: IF (SalesLineShowWarning(SalesLine,Recalculate)) = False -> IF (NOT Rollback) = True
    - Unresolved incoming values: SalesLine, TempAsmHeader, TempAsmLine
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.InsertSalesExtText

IF condition: ToSalesLine.FIND('>')
- Source: AllObjects.txt:2794830
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: AllObjects.txt:2794834
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True
    - LineSpacing := (ToSalesLine."Line No." - SalesLine."Line No.") DIV           (1 + TmpExtTextLine.COUNT) (source line 2794831)
      - Upstream ToSalesLine."Line No." has no tracked assignment on this path
      - Upstream SalesLine."Line No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TmpExtTextLine.FIND('-')
- Source: AllObjects.txt:2794842
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = True
  - Incoming path 2: IF (ToSalesLine.FIND('>')) = True -> IF (LineSpacing = 0) = False
  - Incoming path 3: IF (ToSalesLine.FIND('>')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.SalesCheckIfAnyExtText

IF condition: SalesLine."Line No." <> 0
- Source: AllObjects.txt:2794627
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Unconditionally
- Source: AllObjects.txt:2794632
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = True
    - Unresolved incoming values: Unconditionally
  - Incoming path 2: IF (SalesLine."Line No." <> 0) = False
    - Unresolved incoming values: Unconditionally
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine.Type
- Source: AllObjects.txt:2794635
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(SalesLine."No.")
- Source: AllObjects.txt:2794640
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::"G/L Account")
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(SalesLine."No.")
- Source: AllObjects.txt:2794645
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::Item)
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Res.GET(SalesLine."No.")
- Source: AllObjects.txt:2794650
- Table field references:
  - SalesLine -> Table 37 (Sales Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::Resource)
    - Unresolved incoming values: SalesLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AutoText
- Source: AllObjects.txt:2794655
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Line No." <> 0) = True -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 2794633)
  - Incoming path 2: IF (SalesLine."Line No." <> 0) = False -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 2794633)
  - Incoming path 3: IF (SalesLine."Line No." <> 0) = True -> IF (Unconditionally) = False -> CASE SalesLine.Type IN (SalesLine.Type::" ")
    - AutoText := TRUE (source line 2794637)
  - 15 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: SalesLine."Document Type"
- Source: AllObjects.txt:2794660
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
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

### Table 37.AutoReserve

IF condition: QtyToReserveBase <> 0
- Source: AllObjects.txt:18039
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: QtyToReserveBase
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT FullAutoReservation
- Source: AllObjects.txt:18044
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToReserveBase <> 0) = True
    - Unresolved incoming values: FullAutoReservation
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CONFIRM(Text011,TRUE)
- Source: AllObjects.txt:18046
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (QtyToReserveBase <> 0) = True -> IF (NOT FullAutoReservation) = True
    - Unresolved incoming values: Text011
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 311.SalesLineShowWarning

IF condition: SalesLine."Drop Shipment"
- Source: AllObjects.txt:2787676
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Drop Shipment [Field 73, Boolean]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Drop Shipment"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.IsServiceItem
- Source: AllObjects.txt:2787678
- Table field references:
  - SalesLine.IsServiceItem: unresolved (field_not_found)
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Drop Shipment") = True
    - Unresolved incoming values: SalesLine.IsServiceItem
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False
    - Unresolved incoming values: SalesLine.IsServiceItem
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.FullQtyIsForAsmToOrder
- Source: AllObjects.txt:2787680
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
- Source: AllObjects.txt:2787682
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
- Source: AllObjects.txt:2787687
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
- Source: AllObjects.txt:2787693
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
    - LookAheadDate := AvailableToPromise.AdjustedEndingDate(             CALCDATE(CompanyInfo."Check-Avail. Period Calc.",SalesLine."Shipment Date"),             CompanyInfo."Check-Avail. Time Bucket") (source line 2787689)
      - Upstream CompanyInfo."Check-Avail. Period Calc." has no tracked assignment on this path
      - Upstream SalesLine."Shipment Date" has no tracked assignment on this path
    - Unresolved incoming values: OldSalesLine."Document Type", OldSalesLine."No.", SalesLine."No.", OldSalesLine."Variant Code", SalesLine."Variant Code", OldSalesLine."Location Code", SalesLine."Location Code", OldSalesLine."Bin Code" (+3 more)
  - Incoming path 2: IF (SalesLine."Drop Shipment") = False -> IF (SalesLine.IsServiceItem) = True -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True
    - LookAheadDate := AvailableToPromise.AdjustedEndingDate(             CALCDATE(CompanyInfo."Check-Avail. Period Calc.",SalesLine."Shipment Date"),             CompanyInfo."Check-Avail. Time Bucket") (source line 2787689)
      - Upstream CompanyInfo."Check-Avail. Period Calc." has no tracked assignment on this path
      - Upstream SalesLine."Shipment Date" has no tracked assignment on this path
    - Unresolved incoming values: OldSalesLine."Document Type", OldSalesLine."No.", SalesLine."No.", OldSalesLine."Variant Code", SalesLine."Variant Code", OldSalesLine."Location Code", SalesLine."Location Code", OldSalesLine."Bin Code" (+3 more)
  - Incoming path 3: IF (SalesLine."Drop Shipment") = True -> IF (SalesLine.IsServiceItem) = False -> IF (SalesLine.FullQtyIsForAsmToOrder) = True -> IF (NOT ShowWarningForThisItem(SalesLine."No.")) = True -> IF (OldSalesLine.FIND) = True
    - LookAheadDate := AvailableToPromise.AdjustedEndingDate(             CALCDATE(CompanyInfo."Check-Avail. Period Calc.",SalesLine."Shipment Date"),             CompanyInfo."Check-Avail. Time Bucket") (source line 2787689)
      - Upstream CompanyInfo."Check-Avail. Period Calc." has no tracked assignment on this path
      - Upstream SalesLine."Shipment Date" has no tracked assignment on this path
    - Unresolved incoming values: OldSalesLine."Document Type", OldSalesLine."No.", SalesLine."No.", OldSalesLine."Variant Code", SalesLine."Variant Code", OldSalesLine."Location Code", SalesLine."Location Code", OldSalesLine."Bin Code" (+3 more)
  - 13 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine."Document Type" = SalesLine."Document Type"::Order
- Source: AllObjects.txt:2787709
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
- Source: AllObjects.txt:2788041
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: GUIALLOWED
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.DeleteSalesLines

IF condition: SalesLine2.FIND('>')
- Source: AllObjects.txt:2794974
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.ReadLines

IF condition: LanguageCode = ''
- Source: AllObjects.txt:2795041
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: LanguageCode
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: AllObjects.txt:2795043
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: AllObjects.txt:2795047
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ExtTextHeader.FIND('+')
- Source: AllObjects.txt:2795050
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ExtTextLine.FIND('-')
- Source: AllObjects.txt:2795059
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - Incoming path 2: IF (LanguageCode = '') = True -> IF (NOT ExtTextHeader.FIND('+')) = False
  - Incoming path 3: IF (LanguageCode = '') = False -> IF (NOT ExtTextHeader.FIND('+')) = True -> IF (NOT ExtTextHeader.FIND('+')) = True
  - 2 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000832.ReservQuantity

CASE condition: SalesLine."Document Type"
- Source: AllObjects.txt:3004376
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Document Type [Field 1, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.AutoReserve

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Service Line"]
- Source: AllObjects.txt:3011384
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]
- Source: AllObjects.txt:3011387
- Table field references:
  - CalcReservEntry -> Table 337 (Reservation Entry).Source Type [Field 10, Integer]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = True
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Sales Line",DATABASE::"Purchase Line",DATABASE::"Servi…) = False
    - Unresolved incoming values: CalcReservEntry."Source Type", DATABASE
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]
- Source: AllObjects.txt:3011390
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
- Source: AllObjects.txt:3011394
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
- Source: AllObjects.txt:3011395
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
- Source: AllObjects.txt:3011398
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
- Source: AllObjects.txt:3011399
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
- Source: AllObjects.txt:3011402
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 5) AND (ForSalesLine.Quantity >= 0)) = True
    - StopReservation := TRUE (source line 3011400)
  - Incoming path 2: IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = True -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 5) AND (ForSalesLine.Quantity >= 0)) = True
    - StopReservation := TRUE (source line 3011400)
  - Incoming path 3: IF (CalcReservEntry."Source Type" IN [DATABASE::"Assembly Line",DATABASE::"Assembly Header"]) = False -> IF (CalcReservEntry."Source Type" IN [DATABASE::"Prod. Order Line",DATABASE::"Prod. Order Component"]) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 1) AND (ForSalesLine.Quantity < 0)) = True -> IF (CalcReservEntry."Source Type" = DATABASE::"Sales Line") = True -> IF ((CalcReservEntry."Source Subtype" = 5) AND (ForSalesLine.Quantity >= 0)) = True
    - StopReservation := TRUE (source line 3011400)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))
- Source: AllObjects.txt:3011408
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
- Source: AllObjects.txt:3011413
- Table field references:
  - ItemTrackingCode -> Table 6502 (Item Tracking Code).SN Specific Tracking [Field 11, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE 
    - RemainingQtyToReserveBase := MaxQtyToReserveBase (source line 3011410)
      - Upstream MaxQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: HandleItemTracking, ItemTrackingCode."SN Specific Tracking"
  - Incoming path 2: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE 
    - RemainingQtyToReserveBase := MaxQtyToReserveBase (source line 3011410)
      - Upstream MaxQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: HandleItemTracking, ItemTrackingCode."SN Specific Tracking"
  - Incoming path 3: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE 
    - RemainingQtyToReserveBase := MaxQtyToReserveBase (source line 3011410)
      - Upstream MaxQtyToReserveBase has no tracked assignment on this path
    - Unresolved incoming values: HandleItemTracking, ItemTrackingCode."SN Specific Tracking"
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: RemainingQtyToReserveBase = 0
- Source: AllObjects.txt:3011420
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE  -> IF ((RemainingQtyToReserveBase <> 0) AND          HandleItemTracking AND          ItemTrackingCode."SN …) = True -> CASE 
    - RemainingQtyToReserveBase := 1 (source line 3011417)
  - Incoming path 2: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE  -> IF ((RemainingQtyToReserveBase <> 0) AND          HandleItemTracking AND          ItemTrackingCode."SN …) = True -> CASE 
    - RemainingQtyToReserveBase := 1 (source line 3011417)
  - Incoming path 3: CASE  -> IF ((MaxQtyToReserveBase <> 0) AND (ABS(MaxQtyToReserveBase) < ABS(RemainingQtyToReserveBase))) = True -> CASE  -> IF ((RemainingQtyToReserveBase <> 0) AND          HandleItemTracking AND          ItemTrackingCode."SN …) = True -> CASE 
    - RemainingQtyToReserveBase := 1 (source line 3011417)
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 99000845.SetSalesLine

IF condition: NewSalesLine.Type = NewSalesLine.Type::Item
- Source: AllObjects.txt:3010312
- Table field references:
  - NewSalesLine -> Table 37 (Sales Line).Type [Field 5, Option]
- Option member: Type::Item - resolved; allowed values: [, G/L Account, Item, Resource, Fixed Asset, Charge (Item)]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: NewSalesLine.Type
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Table 904.SalesLineCheckAvailShowWarning

IF condition: SalesLine."Qty. to Assemble to Order" = 0
- Source: AllObjects.txt:97800
- Table field references:
  - SalesLine -> Table 37 (Sales Line).Qty. to Assemble to Order [Field 900, Decimal]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: SalesLine."Qty. to Assemble to Order"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT SalesSetup."Stockout Warning"
- Source: AllObjects.txt:97804
- Table field references:
  - SalesSetup -> Table 311 (Sales & Receivables Setup).Stockout Warning [Field 5, Boolean]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True
    - Unresolved incoming values: SalesSetup."Stockout Warning"
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False
    - Unresolved incoming values: SalesSetup."Stockout Warning"
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: SalesLine.AsmToOrderExists(AsmHeader)
- Source: AllObjects.txt:97809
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
- Source: AllObjects.txt:97816
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - Unresolved incoming values: AsmHeader, AsmLine.ISEMPTY
  - Incoming path 2: IF (SalesLine."Qty. to Assemble to Order" = 0) = False -> IF (NOT SalesSetup."Stockout Warning") = True -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - Unresolved incoming values: AsmHeader, AsmLine.ISEMPTY
  - Incoming path 3: IF (SalesLine."Qty. to Assemble to Order" = 0) = True -> IF (NOT SalesSetup."Stockout Warning") = False -> IF (SalesLine.AsmToOrderExists(AsmHeader)) = True
    - Unresolved incoming values: AsmHeader, AsmLine.ISEMPTY
  - 5 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 1003 — Job Planning Line | READ | 27 | 0 |
| Table 111 — Sales Shipment Line | READ | 2 | 0 |
| Table 14 — Location | READ | 11 | 0 |
| Table 15 — G/L Account | READ | 10 | 0 |
| Table 156 — Resource | READ | 6 | 0 |
| Table 167 — Job | READ | 1 | 0 |
| Table 18 — Customer | READ | 1 | 0 |
| Table 200 — Work Type | READ | 1 | 0 |
| Table 204 — Unit of Measure | READ | 1 | 0 |
| Table 205 — Resource Unit of Measure | READ | 2 | 0 |
| Table 210 — Job Journal Line | READ | 1 | 0 |
| Table 242 — Source Code Setup | READ | 1 | 0 |
| Table 246 — Requisition Line | READ | 22 | 0 |
| Table 252 — General Posting Setup | READ | 1 | 0 |
| Table 27 — Item | READ | 27 | 0 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 290 — VAT Amount Line | READ | 3 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 30 — Item Translation | READ | 2 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 311 — Sales & Receivables Setup | READ | 5 | 0 |
| Table 313 — Inventory Setup | READ | 2 | 0 |
| Table 32 — Item Ledger Entry | READ | 36 | 0 |
| Table 325 — VAT Posting Setup | READ | 2 | 0 |
| Table 336 — Tracking Specification | READ | 32 | 1 |
| Table 337 — Reservation Entry | READ | 175 | 1 |
| Table 338 — Entry Summary | READ | 1 | 0 |
| Table 349 — Dimension Value | READ | 1 | 1 |
| Table 36 — Sales Header | READ | 20 | 1 |
| Table 37 — Sales Line | READ | 90 | 0 |
| Table 38 — Purchase Header | READ | 3 | 0 |
| Table 39 — Purchase Line | READ | 31 | 0 |
| Table 4 — Currency | READ | 6 | 0 |
| Table 410 — IC G/L Account | READ | 1 | 0 |
| Table 413 — IC Partner | READ | 2 | 0 |
| Table 44 — Sales Comment Line | READ | 7 | 0 |
| Table 5105 — Customer Template | READ | 1 | 0 |
| Table 5402 — Unit of Measure Translation | READ | 3 | 0 |
| Table 5404 — Item Unit of Measure | READ | 2 | 0 |
| Table 5405 — Production Order | READ | 2 | 0 |
| Table 5406 — Prod. Order Line | READ | 20 | 0 |
| Table 5407 — Prod. Order Component | READ | 21 | 0 |
| Table 5600 — Fixed Asset | READ | 1 | 0 |
| Table 5603 — FA Setup | READ | 1 | 0 |
| Table 5606 — FA Posting Group | READ | 1 | 0 |
| Table 5612 — FA Depreciation Book | READ | 2 | 0 |
| Table 5700 — Stockkeeping Unit | READ | 1 | 0 |
| Table 5717 — Item Cross Reference | READ | 12 | 0 |
| Table 5721 — Purchasing | READ | 1 | 0 |
| Table 5722 — Item Category | READ | 1 | 0 |
| Table 5723 — Product Group | READ | 2 | 1 |
| Table 5740 — Transfer Header | READ | 1 | 0 |
| Table 5741 — Transfer Line | READ | 29 | 0 |
| Table 5767 — Warehouse Activity Line | READ | 22 | 0 |
| Table 5769 — Warehouse Setup | READ | 1 | 0 |
| Table 5790 — Shipping Agent Services | READ | 2 | 0 |
| Table 5800 — Item Charge | READ | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | READ | 31 | 0 |
| Table 5900 — Service Header | READ | 3 | 0 |
| Table 5902 — Service Line | READ | 31 | 0 |
| Table 5904 — Service Item Group | READ | 1 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 6502 — Item Tracking Code | READ | 2 | 0 |
| Table 6635 — Return Reason | READ | 1 | 0 |
| Table 6661 — Return Receipt Line | READ | 1 | 0 |
| Table 7 — Standard Text | READ | 1 | 0 |
| Table 7312 — Warehouse Entry | READ | 8 | 0 |
| Table 7317 — Warehouse Receipt Line | READ | 4 | 1 |
| Table 79 — Company Information | READ | 3 | 0 |
| Table 83 — Item Journal Line | READ | 10 | 0 |
| Table 90 — BOM Component | READ | 13 | 0 |
| Table 900 — Assembly Header | READ | 29 | 0 |
| Table 901 — Assembly Line | READ | 49 | 0 |
| Table 906 — Assembly Comment Line | READ | 4 | 0 |
| Table 911 — Posted Assembly Line | READ | 4 | 0 |
| Table 914 — Posted Assemble-to-Order Link | READ | 1 | 0 |
| Table 92 — Customer Posting Group | READ | 2 | 0 |
| Table 99000765 — Manufacturing Setup | READ | 1 | 0 |
| Table 99000829 — Planning Component | READ | 14 | 0 |
| Table 99000849 — Action Message Entry | READ | 18 | 0 |
| Table 1003 — Job Planning Line | REF | 8 | 0 |
| Table 113 — Sales Invoice Line | REF | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 167 — Job | REF | 3 | 0 |
| Table 18 — Customer | REF | 1 | 0 |
| Table 210 — Job Journal Line | REF | 2 | 0 |
| Table 246 — Requisition Line | REF | 10 | 0 |
| Table 32 — Item Ledger Entry | REF | 14 | 1 |
| Table 37 — Sales Line | REF | 31 | 0 |
| Table 39 — Purchase Line | REF | 16 | 1 |
| Table 5406 — Prod. Order Line | REF | 14 | 0 |
| Table 5407 — Prod. Order Component | REF | 10 | 0 |
| Table 5714 — Responsibility Center | REF | 3 | 0 |
| Table 5741 — Transfer Line | REF | 8 | 0 |
| Table 5902 — Service Line | REF | 10 | 0 |
| Table 83 — Item Journal Line | REF | 10 | 1 |
| Table 900 — Assembly Header | REF | 11 | 0 |
| Table 901 — Assembly Line | REF | 9 | 0 |
| Table 99000829 — Planning Component | REF | 9 | 0 |
| Table 1001 — Job Task | RELATION | 1 | 0 |
| Table 14 — Location | RELATION | 7 | 0 |
| Table 15 — G/L Account | RELATION | 2 | 0 |
| Table 156 — Resource | RELATION | 4 | 0 |
| Table 167 — Job | RELATION | 3 | 0 |
| Table 18 — Customer | RELATION | 2 | 0 |
| Table 200 — Work Type | RELATION | 1 | 0 |
| Table 204 — Unit of Measure | RELATION | 1 | 0 |
| Table 205 — Resource Unit of Measure | RELATION | 1 | 0 |
| Table 250 — Gen. Business Posting Group | RELATION | 1 | 0 |
| Table 251 — Gen. Product Posting Group | RELATION | 1 | 0 |
| Table 258 — Transaction Type | RELATION | 1 | 0 |
| Table 259 — Transport Method | RELATION | 1 | 0 |
| Table 27 — Item | RELATION | 20 | 0 |
| Table 282 — Entry/Exit Point | RELATION | 1 | 0 |
| Table 284 — Area | RELATION | 1 | 0 |
| Table 285 — Transaction Specification | RELATION | 1 | 0 |
| Table 291 — Shipping Agent | RELATION | 1 | 0 |
| Table 318 — Tax Area | RELATION | 2 | 0 |
| Table 321 — Tax Group | RELATION | 2 | 0 |
| Table 323 — VAT Business Posting Group | RELATION | 1 | 0 |
| Table 324 — VAT Product Posting Group | RELATION | 1 | 0 |
| Table 340 — Customer Discount Group | RELATION | 1 | 0 |
| Table 348 — Dimension | RELATION | 3 | 0 |
| Table 349 — Dimension Value | RELATION | 3 | 0 |
| Table 36 — Sales Header | RELATION | 2 | 0 |
| Table 37 — Sales Line | RELATION | 3 | 0 |
| Table 38 — Purchase Header | RELATION | 2 | 0 |
| Table 39 — Purchase Line | RELATION | 2 | 0 |
| Table 4 — Currency | RELATION | 1 | 0 |
| Table 413 — IC Partner | RELATION | 1 | 0 |
| Table 480 — Dimension Set Entry | RELATION | 1 | 0 |
| Table 5401 — Item Variant | RELATION | 2 | 0 |
| Table 5404 — Item Unit of Measure | RELATION | 2 | 0 |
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
| Table 7302 — Bin Content | RELATION | 2 | 0 |
| Table 7354 — Bin | RELATION | 1 | 0 |
| Table 900 — Assembly Header | RELATION | 1 | 0 |
| Table 94 — Inventory Posting Group | RELATION | 1 | 0 |
| Table 37 — Sales Line | SOURCE | 1 | 0 |
| Table 1003 — Job Planning Line | VAR | 10 | 0 |
| Table 111 — Sales Shipment Line | VAR | 2 | 0 |
| Table 14 — Location | VAR | 8 | 0 |
| Table 15 — G/L Account | VAR | 5 | 0 |
| Table 156 — Resource | VAR | 5 | 0 |
| Table 167 — Job | VAR | 2 | 0 |
| Table 18 — Customer | VAR | 1 | 0 |
| Table 200 — Work Type | VAR | 1 | 0 |
| Table 202 — Resource Cost | VAR | 1 | 0 |
| Table 204 — Unit of Measure | VAR | 1 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 2 | 0 |
| Table 210 — Job Journal Line | VAR | 4 | 0 |
| Table 242 — Source Code Setup | VAR | 1 | 0 |
| Table 246 — Requisition Line | VAR | 8 | 0 |
| Table 250 — Gen. Business Posting Group | VAR | 1 | 0 |
| Table 251 — Gen. Product Posting Group | VAR | 1 | 0 |
| Table 252 — General Posting Setup | VAR | 1 | 0 |
| Table 27 — Item | VAR | 19 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 290 — VAT Amount Line | VAR | 3 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 30 — Item Translation | VAR | 2 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 311 — Sales & Receivables Setup | VAR | 5 | 0 |
| Table 313 — Inventory Setup | VAR | 1 | 0 |
| Table 32 — Item Ledger Entry | VAR | 16 | 0 |
| Table 325 — VAT Posting Setup | VAR | 1 | 0 |
| Table 330 — Currency Exchange Rate | VAR | 1 | 0 |
| Table 336 — Tracking Specification | VAR | 20 | 0 |
| Table 337 — Reservation Entry | VAR | 90 | 0 |
| Table 338 — Entry Summary | VAR | 12 | 0 |
| Table 349 — Dimension Value | VAR | 1 | 1 |
| Table 36 — Sales Header | VAR | 20 | 0 |
| Table 37 — Sales Line | VAR | 88 | 0 |
| Table 38 — Purchase Header | VAR | 2 | 0 |
| Table 39 — Purchase Line | VAR | 11 | 0 |
| Table 4 — Currency | VAR | 7 | 0 |
| Table 410 — IC G/L Account | VAR | 2 | 0 |
| Table 413 — IC Partner | VAR | 1 | 0 |
| Table 44 — Sales Comment Line | VAR | 2 | 0 |
| Table 5105 — Customer Template | VAR | 1 | 0 |
| Table 5402 — Unit of Measure Translation | VAR | 1 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 2 | 0 |
| Table 5405 — Production Order | VAR | 1 | 0 |
| Table 5406 — Prod. Order Line | VAR | 6 | 0 |
| Table 5407 — Prod. Order Component | VAR | 6 | 0 |
| Table 5600 — Fixed Asset | VAR | 1 | 0 |
| Table 5603 — FA Setup | VAR | 1 | 0 |
| Table 5606 — FA Posting Group | VAR | 1 | 0 |
| Table 5612 — FA Depreciation Book | VAR | 1 | 0 |
| Table 5700 — Stockkeeping Unit | VAR | 2 | 0 |
| Table 5717 — Item Cross Reference | VAR | 4 | 0 |
| Table 5718 — Nonstock Item | VAR | 1 | 0 |
| Table 5721 — Purchasing | VAR | 1 | 0 |
| Table 5722 — Item Category | VAR | 1 | 0 |
| Table 5723 — Product Group | VAR | 1 | 1 |
| Table 5740 — Transfer Header | VAR | 1 | 0 |
| Table 5741 — Transfer Line | VAR | 8 | 0 |
| Table 5767 — Warehouse Activity Line | VAR | 12 | 0 |
| Table 5769 — Warehouse Setup | VAR | 1 | 0 |
| Table 5790 — Shipping Agent Services | VAR | 1 | 0 |
| Table 5800 — Item Charge | VAR | 1 | 0 |
| Table 5802 — Value Entry | VAR | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | VAR | 2 | 0 |
| Table 5900 — Service Header | VAR | 2 | 0 |
| Table 5902 — Service Line | VAR | 14 | 0 |
| Table 5904 — Service Item Group | VAR | 1 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 6502 — Item Tracking Code | VAR | 2 | 0 |
| Table 6635 — Return Reason | VAR | 1 | 0 |
| Table 6661 — Return Receipt Line | VAR | 1 | 0 |
| Table 7 — Standard Text | VAR | 1 | 0 |
| Table 7312 — Warehouse Entry | VAR | 1 | 0 |
| Table 7317 — Warehouse Receipt Line | VAR | 1 | 1 |
| Table 7321 — Warehouse Shipment Line | VAR | 7 | 0 |
| Table 7602 — Customized Calendar Change | VAR | 1 | 0 |
| Table 79 — Company Information | VAR | 5 | 0 |
| Table 83 — Item Journal Line | VAR | 9 | 0 |
| Table 90 — BOM Component | VAR | 3 | 0 |
| Table 900 — Assembly Header | VAR | 37 | 0 |
| Table 901 — Assembly Line | VAR | 24 | 0 |
| Table 904 — Assemble-to-Order Link | VAR | 6 | 0 |
| Table 906 — Assembly Comment Line | VAR | 2 | 0 |
| Table 910 — Posted Assembly Header | VAR | 2 | 0 |
| Table 911 — Posted Assembly Line | VAR | 1 | 0 |
| Table 914 — Posted Assemble-to-Order Link | VAR | 1 | 0 |
| Table 92 — Customer Posting Group | VAR | 1 | 0 |
| Table 99000765 — Manufacturing Setup | VAR | 1 | 0 |
| Table 99000829 — Planning Component | VAR | 6 | 0 |
| Table 99000849 — Action Message Entry | VAR | 3 | 0 |
| Table 99000850 — Planning Assignment | VAR | 1 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 290 — VAT Amount Line | WRITE | 6 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 336 — Tracking Specification | WRITE | 5 | 0 |
| Table 337 — Reservation Entry | WRITE | 11 | 0 |
| Table 338 — Entry Summary | WRITE | 4 | 0 |
| Table 37 — Sales Line | WRITE | 9 | 0 |
| Table 39 — Purchase Line | WRITE | 2 | 0 |
| Table 44 — Sales Comment Line | WRITE | 1 | 0 |
| Table 5809 — Item Charge Assignment (Sales) | WRITE | 3 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |
| Table 900 — Assembly Header | WRITE | 8 | 0 |
| Table 901 — Assembly Line | WRITE | 4 | 0 |
| Table 906 — Assembly Comment Line | WRITE | 1 | 0 |
| Table 99000849 — Action Message Entry | WRITE | 10 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 311.SalesLineCheck | MODIFIED_STANDARD | Codeunit 311.ShowAndHandleAvailabilityPage | CHANGED |
| Codeunit 311.SalesLineCheck | MODIFIED_STANDARD | Table 904.SalesLineCheckAvailShowWarning | STANDARD_UNCHANGED |
| Codeunit 63.ExplodeBOMCompLines | CHANGED | Codeunit 378.InsertSalesExtText | STANDARD_UNCHANGED |
| Codeunit 63.ExplodeBOMCompLines | CHANGED | Codeunit 378.SalesCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 63.ExplodeBOMCompLines | CHANGED | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |
| Codeunit 63.ExplodeBOMCompLines | CHANGED | Table 37.AutoReserve | MODIFIED_STANDARD |
| Table 37.AutoReserve | MODIFIED_STANDARD | Codeunit 99000845.AutoReserve | STANDARD_UNCHANGED |
| Table 37.AutoReserve | MODIFIED_STANDARD | Codeunit 99000845.SetSalesLine | STANDARD_UNCHANGED |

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

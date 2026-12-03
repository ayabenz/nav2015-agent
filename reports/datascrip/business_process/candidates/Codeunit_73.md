# NAV Business Process: Codeunit 73

> Static source and dependency-graph analysis. This report does not prove runtime execution,
> transaction commit, or actual business outcome.

## 1. Analysis scope

- Start: `Codeunit 73`
- Maximum call depth: `2`
- Procedures discovered: `6`
- CALL edges: `8`
- Procedures with condition analysis: `6`
- Table metadata loaded: `20`
- Traversal truncated: `False`

## 2. Process summary

| Metric | Value |
|---|---:|
| Procedures | 6 |
| Call edges | 8 |
| Tables referenced | 24 |
| Unresolved call targets | 0 |
| Table usage READ | 125 |
| Table usage REF | 4 |
| Table usage SOURCE | 1 |
| Table usage VAR | 54 |
| Table usage WRITE | 15 |
| Source effect commit | 1 |
| Source effect error | 2 |
| Source effect exit | 7 |
| Source effect message | 1 |
| Source effect record_filter | 29 |
| Source effect record_lookup | 4 |
| Source effect record_validation | 9 |
| Source effect record_write | 7 |

## 3. Procedure call paths

### Codeunit 73.ExplodeBOMCompLines

- Depth: 0
- Call path: Codeunit 73.ExplodeBOMCompLines
- Object origin: CHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 15

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 27 | READ | 1 |
| Table 30 | READ | 1 |
| Table 39 | READ | 3 |
| Table 90 | READ | 2 |
| Table 39 | WRITE | 2 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764532-2764533` — `WITH PurchLine DO BEGIN
        ToPurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764534` — `ToPurchLine.SETRANGE("Document Type","Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764535` — `ToPurchLine.SETRANGE("Document No.","Document No.");`
- **error** — IF (ToPurchLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764540` — `ERROR(Text003);`
- **record_lookup** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764544` — `FromBOMComp.FIND('-');`
- **record_lookup** — CASE (FromBOMComp.Type) = FromBOMComp.Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764555` — `Item.GET(FromBOMComp."No.");`
- **record_validation** — CASE (FromBOMComp.Type) = FromBOMComp.Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764557` — `ToPurchLine.VALIDATE("No.",FromBOMComp."No.");`
- **record_validation** — CASE (FromBOMComp.Type) = FromBOMComp.Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764558` — `ToPurchLine.VALIDATE("Variant Code",FromBOMComp."Variant Code");`
- **record_validation** — CASE (FromBOMComp.Type) = FromBOMComp.Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764559` — `ToPurchLine.VALIDATE("Unit of Measure Code",FromBOMComp."Unit of Measure Code");`
- **record_validation** — CASE (FromBOMComp.Type) = FromBOMComp.Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764561` — `ToPurchLine.VALIDATE(Owner, Owner);`
- **record_validation** — CASE (FromBOMComp.Type) = FromBOMComp.Type::Item (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764562-2764568` — `ToPurchLine.VALIDATE(
                  Quantity,
                  ROUND(
                    "Quantity (Base)" * FromBOMComp."Quantity per" *
                    UOMMgt.GetQtyPerUnitOfMeasure(Item,ToPurchLine."Unit of Measure Code") /
                    ToPurchLine."Qty. per Unit of Measure",
                    0.00001));`
- **record_validation** — IF ((FromBOMComp.Type <> FromBOMComp.Type::" ") AND
             (PurchHeader."Expected Receipt Date" <> "Expected Receipt Date")) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764577` — `ToPurchLine.VALIDATE("Expected Receipt Date","Expected Receipt Date");`
- **message** — IF (ToPurchLine.Type = ToPurchLine.Type::"3") THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764585-2764587` — `MESSAGE(
              Text004,
              FromBOMComp."No.")`
- **record_write** — IF (ToPurchLine.Type = ToPurchLine.Type::"3") ELSE (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764589` — `ToPurchLine.INSERT;`
- **record_write** — IF (Selection = 1) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2764595` — `ToPurchLine.MODIFY;`

---

### Codeunit 378.InsertPurchExtText

- Depth: 1
- Call path: Codeunit 73.ExplodeBOMCompLines → Codeunit 378.InsertPurchExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 8

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 3 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **commit** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794933` — `COMMIT;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794934` — `ToPurchLine.RESET;`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794935` — `ToPurchLine.SETRANGE("Document Type",PurchLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794936` — `ToPurchLine.SETRANGE("Document No.",PurchLine."Document No.");`
- **error** — IF (ToPurchLine.FIND('>')) THEN → IF (LineSpacing = 0) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794943` — `ERROR(Text000);`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794949` — `TmpExtTextLine.RESET;`
- **record_write** — IF (TmpExtTextLine.FIND('-')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794959` — `ToPurchLine.INSERT;`
- **record_write** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794963` — `TmpExtTextLine.DELETEALL;`

---

### Codeunit 378.PurchCheckIfAnyExtText

- Depth: 1
- Call path: Codeunit 73.ExplodeBOMCompLines → Codeunit 378.PurchCheckIfAnyExtText
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 11

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 15 | READ | 1 |
| Table 27 | READ | 1 |
| Table 279 | READ | 8 |
| Table 38 | READ | 1 |

**Source-level effects by branch**

- **record_validation** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794768` — `PurchLine.TESTFIELD("Document No.");`
- **record_lookup** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794769` — `PurchHeader.GET(PurchLine."Document Type",PurchLine."Document No.");`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794770` — `ExtTextHeader.SETRANGE("Table Name",PurchLine.Type);`
- **record_filter** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794771` — `ExtTextHeader.SETRANGE("No.",PurchLine."No.");`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::Quote (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794774` — `ExtTextHeader.SETRANGE("Purchase Quote",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::"Blanket Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794776` — `ExtTextHeader.SETRANGE("Purchase Blanket Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::Order (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794778` — `ExtTextHeader.SETRANGE("Purchase Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::Invoice (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794780` — `ExtTextHeader.SETRANGE("Purchase Invoice",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::"Return Order" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794782` — `ExtTextHeader.SETRANGE("Purchase Return Order",TRUE);`
- **record_filter** — IF (AutoText) THEN → CASE (PurchLine."Document Type") = PurchLine."Document Type"::"Credit Memo" (certainty: `case_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794784` — `ExtTextHeader.SETRANGE("Purchase Credit Memo",TRUE);`
- **exit** — IF (AutoText) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2794786` — `EXIT(ReadLines(ExtTextHeader,PurchHeader."Document Date",PurchHeader."Language Code"));`

---

### Codeunit 5402.GetQtyPerUnitOfMeasure

- Depth: 1
- Call path: Codeunit 73.ExplodeBOMCompLines → Codeunit 5402.GetQtyPerUnitOfMeasure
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

### Codeunit 378.DeletePurchLines

- Depth: 2
- Call path: Codeunit 73.ExplodeBOMCompLines → Codeunit 378.PurchCheckIfAnyExtText → Codeunit 378.DeletePurchLines
- Object origin: STANDARD_UNCHANGED
- Source resolution: resolved
- Condition analysis: analyzed
- Effects inventoried: 5

**Direct table usage**

| Table | Usage | Count |
|---|---|---:|
| Table 39 | READ | 5 |
| Table 39 | WRITE | 1 |

**Source-level effects by branch**

- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795016` — `PurchLine2.SETRANGE("Document Type",PurchLine."Document Type");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795017` — `PurchLine2.SETRANGE("Document No.",PurchLine."Document No.");`
- **record_filter** — Unconditional within procedure (certainty: `procedure_reachable_not_runtime_proven`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795018` — `PurchLine2.SETRANGE("Attached to Line No.",PurchLine."Line No.");`
- **record_write** — IF (PurchLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795021-2795022` — `REPEAT
          PurchLine2.DELETE(TRUE);`
- **exit** — IF (PurchLine2.FIND('>')) THEN (certainty: `condition_not_evaluated`; runtime executed: `False`)
  - Evidence: `AllObjects.txt:2795024` — `EXIT(TRUE);`

---

### Codeunit 378.ReadLines

- Depth: 2
- Call path: Codeunit 73.ExplodeBOMCompLines → Codeunit 378.PurchCheckIfAnyExtText → Codeunit 378.ReadLines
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

## 4. Condition-to-data lineage

### Codeunit 73.ExplodeBOMCompLines

IF condition: ToPurchLine.FIND('>')
- Source: AllObjects.txt:2764537
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: AllObjects.txt:2764539
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True
    - LineSpacing := (ToPurchLine."Line No." - "Line No.") DIV (1 + NoOfBOMComp) (source line 2764538)
      - Upstream ToPurchLine."Line No." has no tracked assignment on this path
      - Upstream NoOfBOMComp has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: FromBOMComp.Type
- Source: AllObjects.txt:2764550
- Table field references:
  - FromBOMComp -> Table 90 (BOM Component).Type [Field 3, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: (FromBOMComp.Type <> FromBOMComp.Type::" ") AND              (PurchHeader."Expected Receipt Date" <> "Expected Receipt Date")
- Source: AllObjects.txt:2764574
- Table field references:
  - FromBOMComp -> Table 90 (BOM Component).Type [Field 3, Option]
  - PurchHeader -> Table 38 (Purchase Header).Expected Receipt Date [Field 21, Date]
- Option member: Type:: - unverified; allowed values: [, Item, Resource]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::" ")
    - Unresolved incoming values: FromBOMComp.Type, PurchHeader."Expected Receipt Date"
  - Incoming path 2: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Item)
    - Unresolved incoming values: FromBOMComp.Type, PurchHeader."Expected Receipt Date"
  - Incoming path 3: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Resource)
    - Unresolved incoming values: FromBOMComp.Type, PurchHeader."Expected Receipt Date"
  - 9 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PurchHeader."Language Code" = ''
- Source: AllObjects.txt:2764579
- Table field references:
  - PurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::" ") -> IF ((FromBOMComp.Type <> FromBOMComp.Type::" ") AND              (PurchHeader."Expected Receipt Date" <…) = True
    - Unresolved incoming values: PurchHeader."Language Code"
  - Incoming path 2: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Item) -> IF ((FromBOMComp.Type <> FromBOMComp.Type::" ") AND              (PurchHeader."Expected Receipt Date" <…) = True
    - Unresolved incoming values: PurchHeader."Language Code"
  - Incoming path 3: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Resource) -> IF ((FromBOMComp.Type <> FromBOMComp.Type::" ") AND              (PurchHeader."Expected Receipt Date" <…) = True
    - Unresolved incoming values: PurchHeader."Language Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: NOT ItemTranslation.GET(FromBOMComp."No.",FromBOMComp."Variant Code",PurchHeader."Language Code")
- Source: AllObjects.txt:2764582
- Table field references:
  - FromBOMComp -> Table 90 (BOM Component).No. [Field 4, Code20]
  - FromBOMComp -> Table 90 (BOM Component).Variant Code [Field 5402, Code10]
  - PurchHeader -> Table 38 (Purchase Header).Language Code [Field 41, Code10]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::" ") -> IF ((FromBOMComp.Type <> FromBOMComp.Type::" ") AND              (PurchHeader."Expected Receipt Date" <…) = True -> IF (PurchHeader."Language Code" = '') = False
    - Unresolved incoming values: FromBOMComp."No.", FromBOMComp."Variant Code", PurchHeader."Language Code"
  - Incoming path 2: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Item) -> IF ((FromBOMComp.Type <> FromBOMComp.Type::" ") AND              (PurchHeader."Expected Receipt Date" <…) = True -> IF (PurchHeader."Language Code" = '') = False
    - Unresolved incoming values: FromBOMComp."No.", FromBOMComp."Variant Code", PurchHeader."Language Code"
  - Incoming path 3: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Resource) -> IF ((FromBOMComp.Type <> FromBOMComp.Type::" ") AND              (PurchHeader."Expected Receipt Date" <…) = True -> IF (PurchHeader."Language Code" = '') = False
    - Unresolved incoming values: FromBOMComp."No.", FromBOMComp."Variant Code", PurchHeader."Language Code"
  - 21 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: ToPurchLine.Type = ToPurchLine.Type::"3"
- Source: AllObjects.txt:2764584
- Table field references:
  - ToPurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Option member: Type::3 - unverified; allowed values: [, G/L Account, Item, , Fixed Asset, Charge (Item)]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::" ") -> IF ((FromBOMComp.Type <> FromBOMComp.Type::" ") AND              (PurchHeader."Expected Receipt Date" <…) = True -> IF (PurchHeader."Language Code" = '') = True
    - Unresolved incoming values: ToPurchLine.Type
  - Incoming path 2: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Item) -> IF ((FromBOMComp.Type <> FromBOMComp.Type::" ") AND              (PurchHeader."Expected Receipt Date" <…) = True -> IF (PurchHeader."Language Code" = '') = True
    - Unresolved incoming values: ToPurchLine.Type
  - Incoming path 3: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE FromBOMComp.Type IN (FromBOMComp.Type::Resource) -> IF ((FromBOMComp.Type <> FromBOMComp.Type::" ") AND              (PurchHeader."Expected Receipt Date" <…) = True -> IF (PurchHeader."Language Code" = '') = True
    - Unresolved incoming values: ToPurchLine.Type
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Selection = 1
- Source: AllObjects.txt:2764591
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE 
    - Unresolved incoming values: Selection
  - Incoming path 2: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE 
    - Unresolved incoming values: Selection
  - Incoming path 3: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = False -> CASE 
    - Unresolved incoming values: Selection
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: PreviousPurchLine."Document No." <> ''
- Source: AllObjects.txt:2764598
- Table field references:
  - PreviousPurchLine -> Table 39 (Purchase Line).Document No. [Field 3, Code20]
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE  -> IF (Selection = 1) = True -> CASE 
    - Unresolved incoming values: PreviousPurchLine."Document No."
  - Incoming path 2: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = False -> CASE  -> IF (Selection = 1) = True -> CASE 
    - Unresolved incoming values: PreviousPurchLine."Document No."
  - Incoming path 3: IF (ToPurchLine.FIND('>')) = False -> CASE  -> IF (Selection = 1) = True -> CASE 
    - Unresolved incoming values: PreviousPurchLine."Document No."
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferExtendedText.PurchCheckIfAnyExtText(PreviousPurchLine,FALSE)
- Source: AllObjects.txt:2764599
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True -> CASE  -> IF (Selection = 1) = True -> CASE  -> IF (PreviousPurchLine."Document No." <> '') = True
    - Unresolved incoming values: PreviousPurchLine
  - Incoming path 2: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = False -> CASE  -> IF (Selection = 1) = True -> CASE  -> IF (PreviousPurchLine."Document No." <> '') = True
    - Unresolved incoming values: PreviousPurchLine
  - Incoming path 3: IF (ToPurchLine.FIND('>')) = False -> CASE  -> IF (Selection = 1) = True -> CASE  -> IF (PreviousPurchLine."Document No." <> '') = True
    - Unresolved incoming values: PreviousPurchLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TransferExtendedText.PurchCheckIfAnyExtText(ToPurchLine,FALSE)
- Source: AllObjects.txt:2764605
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: CASE 
    - Unresolved incoming values: ToPurchLine
  - Incoming path 2: CASE 
    - Unresolved incoming values: ToPurchLine
  - Incoming path 3: CASE  -> CASE 
    - Unresolved incoming values: ToPurchLine
  - 69 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.InsertPurchExtText

IF condition: ToPurchLine.FIND('>')
- Source: AllObjects.txt:2794938
- Assignment provenance: path_specific; symbolic only, not evaluated
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: LineSpacing = 0
- Source: AllObjects.txt:2794942
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True
    - LineSpacing := (ToPurchLine."Line No." - PurchLine."Line No.") DIV           (1 + TmpExtTextLine.COUNT) (source line 2794939)
      - Upstream ToPurchLine."Line No." has no tracked assignment on this path
      - Upstream PurchLine."Line No." has no tracked assignment on this path
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: TmpExtTextLine.FIND('-')
- Source: AllObjects.txt:2794950
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = True
  - Incoming path 2: IF (ToPurchLine.FIND('>')) = True -> IF (LineSpacing = 0) = False
  - Incoming path 3: IF (ToPurchLine.FIND('>')) = False
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

### Codeunit 378.PurchCheckIfAnyExtText

IF condition: PurchLine."Line No." <> 0
- Source: AllObjects.txt:2794744
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Line No. [Field 4, Integer]
- Assignment provenance: path_specific; symbolic only, not evaluated
    - Unresolved incoming values: PurchLine."Line No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Unconditionally
- Source: AllObjects.txt:2794749
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = True
    - Unresolved incoming values: Unconditionally
  - Incoming path 2: IF (PurchLine."Line No." <> 0) = False
    - Unresolved incoming values: Unconditionally
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine.Type
- Source: AllObjects.txt:2794752
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Type [Field 5, Option]
- Assignment provenance: no tracked prior explicit assignment found.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: GLAcc.GET(PurchLine."No.")
- Source: AllObjects.txt:2794757
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE PurchLine.Type IN (PurchLine.Type::"G/L Account")
    - Unresolved incoming values: PurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: Item.GET(PurchLine."No.")
- Source: AllObjects.txt:2794762
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).No. [Field 6, Code20]
- Assignment provenance: path_specific; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = False -> IF (Unconditionally) = False -> CASE PurchLine.Type IN (PurchLine.Type::Item)
    - Unresolved incoming values: PurchLine."No."
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

IF condition: AutoText
- Source: AllObjects.txt:2794767
- Assignment provenance: multiple_incoming_paths; symbolic only, not evaluated
  - Incoming path 1: IF (PurchLine."Line No." <> 0) = True -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 2794750)
  - Incoming path 2: IF (PurchLine."Line No." <> 0) = False -> IF (Unconditionally) = True
    - AutoText := TRUE (source line 2794750)
  - Incoming path 3: IF (PurchLine."Line No." <> 0) = True -> IF (Unconditionally) = False -> CASE PurchLine.Type IN (PurchLine.Type::" ")
    - AutoText := TRUE (source line 2794754)
  - 11 additional incoming paths omitted.
- Runtime value/result: UNKNOWN (no runtime snapshot supplied).

CASE condition: PurchLine."Document Type"
- Source: AllObjects.txt:2794772
- Table field references:
  - PurchLine -> Table 39 (Purchase Line).Document Type [Field 1, Option]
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

### Codeunit 378.DeletePurchLines

IF condition: PurchLine2.FIND('>')
- Source: AllObjects.txt:2795020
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


This section connects source predicates to declared Table fields and visible prior assignments. Assignments are symbolic; they are not evaluated as NAV runtime values.

## 5. Aggregate table usage

| Table | Usage | Count | New vs original |
|---|---|---:|---:|
| Table 15 — G/L Account | READ | 7 | 0 |
| Table 156 — Resource | READ | 2 | 0 |
| Table 205 — Resource Unit of Measure | READ | 1 | 0 |
| Table 27 — Item | READ | 4 | 0 |
| Table 279 — Extended Text Header | READ | 52 | 0 |
| Table 280 — Extended Text Line | READ | 6 | 0 |
| Table 295 — Reminder Header | READ | 1 | 0 |
| Table 296 — Reminder Line | READ | 6 | 0 |
| Table 30 — Item Translation | READ | 1 | 0 |
| Table 302 — Finance Charge Memo Header | READ | 1 | 0 |
| Table 303 — Finance Charge Memo Line | READ | 6 | 0 |
| Table 36 — Sales Header | READ | 1 | 0 |
| Table 37 — Sales Line | READ | 8 | 0 |
| Table 38 — Purchase Header | READ | 2 | 0 |
| Table 39 — Purchase Line | READ | 11 | 0 |
| Table 5404 — Item Unit of Measure | READ | 1 | 0 |
| Table 5900 — Service Header | READ | 1 | 0 |
| Table 5902 — Service Line | READ | 8 | 0 |
| Table 5905 — Service Cost | READ | 2 | 0 |
| Table 90 — BOM Component | READ | 4 | 0 |
| Table 113 — Sales Invoice Line | REF | 1 | 0 |
| Table 115 — Sales Cr.Memo Line | REF | 1 | 0 |
| Table 123 — Purch. Inv. Line | REF | 1 | 0 |
| Table 125 — Purch. Cr. Memo Line | REF | 1 | 0 |
| Table 39 — Purchase Line | SOURCE | 1 | 0 |
| Table 15 — G/L Account | VAR | 2 | 0 |
| Table 156 — Resource | VAR | 2 | 0 |
| Table 205 — Resource Unit of Measure | VAR | 1 | 0 |
| Table 27 — Item | VAR | 3 | 0 |
| Table 279 — Extended Text Header | VAR | 7 | 0 |
| Table 280 — Extended Text Line | VAR | 1 | 0 |
| Table 295 — Reminder Header | VAR | 1 | 0 |
| Table 296 — Reminder Line | VAR | 5 | 0 |
| Table 30 — Item Translation | VAR | 1 | 0 |
| Table 302 — Finance Charge Memo Header | VAR | 1 | 0 |
| Table 303 — Finance Charge Memo Line | VAR | 5 | 0 |
| Table 36 — Sales Header | VAR | 1 | 0 |
| Table 37 — Sales Line | VAR | 5 | 0 |
| Table 38 — Purchase Header | VAR | 2 | 0 |
| Table 39 — Purchase Line | VAR | 8 | 0 |
| Table 5404 — Item Unit of Measure | VAR | 1 | 0 |
| Table 5900 — Service Header | VAR | 1 | 0 |
| Table 5902 — Service Line | VAR | 5 | 0 |
| Table 5905 — Service Cost | VAR | 1 | 0 |
| Table 90 — BOM Component | VAR | 1 | 0 |
| Table 280 — Extended Text Line | WRITE | 2 | 0 |
| Table 296 — Reminder Line | WRITE | 2 | 0 |
| Table 303 — Finance Charge Memo Line | WRITE | 2 | 0 |
| Table 37 — Sales Line | WRITE | 2 | 0 |
| Table 39 — Purchase Line | WRITE | 5 | 0 |
| Table 5902 — Service Line | WRITE | 2 | 0 |

## 6. Unresolved call targets

No unresolved object-level CALL targets were reported.

## 7. Custom/standard NAV boundaries

| Caller | Origin | Callee | Origin |
|---|---|---|---|
| Codeunit 73.ExplodeBOMCompLines | CHANGED | Codeunit 378.InsertPurchExtText | STANDARD_UNCHANGED |
| Codeunit 73.ExplodeBOMCompLines | CHANGED | Codeunit 378.PurchCheckIfAnyExtText | STANDARD_UNCHANGED |
| Codeunit 73.ExplodeBOMCompLines | CHANGED | Codeunit 5402.GetQtyPerUnitOfMeasure | STANDARD_UNCHANGED |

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
